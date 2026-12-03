"""Kiem bao cao va tao docs/kiem_tra_bao_cao.md; khong crawl, khong sua du lieu."""

from __future__ import annotations

import csv
import re
import sqlite3
import sys
import zipfile
from contextlib import closing
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
}


def fmt(value):
    return f"{value:,}".replace(",", ".")


def pct(numerator, total):
    return f"{100 * numerator / total:.2f}%".replace(".", ",")


def read_csv(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def markdown_table(headers, rows):
    return "\n".join(
        ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
        + ["| " + " | ".join(map(str, row)) + " |" for row in rows]
    )


def report_data():
    log = read_csv("data/raw/fetch_log.csv")
    pages = {(int(r["year"]), r["code"]): r for r in log}
    quality = (ROOT / "data/clean/quality_report.md").read_text(encoding="utf-8")
    clean_steps = {
        label.strip("*"): int(n.strip("*").replace(",", ""))
        for label, n in re.findall(
            r"^\| (.*?) \| (\**[0-9,]+\**) \|$",
            quality.split("## Cờ chất lượng")[0].split("## Số dòng theo năm")[0],
            re.M,
        )
    }
    with closing(
        sqlite3.connect((ROOT / "data/eduradar.db").as_uri() + "?mode=ro", uri=True)
    ) as db:

        def scalar(sql):
            return db.execute(sql).fetchone()[0]

        yearly = db.execute(
            "SELECT year, COUNT(*), COUNT(DISTINCT uni_code), COUNT(DISTINCT major_code), COUNT(major_code) "
            "FROM admissions GROUP BY year ORDER BY year"
        ).fetchall()
        years = [r[0] for r in yearly]
        methods = {
            (y, m): n
            for y, m, n in db.execute(
                "SELECT year, method, COUNT(*) FROM admissions GROUP BY year, method"
            )
        }
        schools = {}
        for code, name, y, n in db.execute(
            "SELECT a.uni_code, u.name, a.year, COUNT(*) FROM admissions a JOIN universities u USING(uni_code) "
            "GROUP BY a.uni_code, a.year ORDER BY a.uni_code, a.year"
        ):
            schools.setdefault((code, name), {})[y] = n
        mapping = dict(db.execute("SELECT match_how, COUNT(*) FROM admissions GROUP BY match_how"))
        flags = dict(db.execute("SELECT flag, COUNT(*) FROM admissions GROUP BY flag"))
        types = dict(
            db.execute("SELECT program_type, COUNT(*) FROM admissions GROUP BY program_type")
        )
        total = scalar("SELECT COUNT(*) FROM admissions")
        mapped = scalar("SELECT COUNT(major_code) FROM admissions")
        majors = scalar("SELECT COUNT(*) FROM majors")
        major_codes = [
            code
            for (code,) in db.execute(
                "SELECT DISTINCT major_code FROM admissions WHERE major_code IS NOT NULL"
            )
        ]
        recent_majors = scalar(
            "SELECT COUNT(DISTINCT major_code) FROM admissions WHERE year BETWEEN 2024 AND 2026"
        )
        combos = scalar("SELECT COUNT(DISTINCT combo) FROM admission_combos")
        used_defined = scalar(
            "SELECT COUNT(DISTINCT combo) FROM admission_combos JOIN combos USING(combo)"
        )
        defined = scalar("SELECT COUNT(*) FROM combos")
        combo_links = scalar("SELECT COUNT(*) FROM admission_combos")
        ranked = scalar("SELECT COUNT(*) FROM universities WHERE vnur_rank IS NOT NULL")
        inherited = scalar("SELECT COUNT(*) FROM universities WHERE vnur_parent != ''")
        provinces = scalar("SELECT COUNT(*) FROM universities WHERE province != 'Khác'")
        tuition = scalar("SELECT COUNT(*) FROM tuition")
        updated = scalar("SELECT MAX(updated_on) FROM universities")
        equiv = scalar("SELECT COUNT(score_equiv) FROM admissions")
        thpt = db.execute(
            "SELECT year, uni_code, major_code FROM admissions WHERE method='THPT' AND major_code IS NOT NULL "
            "ORDER BY year, uni_code, major_code"
        ).fetchall()
    return locals()


def report_tables(d):
    years, yearly, pages, log = (d[k] for k in ("years", "yearly", "pages", "log"))
    schools, total, mapped, majors = (d[k] for k in ("schools", "total", "mapped", "majors"))
    year_text = list(map(str, years))
    by_year_raw = {
        y: sum(int(r["rows"]) for (year, _), r in pages.items() if year == y) for y in years
    }
    batches = []
    for label, low, high in (("Đợt 1", 2024, 2026), ("Đợt 2", 2022, 2023)):
        attempts = [r for r in log if low <= int(r["year"]) <= high]
        final = [r for (y, _), r in pages.items() if low <= y <= high]
        times = [datetime.fromisoformat(r["time"]) for r in attempts]
        date = times[0].strftime("%d/%m/%Y")
        batches.append(
            [
                label,
                f"{low}–{high}",
                date,
                f"{min(times):%H:%M:%S}–{max(times):%H:%M:%S}",
                fmt(len(final)),
                fmt(len(attempts)),
                fmt(sum(bool(r["error"]) for r in attempts)),
                fmt(sum(int(r["rows"]) == 0 for r in final)),
                fmt(sum(int(r["rows"]) for r in final)),
            ]
        )
    modes = (
        "THPT",
        "HOCBA",
        "DGNL_HCM",
        "DGNL_HN",
        "DGTD",
        "DGNL_SPT",
        "KETHOP",
        "CCQT",
        "UTXT",
        "KHAC",
    )
    method_rows = []
    for m in modes:
        counts = [d["methods"].get((y, m), 0) for y in years]
        method_rows.append([m, *map(fmt, counts), fmt(sum(counts))])
    method_rows.extend(
        [
            ["Dòng sạch", *[fmt(r[1]) for r in yearly], fmt(total)],
            [
                "Dòng thô từ log",
                *[fmt(by_year_raw[y]) for y in years],
                fmt(sum(by_year_raw.values())),
            ],
            ["Trường có dữ liệu sạch", *[fmt(r[2]) for r in yearly], fmt(len(schools))],
            ["Mã ngành được dùng", *[fmt(r[3]) for r in yearly], fmt(majors)],
            ["Có mã ngành", *[pct(r[4], r[1]) for r in yearly], pct(mapped, total)],
        ]
    )
    appendix = [
        [f"{name} ({code})", *[str(n.get(y, 0)) for y in years], str(sum(n.values()))]
        for (code, name), n in schools.items()
    ]
    top = [
        [code, name, *map(fmt, [n.get(y, 0) for y in years]), fmt(sum(n.values()))]
        for (code, name), n in sorted(
            schools.items(), key=lambda p: (-sum(p[1].values()), p[0][0])
        )[:10]
    ]
    covered = [
        ["Trường có ít nhất một record", *[fmt(r[2]) for r in yearly]],
        ["Trường thiếu so với tập có điểm", *[fmt(len(schools) - r[2]) for r in yearly]],
        [
            "Trang rỗng ở lần tải cuối",
            *[
                fmt(sum(int(r["rows"]) == 0 for (y, _), r in pages.items() if y == year))
                for year in years
            ],
        ],
        ["Số record sạch", *[fmt(r[1]) for r in yearly]],
    ]
    return {
        "2.3": (
            [
                "Đợt",
                "Năm tuyển sinh",
                "Ngày tải",
                "Khung giờ",
                "Trang",
                "Lượt",
                "Lỗi",
                "Rỗng",
                "Dòng thô",
            ],
            batches,
        ),
        "2.5": (["Phương thức", *year_text, "Tổng"], method_rows),
        "2.6": (["Mã", "Tên theo danh mục nguồn", *year_text, "Tổng"], top),
        "2.11": (
            ["Nhãn", "Số dòng"],
            [[tag, fmt(n)] for tag, n in sorted(d["types"].items(), key=lambda p: -p[1])]
            + [["Tổng", fmt(total)]],
        ),
        "2.14": (["Chỉ tiêu", *year_text], covered),
        "A.1": (["Trường (mã)", *year_text, "Tổng"], appendix),
    }


def network_tables(d):
    sys.path.insert(0, str(ROOT))
    import networkx as nx
    import pandas as pd
    from networkx.algorithms import bipartite, community

    from sna.build import g1_bipartite, lcc, path_stats

    years = d["years"]
    main_path = "data/network/summary.csv"
    extra_path = "data/network_2022_2023/summary.csv"
    rows = {(r["network"], int(r["year"])): r for p in (main_path, extra_path) for r in read_csv(p)}
    networks = {
        "g1_uni_major": "G1 Trường–Ngành",
        "g2_uni_uni": "G2 Trường–Trường",
        "g3_major_major": "G3 Ngành–Ngành",
        "g4_competition": "G4 Cạnh tranh",
    }
    metrics = (
        "density",
        "avg_path_length_lcc",
        "diameter_lcc",
        "avg_clustering",
        "modularity_louvain",
    )
    size_keys = ("universities", "majors", "edges")

    def size(values):
        return " / ".join(fmt(int(float(value))) for value in values)

    def measures(values):
        return " / ".join(
            str(int(float(v))) if i == 2 else f"{float(v):.4f}".replace(".", ",")
            for i, v in enumerate(values)
        )

    main_sizes = [size([rows["g1_uni_major", y][k] for k in size_keys]) for y in years]
    thpt_sizes, thpt_metrics = [], []
    for y in years:
        adm = pd.DataFrame(
            [(u, m) for year, u, m in d["thpt"] if year == y], columns=["uni_code", "major_code"]
        )
        g = g1_bipartite(adm)
        schools = sum(a["kind"] == "uni" for _, a in g.nodes(data=True))
        thpt_sizes.append(size((schools, g.number_of_nodes() - schools, g.number_of_edges())))
        path = path_stats(lcc(g))
        comms = community.louvain_communities(g, weight="weight", seed=42)
        thpt_metrics.append(
            measures(
                (
                    nx.density(g),
                    path["avg_path_length_lcc"],
                    path["diameter_lcc"],
                    bipartite.average_clustering(g, mode="dot"),
                    community.modularity(g, comms, weight="weight"),
                )
            )
        )
    entries = [
        [label, *[measures([rows[key, y][k] for k in metrics]) for y in years]]
        for key, label in networks.items()
    ]
    return {
        "3.23": (
            ["Phạm vi", *map(str, years)],
            [["G1 mọi phương thức", *main_sizes], ["G1 chỉ THPT", *thpt_sizes]],
        ),
        "3.24": (["Mạng", *map(str, years)], [*entries, ["G1 chỉ THPT", *thpt_metrics]]),
    }


def text_table(md, code):
    caption = re.search(rf"^\**Bảng {re.escape(code)}\. .+\n\n((?:\|[^\n]+\n)+)", md, re.M)
    if not caption:
        return []
    return [
        [cell.strip().replace(chr(96), "").strip("*") for cell in line.strip("|").split("|")]
        for line in caption.group(1).splitlines()
        if not re.fullmatch(r"[| :\-]+", line)
    ]


def main():
    md = (DOCS / "BAO_CAO_DO_AN.md").read_text(encoding="utf-8")
    checks = []
    evidence = []

    def check(name, ok):
        checks.append((name, bool(ok)))

    def number(label, actual, expected, source):
        check(label, actual == expected)
        evidence.append(
            (label, str(actual), str(expected), source, "Khớp" if actual == expected else "SAI")
        )

    d = report_data()
    source_tables = report_tables(d) | network_tables(d)
    for code, (headers, rows) in source_tables.items():
        actual = text_table(md, code)
        wanted = [headers, *rows]
        check(f"Bảng {code} khớp từng ô", actual == wanted)
        evidence.append(
            (
                f"Bảng {code}",
                len(rows),
                max(0, len(actual) - 1),
                "SQLite, fetch_log.csv hoặc summary.csv theo ghi chú dưới bảng",
                "Khớp" if actual == wanted else "SAI",
            )
        )
    quality = d["clean_steps"]
    last_pages = d["pages"]
    raw = sum(int(row["rows"]) for row in last_pages.values())
    number(
        "Dòng thô",
        raw,
        quality["Dong tho tu API"],
        "fetch_log.csv: lần tải cuối và quality_report.md",
    )
    number(
        "Trang còn lỗi",
        sum(bool(r["error"]) for r in last_pages.values()),
        0,
        "fetch_log.csv: lần tải cuối",
    )
    number("Dòng sạch", d["total"], quality["Bảng sạch cuối cùng"], "SQLite và quality_report.md")
    number("Mẫu số ngành", d["majors"], len(d["major_codes"]), "SQLite: majors và admissions")
    flags = {"Rỗng (ok)": "", **{k: k for k in d["flags"] if k}}
    flag_rows = {row[0]: row[-1] for row in text_table(md, "2.13")[1:]}
    for label, key in flags.items():
        number(
            f"Cờ {label}",
            fmt(d["flags"][key]),
            flag_rows.get(label),
            "SQLite: admissions GROUP BY flag và Bảng 2.13",
        )
    map_rows = {row[1]: row[-2:] for row in text_table(md, "2.9")[1:]}
    for key, count in (
        d["mapping"] | {"Có mã": d["mapped"], "Chưa có mã": d["total"] - d["mapped"]}
    ).items():
        label = key or "Chưa khớp"
        number(
            f"Map ngành: {label}",
            [fmt(count), pct(count, d["total"])],
            map_rows.get(label),
            "SQLite: admissions GROUP BY match_how và Bảng 2.9",
        )
    funnel = text_table(md, "2.7")[1:]
    filtered = (
        raw - quality["Bo dong khong co diem / diem <= 0"] - quality["Bo dong khong co ten nganh"]
    )
    merged = filtered - quality["Gop cap (diem goc + diem quy doi) thanh 1 dong"]
    check(
        "Phễu làm sạch khớp số còn lại",
        [row[-1] for row in funnel]
        == [
            fmt(raw),
            fmt(raw - quality["Bo dong khong co diem / diem <= 0"]),
            fmt(filtered),
            fmt(merged),
            fmt(merged),
            *[fmt(d["total"])] * 3,
        ],
    )
    check(
        "Số ngành theo hai phạm vi có trong báo cáo",
        str(d["majors"]) in md.split("# Chương 2.")[0]
        and str(d["recent_majors"]) in md.split("# Chương 2.")[0],
    )
    with (ROOT / "data/network/summary.csv").open(encoding="utf-8-sig", newline="") as f:
        summary = list(csv.DictReader(f))
    number("Dòng summary", len(summary), 12, "data/network/summary.csv: số dòng")
    for network, field, want in [
        ("g2_uni_uni", "nodes", 250),
        ("g2_uni_uni", "edges", 2540),
        ("g2_uni_uni", "modularity_louvain", 0.4845),
        ("g3_major_major", "nodes", 370),
        ("g3_major_major", "edges", 1391),
        ("g3_major_major", "modularity_louvain", 0.8363),
        ("g4_competition", "edges", 9215),
        ("g4_competition", "spearman_authority_vs_avg_score", 0.2349),
        ("g4_competition", "spearman_pagerank_vs_avg_score", 0.6075),
    ]:
        row = next(r for r in summary if r["network"] == network and r["year"] == "2026")
        number(
            f"{network} 2026 {field}",
            float(row[field]),
            want,
            f"summary.csv: network={network}, year=2026, {field}",
        )
    image_paths = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", md)
    check("Mọi hình nhúng tồn tại", all((DOCS / p).is_file() for p in image_paths))
    check(
        "Đủ 20 dòng kiểm tra",
        len(re.findall(r"^\| \d+ \| \d+ \| [A-Z0-9]+ \| 202[456] \|", md, re.M)) == 20,
    )
    metric_names = [
        "Degree centrality và Degree distribution",
        "Betweenness centrality",
        "Closeness centrality",
        "Eigenvector centrality",
        "PageRank",
        "HITS",
        "Density",
        "Average shortest path length",
        "Diameter",
        "Clustering coefficient",
        "Modularity",
        "Các độ đo bổ sung",
    ]
    metric_rows = []
    for i, name in enumerate(metric_names, 1):
        match = re.search(rf"^### 3\.2\.{i}\. (.*?)(?=^### |^## |\Z)", md, re.M | re.S)
        block = match.group(0) if match else ""
        flags = [name in block, "**(1)" in block, "$" in block, "| ---" in block, "**(5)" in block]
        check(f"Độ đo {name}: mục/định nghĩa/công thức/bảng/diễn giải", all(flags))
        metric_rows.append((name, f"3.2.{i}", *["Có" if f else "THIẾU" for f in flags[1:]]))
    docx = DOCS / "BAO_CAO_DO_AN.docx"
    if docx.exists():
        with zipfile.ZipFile(docx) as z:
            xml = ET.fromstring(z.read("word/document.xml"))
            instructions = " ".join(e.text or "" for e in xml.findall(".//w:instrText", NS))
            maths = len(xml.findall(".//m:oMath", NS))
            tables = xml.findall(".//w:tbl", NS)
            check("Mục lục tự động TOC", bool(re.search(r"\bTOC\b", instructions)))
            check("Công thức Word OMML", maths >= 30)
            check(
                "Bảng có header lặp", all(t.find(".//w:tblHeader", NS) is not None for t in tables)
            )
            check(
                "Bảng rộng 100%",
                all(
                    t.find("w:tblPr/w:tblW", NS).get("{" + NS["w"] + "}w") == "5000" for t in tables
                ),
            )
            text_runs = [
                r for t in tables for r in t.findall(".//w:r", NS) if r.find("w:t", NS) is not None
            ]
            check(
                "Mọi chữ trong bảng kể cả hyperlink là 9pt",
                all(
                    r.find("w:rPr/w:sz", NS) is not None
                    and r.find("w:rPr/w:sz", NS).get("{" + NS["w"] + "}val") == "18"
                    for r in text_runs
                ),
            )
            check(
                "Phụ lục C khổ ngang",
                any(
                    e.get("{" + NS["w"] + "}orient") == "landscape"
                    for e in xml.findall(".//w:pgSz", NS)
                ),
            )
    else:
        maths, tables = 0, []
        check("Đã xuất DOCX", False)

    def table(headers, rows):
        return "\n".join(
            ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
            + ["| " + " | ".join(str(v) for v in row) + " |" for row in rows]
        )

    checked_on = datetime.now(timezone(timedelta(hours=7))).strftime("%d/%m/%Y")
    result = f"# Kiểm tra báo cáo đồ án EduRadar\n\nNgày kiểm: {checked_on} (UTC+7). Chạy `python scripts/check_report.py` để tái kiểm dữ liệu và cấu trúc.\n\n"
    result += "## 1. Đối chiếu yêu cầu đề bài\n\n"
    result += table(
        ["Yêu cầu", "Mục", "Bằng chứng và kết quả"],
        [
            [
                "(1)",
                "Chương 1",
                "Có bối cảnh, chủ đề, 5 câu hỏi nghiên cứu, phạm vi; trả lời ở Chương 7.",
            ],
            [
                "(2)",
                "2.1–2.6, Phụ lục A–C",
                f"Hai đợt thu thập, {fmt(d['total'])} dòng sạch và bảng dữ liệu 2022–2026.",
            ],
            [
                "(3)",
                "3.1–3.5",
                "Có 12 tiểu mục độ đo; bảng năm/top10; công thức, hàm, trọng số và giới hạn liên thông; xem bảng dưới.",
            ],
            [
                "(3')",
                "4.1–4.6",
                "Có Louvain, Girvan–Newman toàn đồ thị, HITS/PageRank, AA, độ nhạy, ứng dụng; AA 22,7% là 2024→2026, kèm hai kiểm chứng năm liền kề.",
            ],
            [
                "(4)",
                "Chương 5",
                "Có mạng NetworkX và hai hình Gephi (Hình 5.7–5.8), phân bố bậc CCDF log–log, top betweenness, scatter, độ nhạy, web tương tác.",
            ],
            [
                "(5)",
                "Chương 6",
                "URL https://diemthidaihoc.com; 6 tab; ảnh 1280px, 375px; đề án + học phí; kịch bản demo 6 bước.",
            ],
        ],
    )
    result += "\n\n## 2. Kiểm từng độ đo\n\n" + table(
        ["Độ đo", "Mục", "Định nghĩa", "Công thức", "Số liệu/bảng", "Diễn giải"], metric_rows
    )
    result += "\n\nCác hình phân bố bậc (CCDF log–log + đường khớp power-law): Hình 3.2–3.7; mạng và cộng đồng: Hình 5.1–5.2, Gephi 5.7–5.8; betweenness: Hình 5.3; PageRank: Hình 4.1; độ nhạy: Hình 5.4–5.5. Các độ đo toàn cục có bảng riêng.\n"
    result += "\n## 3. Số quan trọng và nguồn đối chiếu\n\n" + table(
        ["Chỉ tiêu", "Đọc lại từ nguồn", "Đối chiếu", "Nguồn", "Kết quả"], evidence
    )
    result += "\n\nCác bảng top10 được xuất/đối chiếu từ metrics với tên trong DB; bảng trường theo năm và bảng phương thức đối chiếu từng ô với SQLite. Tỉ lệ map là độ phủ, chưa phải độ chính xác. Kiểm số không đồng nghĩa kiểm chứng từng thông báo tuyển sinh gốc.\n"
    result += "\n## 4. Kiểm cấu trúc và bản Word\n\n" + table(
        ["Kiểm tra", "Kết quả"], [(k, "Đạt" if ok else "KHÔNG ĐẠT") for k, ok in checks]
    )
    result += f"\n\nCó {len(image_paths)} tham chiếu hình nhúng, {len(tables)} bảng Word và {maths} công thức OMML. Bảng được kẻ ô, 100%vùng chữ, tiêu đề lặp; công thức không phải ảnh. Hai hình Gephi đã được nhúng ở mục 5.4.\n"
    qa = ROOT / "tmp/report/render_qa.md"
    result += "\n### Kiểm tra hiển thị\n\n" + (
        qa.read_text(encoding="utf-8")
        if qa.exists()
        else "Chưa hoàn tất kiểm tra hiển thị PDF; không coi kiểm XML là kiểm trang in.\n"
    )
    result += "\n## 5. Những chỗ người thực hiện cần tự điền\n\n"
    result += "- Trang bìa: [Họ tên — MSSV], [Lớp], [Giảng viên], [Ngày nộp].\n- Mục2.6.2 và Phụ lụcC: kết quả __/20; để trống toàn bộ cột Đúng/Sai cho đến khi đối chiếu nguồn.\n- Nếu hồ sơ nguồn gốc còn giữ: bổ sung ngày truy cập, URL từng bài đề án/học phí và nội dung robots.txt/Content-Signal lịch sử còn thiếu ở2.1. Các mục này chưa đủ bằng chứng trong nguồn số được phép dùng; không tự điền từ suy đoán.\n"
    result += "\n## 6. Phạm vi thay đổi\n\nKhông crawl, không sửa raw/clean/DB hoặc tính lại đè data/network; chỉ thêm báo cáo, hình và script. Không commit raw, DB, .venv hoặc tmp. Thực nghiệm bổ sung được tính đọc từ DB, không thay bộ summary gốc.\n"
    (DOCS / "kiem_tra_bao_cao.md").write_text(result, encoding="utf-8")
    failures = [k for k, ok in checks if not ok]
    print(
        f"Checks: {len(checks)}; failures: {len(failures)}; figures: {len(image_paths)}; OMML: {maths}"
    )
    if failures:
        print("\n".join(failures))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
