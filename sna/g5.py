"""Mạng chương trình thay thế. Chạy từ thư mục gốc bằng python -m sna.g5."""

import argparse
import gzip
import json
import shutil
import sqlite3
from collections import Counter, defaultdict
from contextlib import closing, contextmanager
from itertools import combinations
from pathlib import Path
from time import perf_counter

import matplotlib
import networkx as nx
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path("data/g5")
COLAB = Path("data/colab")


@contextmanager
def timer(times, name):
    start = perf_counter()
    yield
    times[name] = round(perf_counter() - start, 3)
    print(f"{name}: {times[name]} s", flush=True)


def load(db, year):
    data = pd.read_sql_query(
        """
        SELECT a.*, COALESCE(NULLIF(TRIM(u.short_name),''), u.name) uni_name,
               u.province, m.major_name
        FROM admissions a LEFT JOIN universities u USING(uni_code)
        LEFT JOIN majors m USING(major_code)
        WHERE a.year=? AND a.method='THPT' ORDER BY a.id
    """,
        db,
        params=(year,),
    )
    counts = {"THPT": len(data)}
    for key, mask in [
        ("flag=''", data.flag.eq("")),
        ("scale_max=30", data.scale_max.eq(30)),
        ("score>0", data.score.gt(0)),
    ]:
        data = data.loc[mask.loc[data.index]]
        counts[key] = len(data)
    print(year, counts)
    if year == 2026 and list(counts.values()) != [6763, 6737, 6737, 6737]:
        raise ValueError(f"Sai phễu THPT 2026: {counts}")
    return data.fillna(dict.fromkeys(data.select_dtypes(include=["str", "object"]), "")), counts


def export_colab(db, data):
    raw = COLAB / "raw_sample"
    raw.mkdir(parents=True, exist_ok=True)
    data.to_csv(COLAB / "admissions_2026_thpt.csv", index=False)
    sample = pd.read_sql_query("SELECT * FROM admissions ORDER BY id", db).sample(
        n=2000, random_state=42
    )
    sample.to_csv(COLAB / "admissions_clean_sample.csv", index=False)
    for code in ("BKA", "NTH", "KHA"):
        shutil.copyfile(Path("data/raw/cutoff/2026") / f"{code}.json", raw / f"{code}.json")


def build(data, year, gap):
    graph = nx.Graph()
    groups = defaultdict(list)
    combos = {}
    for (uni, code), rows in data.groupby(["uni_code", "program_code"], sort=True):
        node = f"{uni}|{code}"
        row = rows.iloc[0]
        major = next((m for m in rows.major_code if m), "")
        combos[node] = {c.strip() for line in rows.combos for c in line.split(";") if c.strip()}
        graph.add_node(
            node,
            uni_code=uni,
            program_code=code,
            program_name=row.program_name,
            uni_name=row.uni_name,
            province=row.province,
            major_code=major,
            major_name=next((m for m in rows.major_name if m), ""),
            major_group=major[:5],
            score=float(rows.score.min()),
            n_rows=len(rows),
            combos=";".join(sorted(combos[node])),
        )
        groups["cung_truong", uni].append(node)
        if major:
            groups["cung_nganh", major].append(node)
    nodes = graph.nodes
    missing = (sum(not c for c in combos.values()), sum(not nodes[n]["major_code"] for n in graph))
    print(f"{len(graph)} chương trình, thiếu tổ hợp / mã ngành: {missing}")
    if year == 2026 and (missing != (128, 138) or len(graph) < 5000):
        raise ValueError("Số chương trình không khớp mốc 2026")
    for (kind, _), members in groups.items():
        for a, b in combinations(members, 2):
            if kind == "cung_nganh" and nodes[a]["uni_code"] == nodes[b]["uni_code"]:
                continue
            diff = round(abs(nodes[a]["score"] - nodes[b]["score"]), 10)
            shared = combos[a] & combos[b]
            if diff <= gap and shared:
                graph.add_edge(
                    a,
                    b,
                    weight=1 / (1 + diff),
                    diff=diff,
                    type=kind,
                    shared_combos=";".join(sorted(shared)),
                )
    return graph


def partition(graph, parts, attr):
    ordered = sorted(parts, key=lambda p: (-len(p), min(p)))
    nx.set_node_attributes(graph, {n: i for i, p in enumerate(ordered, 1) for n in p}, attr)
    return ordered


def distances(graph, stats):
    freq = Counter()
    ecc = {}
    diameter = -1
    for a in graph:
        lengths = nx.single_source_shortest_path_length(graph, a)
        freq.update(lengths.values())
        ecc[a] = max(lengths.values())
        if ecc[a] > diameter:
            diameter = ecc[a]
            ends = (a, min(b for b, d in lengths.items() if d == diameter))
    del freq[0]
    radius = min(ecc.values())
    stats.update(
        diameter=diameter,
        radius=radius,
        center=list(ecc.values()).count(radius),
        periphery=list(ecc.values()).count(diameter),
        avg_path=sum(d * c for d, c in freq.items()) / freq.total(),
    )
    pd.DataFrame(
        [(d, c // 2) for d, c in sorted(freq.items())], columns=["distance", "pairs"]
    ).to_csv(OUT / "distance_distribution.csv", index=False)
    return ecc, ends


def label(graph, n):
    a = graph.nodes[n]
    return f"{a['program_name']} – {a['uni_name']} ({a['score']:g})"


def paths(graph, ends):
    attrs = graph.nodes

    def score(n):
        return attrs[n]["score"]

    med = next(n for n in graph if attrs[n]["major_code"] == "7720101")
    it = next(
        n
        for n in graph
        if attrs[n]["major_code"] == "7480201" and attrs[n]["uni_code"] != attrs[med]["uni_code"]
    )
    lines = ["# Đường đi ngắn nhất trong thành phần lớn nhất", ""]
    for title, a, b in [
        ("Điểm cao nhất đến thấp nhất", max(graph, key=score), min(graph, key=score)),
        ("Y khoa đến Công nghệ thông tin", med, it),
        ("Đường kính", *ends),
    ]:
        path = nx.shortest_path(graph, a, b)
        lines.extend([f"## {title} ({len(path) - 1} bước)", ""])
        for i, n in enumerate(path):
            lines.append(f"- {i}. {label(graph, n)} · `{n}`")
        lines.append("")
    print("\n".join(lines))
    (OUT / "shortest_paths.md").write_text("\n".join(lines), encoding="utf8")


def plot(freq, xlabel, ylabel, name):
    fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
    ax.bar(list(freq), list(freq.values()), color="#087e83")
    ax.set(xlabel=xlabel, ylabel=ylabel, title=f"G5 · Phân bố {xlabel.lower()}")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.2)
    fig.savefig(OUT / f"fig_{name}_distribution.png", dpi=170)
    plt.close(fig)


# Tên rút gọn để diễn giải các nhóm nổi bật.
GROUP_NAMES = {
    "73401": "Kinh doanh",
    "72202": "Ngôn ngữ và văn hóa nước ngoài",
    "73403": "Kế toán – kiểm toán",
    "73402": "Tài chính – ngân hàng – bảo hiểm",
    "74802": "Công nghệ thông tin",
    "78101": "Du lịch",
    "76201": "Nông nghiệp",
    "78501": "Quản lý tài nguyên và môi trường",
    "75102": "Công nghệ kỹ thuật cơ khí",
    "75202": "Kỹ thuật điện, điện tử và viễn thông",
    "75201": "Kỹ thuật cơ khí",
    "74801": "Máy tính",
    "71402": "Đào tạo giáo viên",
    "72290": "Nhân văn khác",
    "71401": "Khoa học giáo dục",
    "77202": "Dược học",
    "77201": "Y học",
    "77206": "Kỹ thuật y học",
}


def community_table(graph, parts):
    rows = []
    for i, p in enumerate(parts, 1):
        members = [graph.nodes[n] for n in sorted(p)]
        groups = Counter(a["major_group"] for a in members if a["major_group"]).most_common(3)
        schools = Counter(a["uni_code"] for a in members).most_common(3)
        names = {a["uni_code"]: a["uni_name"] for a in members}
        scores = [a["score"] for a in members]

        def title(code):
            example = next(a["major_name"] for a in members if a["major_group"] == code)
            return GROUP_NAMES.get(code, f"ví dụ {example}")

        topic = title(groups[0][0]) if groups else "Chưa rõ nhóm"
        rows.append(
            dict(
                community=i,
                size=len(p),
                mean_score=round(sum(scores) / len(p), 3),
                min_score=min(scores),
                max_score=max(scores),
                top_groups="; ".join(f"{code} {title(code)} ({k})" for code, k in groups),
                top_schools="; ".join(f"{names[u]} [{u}] ({k})" for u, k in schools),
                label=f"{topic} · {min(scores):g}–{max(scores):g}",
            )
        )
    pd.DataFrame(rows).to_csv(OUT / "communities.csv", index=False)


def export_graph(graph, year):
    nodes = pd.DataFrame.from_dict(dict(graph.nodes(data=True)), orient="index")
    nodes["eccentricity"] = nodes.eccentricity.astype("Int64")
    nodes.to_csv(OUT / "nodes.csv", index_label="id")
    for key in ["degree", "betweenness"]:
        top = nodes.sort_values(key, ascending=False, kind="stable").head(10)
        top.to_csv(OUT / f"top_{key}.csv", index_label="id")
    nx.to_pandas_edgelist(graph)[
        ["source", "target", "weight", "diff", "type", "shared_combos"]
    ].to_csv(OUT / "edges.csv", index=False)
    # GEXF dành type cho hướng cạnh. Dùng relation trong NetworkX rồi đổi tên cột XML.
    for _, _, attrs in graph.edges(data=True):
        attrs["relation"] = attrs.pop("type")
    nx.set_node_attributes(graph, {n: label(graph, n) for n in graph}, "label")
    path = OUT / f"g5_{year}.gexf"
    xml = (
        "\n".join(nx.generate_gexf(graph, prettyprint=False))
        .replace('title="relation"', 'title="type"')
        .encode()
    )
    xml = b'<?xml version="1.0" encoding="UTF-8"?>\n' + xml
    if len(xml) > 50_000_000:
        path = path.with_suffix(".gexf.gz")
        xml = gzip.compress(xml, mtime=0)
    path.write_bytes(xml)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--year", type=int, default=2026)
    parser.add_argument("--gap", type=float, default=1.0)
    args = parser.parse_args()
    times = {}
    OUT.mkdir(parents=True, exist_ok=True)
    with (
        timer(times, "load"),
        closing(sqlite3.connect("file:data/eduradar.db?mode=ro&immutable=1", uri=True)) as db,
    ):
        data, counts = load(db, args.year)
        graph = build(data, args.year, args.gap)
        if args.year == 2026:
            export_colab(db, data)
    with timer(times, "basic"):
        components = partition(graph, nx.connected_components(graph), "component_id")
        lcc = graph.subgraph(components[0]).copy()
        sizes = Counter(map(len, components))
        stats = dict(
            year=args.year,
            gap=args.gap,
            funnel=counts,
            nodes=len(graph),
            edges=graph.number_of_edges(),
            edge_types=Counter(nx.get_edge_attributes(graph, "type").values()),
            density=nx.density(graph),
            clustering=nx.average_clustering(graph),
            components=len(components),
            component_sizes=sizes,
            lcc=len(lcc),
            lcc_pct=100 * len(lcc) / len(graph),
            isolates=sizes[1],
        )
        pd.DataFrame(
            [(i, len(p), ";".join(sorted(p))) for i, p in enumerate(components, 1)],
            columns=["component_id", "size", "members"],
        ).to_csv(OUT / "components.csv", index=False)
        nx.set_node_attributes(graph, dict(graph.degree), "degree")
        nx.set_node_attributes(graph, nx.degree_centrality(graph), "degree_centrality")
    with timer(times, "betweenness"):
        nx.set_node_attributes(
            graph, nx.betweenness_centrality(graph, normalized=True), "betweenness"
        )
    with timer(times, "eccentricity"):
        ecc, ends = distances(lcc, stats)
        nx.set_node_attributes(graph, ecc, "eccentricity")
    with timer(times, "paths"):
        paths(lcc, ends)
    with timer(times, "louvain"):
        parts = partition(
            graph, nx.community.louvain_communities(graph, weight="weight", seed=42), "community"
        )
        stats.update(
            communities=len(parts),
            modularity=nx.community.modularity(graph, parts, weight="weight"),
        )
        community_table(graph, parts)
    with timer(times, "export"):
        plot(Counter(dict(graph.degree).values()), "Bậc", "Số chương trình", "degree")
        distribution = pd.read_csv(OUT / "distance_distribution.csv", index_col="distance")
        plot(distribution.pairs.to_dict(), "Khoảng cách (bước)", "Số cặp nút", "distance")
        export_graph(graph, args.year)
    stats["seconds"] = times
    print(pd.Series(stats).to_string())
    (OUT / "summary.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf8"
    )


if __name__ == "__main__":
    main()
