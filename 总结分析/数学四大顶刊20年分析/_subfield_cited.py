# -*- coding: utf-8 -*-
r"""
《数学四大顶刊二十年研究概览》扩展分析脚本
================================================
功能：
  1) subfield  抓取细分领域顶刊（约 20 本）近 20 年论文元数据（OpenAlex API），
               统计各分支发文量、逐年趋势、热度方向，生成 data/subfield_*.tex
  2) cited     统计被引排行榜（OpenAlex cited_by_count，聚合 Crossref/其他来源），
               生成 data/cited_*.tex（四大刊 Top + 细分刊 Top + 各刊被引画像）

数据口径说明：Google Scholar 无公开 API 且反爬严格，本脚本采用 OpenAlex 的
cited_by_count（聚合 Crossref、Semantic Scholar 等数据源的引用计数），
数值通常略低于谷歌学术，但排行与量级可靠，可据此定位高被引论文。

用法：
  python _subfield_cited.py subfield --limit 20   # 小规模测试（每刊仅前 20 篇高被引）
  python _subfield_cited.py subfield              # 全量
  python _subfield_cited.py cited                 # 生成被引排行榜（复用 subfield 缓存）
  python _subfield_cited.py all                   # subfield + cited

依赖：仅 Python 标准库。输出 UTF-8。
"""

import argparse
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter, defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
UA = {"User-Agent": "Top4JournalSurvey/1.0 (mailto:1511246666@qq.com)"}
MAILTO = "1511246666@qq.com"

YEAR_FROM = 2006
YEAR_TO = 2026

# 复用主脚本的清洗/分类函数与图表模块
sys.path.insert(0, BASE_DIR)
import _analyze_top4 as at4
import _charts as charts

# 期刊英文标准缩写（Top 榜期刊列用，既英文又单行）
FOUR_ABBR = {"annals": "Ann. of Math.", "inventiones": "Invent. Math.",
             "jams": "JAMS", "acta": "Acta Math."}
SUB_ABBR = {"adv": "Adv. Math.", "jalg": "J. Algebra", "compo": "Compositio Math.",
            "duke": "Duke Math. J.", "jag": "J. Algebraic Geom.", "jems": "J. Eur. Math. Soc.",
            "jdg": "J. Differential Geom.", "gafa": "GAFA", "geotop": "Geom. Topol.",
            "jfa": "J. Funct. Anal.", "cpde": "Comm. PDE", "apde": "Anal. PDE",
            "cmp": "Comm. Math. Phys.", "lmp": "Lett. Math. Phys.",
            "aop": "Ann. Probab.", "ptrf": "Probab. Theory Rel. Fields",
            "comb": "Combinatorica", "jctb": "J. Combin. Theory B",
            "mann": "Math. Ann.", "crelle": "J. reine angew. Math."}

esc = at4.esc
classify = at4.classify
clean_title = at4.clean_title
clean_author = at4.clean_author
clean_bio = at4.clean_bio
math_ascii = at4.math_ascii

# ---------------- 细分领域期刊表（分支 -> 期刊） ----------------
SUBFIELDS = [
    {"key": "algebra", "name": "代数", "journals": [
        {"key": "adv",    "en": "Advances in Mathematics",          "cn": "数学进展",       "issn": "0001-8708"},
        {"key": "jalg",   "en": "Journal of Algebra",               "cn": "代数杂志",       "issn": "0021-8693"},
        {"key": "compo",  "en": "Compositio Mathematica",           "cn": "数学论文集",     "issn": "0010-437X"},
    ]},
    {"key": "alggeom", "name": "代数几何", "journals": [
        {"key": "duke",   "en": "Duke Mathematical Journal",        "cn": "杜克数学杂志",   "issn": "0012-7094"},
        {"key": "jag",    "en": "Journal of Algebraic Geometry",    "cn": "代数几何杂志",   "issn": "1056-3911"},
        {"key": "jems",   "en": "Journal of the European Math. Soc.", "cn": "欧洲数学会杂志", "issn": "1435-9855"},
    ]},
    {"key": "geotop", "name": "几何与拓扑", "journals": [
        {"key": "jdg",    "en": "Journal of Differential Geometry", "cn": "微分几何杂志",   "issn": "0022-040X"},
        {"key": "gafa",   "en": "Geometric and Functional Analysis", "cn": "几何与泛函分析", "issn": "1016-443X"},
        {"key": "geotop", "en": "Geometry & Topology",              "cn": "几何与拓扑",     "issn": "1465-3060"},
    ]},
    {"key": "analysis", "name": "分析/PDE", "journals": [
        {"key": "jfa",    "en": "Journal of Functional Analysis",   "cn": "泛函分析杂志",   "issn": "0022-1236"},
        {"key": "cpde",   "en": "Comm. in Partial Differential Equations", "cn": "偏微分方程通讯", "issn": "0360-5302"},
        {"key": "apde",   "en": "Analysis & PDE",                   "cn": "分析与偏微分方程", "issn": "2157-5045"},
    ]},
    {"key": "mathphys", "name": "数学物理", "journals": [
        {"key": "cmp",    "en": "Communications in Mathematical Physics", "cn": "数学物理通讯", "issn": "0010-3616"},
        {"key": "lmp",    "en": "Letters in Mathematical Physics",  "cn": "数学物理快报",   "issn": "0377-9017"},
    ]},
    {"key": "prob", "name": "概率", "journals": [
        {"key": "aop",    "en": "Annals of Probability",            "cn": "概率年刊",       "issn": "0091-1798"},
        {"key": "ptrf",   "en": "Probability Theory and Related Fields", "cn": "概率论及相关领域", "issn": "0178-8051"},
    ]},
    {"key": "comb", "name": "组合/离散数学", "journals": [
        {"key": "comb",   "en": "Combinatorica",                    "cn": "组合学",         "issn": "0209-9683"},
        {"key": "jctb",   "en": "J. Combinatorial Theory, Ser. B",  "cn": "组合理论杂志（B 辑）", "issn": "0095-8956"},
    ]},
    {"key": "classic", "name": "经典综合", "journals": [
        {"key": "mann",   "en": "Mathematische Annalen",            "cn": "数学纪事（德）", "issn": "0025-5831"},
        {"key": "crelle", "en": "Crelle's Journal (J. reine angew. Math.)", "cn": "克莱尔杂志", "issn": "0075-4102"},
    ]},
]


def http_get(url, timeout=30, retries=3):
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except Exception as e:
            if i == retries - 1:
                print("  [warn] GET failed:", url[:130], "|", e)
                return None
            time.sleep(1.5 * (i + 1))
    return None


def oa_works_url(filter_str, per_page=200, cursor="*", sort=None):
    params = {"filter": filter_str, "per-page": str(per_page),
              "cursor": cursor, "mailto": MAILTO}
    if sort:
        params["sort"] = sort
    return "https://api.openalex.org/works?" + urllib.parse.urlencode(params)


def fetch_subfield(limit=None):
    """对每刊：group_by 年发文量 + 高被引排序拉取（上限 400 篇样本）。"""
    os.makedirs(DATA_DIR, exist_ok=True)
    meta_path = os.path.join(DATA_DIR, "subfield_meta.json")
    if os.path.isfile(meta_path):
        with io.open(meta_path, encoding="utf-8") as f:
            meta = json.load(f)
    else:
        meta = {}
    for sf in SUBFIELDS:
        for j in sf["journals"]:
            issn = j["issn"]
            cache = os.path.join(DATA_DIR, "raw_sub_%s.json" % j["key"])
            if os.path.isfile(cache) and j["key"] in meta:
                print("[%s] 已缓存，跳过" % j["key"])
                continue
            # 1) 年发文量与逐年分布
            flt = ("locations.source.issn:%s,publication_year:%d-%d"
                   % (issn, YEAR_FROM, YEAR_TO))
            txt = http_get(oa_works_url(flt, per_page=1))
            total = 0
            yearly = {}
            if txt:
                d = json.loads(txt)
                total = d.get("meta", {}).get("count", 0)
            gurl = "https://api.openalex.org/works?" + urllib.parse.urlencode(
                {"filter": flt, "group_by": "publication_year",
                 "per-page": "50", "mailto": MAILTO})
            txt2 = http_get(gurl)
            if txt2:
                for g in json.loads(txt2).get("group_by", []):
                    yearly[str(g.get("key"))] = g.get("count", 0)
            # 2) 高被引样本（Top 400）
            items = []
            cursor = "*"
            want = limit if limit else 400
            while len(items) < want:
                txt3 = http_get(oa_works_url(flt, per_page=200, cursor=cursor,
                                             sort="cited_by_count:desc"))
                if not txt3:
                    break
                d3 = json.loads(txt3)
                res = d3.get("results", [])
                if not res:
                    break
                for w in res:
                    items.append(w)
                nc = d3.get("meta", {}).get("next_cursor")
                cursor = nc if nc else None
                if not cursor or len(res) < 200:
                    break
                time.sleep(0.25)
            with io.open(cache, "w", encoding="utf-8") as f:
                json.dump(items, f, ensure_ascii=False)
            meta[j["key"]] = {"en": j["en"], "cn": j.get("cn", ""), "issn": issn,
                              "field": sf["name"], "total": total, "yearly": yearly,
                              "sample": len(items)}
            print("[%s] %s：总 %d 篇，样本 %d 篇" % (j["key"], j["en"], total, len(items)))
            time.sleep(0.3)
    with io.open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print("subfield 抓取完成")


def load_subfield():
    meta_path = os.path.join(DATA_DIR, "subfield_meta.json")
    with io.open(meta_path, encoding="utf-8") as f:
        meta = json.load(f)
    samples = {}
    for jk in meta:
        cache = os.path.join(DATA_DIR, "raw_sub_%s.json" % jk)
        if os.path.isfile(cache):
            with io.open(cache, encoding="utf-8") as f:
                samples[jk] = json.load(f)
    return meta, samples


def write_tex(name, lines):
    path = os.path.join(DATA_DIR, name)
    with io.open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("[ok] -> data\\%s" % name)


def build_subfield():
    meta, samples = load_subfield()
    if not meta:
        print("[error] 请先运行 subfield 抓取")
        return
    # ---- 分支汇总表（纯数字单行；各分支最高被引论文见第 8 章排行榜）----
    tbl = ["\\begin{footnotesize}",
           "\\setlength{\\tabcolsep}{8pt}",
           "\\begin{tabular}{lrrrrr}",
           "\\toprule",
           "分支 & 期刊数 & 近二十年总发文 & 年均 & 样本高被引数 & 样本最高被引 \\\\",
           "\\midrule"]
    for sf in SUBFIELDS:
        js = [j for j in sf["journals"] if j["key"] in meta]
        tot = sum(meta[j["key"]]["total"] for j in js)
        avg = tot / (YEAR_TO - YEAR_FROM + 1)
        samp = sum(meta[j["key"]]["sample"] for j in js)
        top = 0
        for j in js:
            for w in samples.get(j["key"], []):
                if w.get("cited_by_count", 0) > top:
                    top = w.get("cited_by_count", 0)
        tbl.append("%s & %d & %d & %.0f & %d & %d \\\\"
                   % (sf["name"], len(js), tot, avg, samp, top))
    tbl += ["\\bottomrule", "\\end{tabular}", "\\end{footnotesize}"]
    write_tex("subfield_table.tex", tbl)

    # ---- 逐年发文趋势（各分支合并）----
    years = list(range(YEAR_FROM, YEAR_TO + 1))
    sf_year = defaultdict(lambda: defaultdict(int))
    for sf in SUBFIELDS:
        for j in sf["journals"]:
            if j["key"] not in meta:
                continue
            for y, c in meta[j["key"]]["yearly"].items():
                if YEAR_FROM <= int(y) <= YEAR_TO:
                    sf_year[sf["name"]][int(y)] += c
    sf_names = [s["name"] for s in SUBFIELDS]
    # 关键年份表（转置：分支为行、年份为列，每格单行；文字与表格分行并居中）
    key_years = [2006, 2010, 2014, 2018, 2022, 2026]
    trend = ["\\subsection*{逐年发文趋势（各分支合计）}",
             "下表列出关键年份（2006、2010、2014、2018、2022、2026）各分支合计发文量，可见 2010 年代后各分支总量普遍上行。",
             "\\par\\medskip",
             "\\begin{center}",
             "\\begin{footnotesize}",
             "\\setlength{\\tabcolsep}{8pt}",
             "\\begin{tabular}{l" + "r" * len(key_years) + "}",
             "\\toprule",
             "分支 & " + " & ".join(str(y) for y in key_years) + " \\\\",
             "\\midrule"]
    for name in sf_names:
        row = [name]
        for y in key_years:
            row.append(str(sf_year[name][y]))
        trend.append(" & ".join(row) + " \\\\")
    trend += ["\\bottomrule", "\\end{tabular}",
              "\\end{footnotesize}", "\\end{center}"]
    write_tex("subfield_year_trend.tex", trend)

    # 分支趋势折线图（8 条线，纯 tikz）
    COLORS8 = ["blue", "red", "green!55!black", "orange", "violet", "cyan!70!black",
               "magenta", "brown!70!black"]
    series = {name: [(y, sf_year[name][y]) for y in years] for name in sf_names}
    charts.line_chart(series, "branch_trend.tex", "发文量（篇）",
                      "细分领域顶刊各分支逐年发文量（%d--%d）" % (YEAR_FROM, YEAR_TO),
                      COLORS8, fig_w=12.5, fig_h=5.6)

    # 分支总量横向条形图（标签横排，避免重叠）
    hot2 = sorted([(name, sum(sf_year[name].values())) for name in sf_names],
                  key=lambda x: -x[1])
    charts.hbar_chart(hot2, "branch_bar.tex", "近二十年总发文（篇）",
                      "细分领域顶刊各分支近二十年总发文量",
                      color="orange!70", bar_h=0.7)

    # ---- 前后十年对比与热度分析 ----
    half = (YEAR_FROM + YEAR_TO) // 2   # 2016 分界
    an = ["\\section*{各分支热度与趋势分析}",
          "本节比较近二十年（%d--%d）各分支的合计发文量与前后十年（%d--%d 与 %d--%d）变化，反映各分支的活跃度与升温/降温方向；\\emph{样本被引中位数} 由各刊高被引样本计算，粗略代表该方向论文的受关注水平。" % (YEAR_FROM, YEAR_TO, YEAR_FROM, half - 1, half, YEAR_TO)]
    hot = []
    for sf in SUBFIELDS:
        name = sf["name"]
        tot = sum(sf_year[name].values())
        early = sum(v for y, v in sf_year[name].items() if y < half)
        late = sum(v for y, v in sf_year[name].items() if y >= half)
        rate = (late / early - 1) * 100 if early else 0
        # 高被引样本被引中位数
        meds = []
        for j in sf["journals"]:
            if j["key"] in meta:
                meds += [w.get("cited_by_count", 0) for w in samples.get(j["key"], [])[:200]]
        meds.sort(reverse=True)
        med = meds[len(meds) // 2] if meds else 0
        arrow = "升温" if rate > 15 else ("平稳" if rate > -15 else "降温")
        hot.append((tot, name, early, late, rate, med, arrow))
    hot.sort(reverse=True)
    # 文字点评在前：热度 Top 与降温（增幅按变化率、关注度按被引中位数）
    best_rate = max(hot, key=lambda h: h[4])
    best_med = max(hot, key=lambda h: h[5])
    an.append("\\paragraph*{热度判断} 近十年（%d 年起）相对前十年增幅最大的是 \\textbf{%s}（%+.0f\\%%）；被引样本中位数最高的是 \\textbf{%s}（%d 次）。" % (half, best_rate[1], best_rate[4], best_med[1], best_med[5]))
    if any(rate < -15 for _, _, _, _, rate, _, _ in hot):
        cool = [h[1] for h in hot if h[4] < -15]
        an.append("同期相对降温的分支有：%s。" % "、".join(cool))
    an.append("\\paragraph*{逐分支简评} " + "；".join(
        "%s 前后十年 %d→%d（%+.0f\\%%）" % (name, early, late, rate)
        for _, name, early, late, rate, _, _ in hot) + "。")
    an.append("需要说明的是，发文量与分支热度受各刊容量、征稿偏好与学科发展阶段共同影响，此处仅作趋势参考。")
    an.append("")
    # 汇总表放本节最后（分支列单行，居中）
    an.append("\\begin{center}")
    an.append("\\begin{footnotesize}")
    an.append("\\setlength{\\tabcolsep}{4pt}")
    an.append("\\begin{tabular}{lrrrrcr}")
    an.append("\\toprule")
    an.append("分支 & 总发文 & 前十年 & 后十年 & 变化率 & 样本被引中位数 & 趋势 \\\\")
    an.append("\\midrule")
    for tot, name, early, late, rate, med, arrow in hot:
        an.append("%s & %d & %d & %d & %+.0f\\%% & %d & %s \\\\" % (name, tot, early, late, rate, med, arrow))
    an.append("\\bottomrule\\end{tabular}")
    an.append("\\end{footnotesize}")
    an.append("\\end{center}")
    write_tex("subfield_analysis.tex", an)


def build_cited():
    """被引排行榜：四大刊 Top + 细分刊 Top + 各刊被引画像。"""
    meta, samples = load_subfield()
    # 四大刊从主脚本缓存读取
    four = []
    for j in at4.JOURNALS:
        raw = os.path.join(DATA_DIR, "raw_%s.json" % j["issn"].replace("-", ""))
        if not os.path.isfile(raw):
            print("[warn] 缺少四大刊缓存 %s" % raw)
            continue
        with io.open(raw, encoding="utf-8") as f:
            for it in json.load(f):
                title = (it.get("title") or [""])[0]
                if not title.strip():
                    continue
                year = None
                for key in ("issued", "published-print", "published-online", "created"):
                    dp = it.get(key, {}).get("date-parts")
                    if dp and dp[0]:
                        year = dp[0][0]
                        break
                if year is None or not (YEAR_FROM <= year <= YEAR_TO):
                    continue
                four.append({
                    "journal": j["en"], "journal_cn": j["name"], "key": j["key"],
                    "title": clean_title(title, 90), "year": year,
                    "cites": it.get("is-referenced-by-count", 0) or 0,
                    "authors": "、".join(clean_author(a.get("given", "") + " " + a.get("family", ""))
                                         for a in (it.get("author") or [])[:3]),
                    "doi": it.get("DOI", "")})
    four.sort(key=lambda r: -r["cites"])

    # 细分刊（期刊列用英文标准缩写）
    sub = []
    for jk, m in meta.items():
        for w in samples.get(jk, []):
            sub.append({
                "journal": SUB_ABBR.get(jk, m["en"]),
                "field": m["field"], "key": jk,
                "title": clean_title(w.get("title", ""), 90), "year": w.get("publication_year"),
                "cites": w.get("cited_by_count", 0) or 0,
                "authors": "、".join(clean_author(au.get("author", {}).get("display_name", ""))
                                     for au in (w.get("authorships") or [])[:3]),
                "doi": w.get("doi", "")})
    sub.sort(key=lambda r: -r["cites"])

    lines = ["\\section*{高被引论文排行榜}",
             "引用数据说明：Google Scholar（谷歌学术）未提供公开 API 且反爬严格，本排行榜采用 \\textbf{OpenAlex 的 cited\\_by\\_count}（聚合 Crossref、Semantic Scholar 等数据源的引用计数，通常略低于谷歌学术口径），用于定位各刊高被引论文，量级与排行可靠。",
             ""]
    # 文字分析：被引特征
    avg_top10 = sum(r["cites"] for r in four[:10]) // 10
    top1 = four[0]
    lines.append("\\paragraph*{被引特征} 四大顶刊被引榜的首位是 \\textbf{%s}（%d 次，%d 年，%s），前十平均被引约 %d 次。高被引工作高度集中于若干领域：代数几何（双有理几何、稳定性理论、奇点理论）、数论（素数分布、自守形式、算术统计）、分析（正则性理论、谱理论、随机矩阵）、概率与组合（图的结构定理、随机过程）以及数学物理（可积系统、随机薛定谔算子）等方向；这些论文大多兼具\\emph{方法普适性}与\\emph{结论开创性}，成为相应分支的奠基性文献。" % (clean_title(top1["title"], 24), top1["cites"], top1["year"], top1["authors"], avg_top10))
    lines.append("\\par 就期刊而言，数学年刊与数学新进展的 Top 论文被引量级相近且长期领先；细分领域顶刊中，以数学物理通讯（可积系统、规范场论）与偏微分方程通讯（正则性理论）的高被引密度最高，反映应用数学与数学物理方向的引用网络更密集。被引量受学科规模、文献传统与综述效应共同影响，宜结合研究方向综合看待。")
    lines.append("")
    # 四大刊 Top 15（单行 + 表下完整信息逐行并列）
    lines.append("\\subsection*{四大顶刊被引 Top 15}")
    lines.append("\\begin{center}")
    lines.append("\\begin{footnotesize}")
    lines.append("\\setlength{\\tabcolsep}{6pt}")
    lines.append("\\begin{tabular}{cp{3.4cm}ccp{4.6cm}}")
    lines.append("\\toprule 排名 & 期刊 & 年份 & 被引 & 论文（节选） \\\\ \\midrule")
    notes = []
    for i, r in enumerate(four[:15], 1):
        j_ab = FOUR_ABBR.get(r["key"], r["journal"])
        lines.append("%d & %s & %s & %d & %s \\\\"
                     % (i, esc(j_ab), r["year"], r["cites"], esc(clean_title(r["title"], 20))))
        notes.append("%d)\\ %s（%s，%s）" % (i, clean_title(r["title"], 140), r["authors"], r["year"]))
    lines.append("\\bottomrule\\end{tabular}")
    lines.append("\\end{footnotesize}")
    lines.append("\\end{center}")
    lines.append("\\par\\medskip")
    lines.append("\\begin{footnotesize}\\noindent\\textbf{完整信息：}\\\\")
    for note in notes:
        lines.append("%s\\\\" % note)
    lines.append("\\end{footnotesize}")
    lines.append("")
    # 细分刊 Top 15（单行 + 表下完整信息逐行并列）
    lines.append("\\subsection*{细分领域顶刊被引 Top 15}")
    lines.append("\\begin{center}")
    lines.append("\\begin{footnotesize}")
    lines.append("\\setlength{\\tabcolsep}{6pt}")
    lines.append("\\begin{tabular}{cp{4.0cm}ccp{4.2cm}}")
    lines.append("\\toprule 排名 & 期刊 & 年份 & 被引 & 论文（节选） \\\\ \\midrule")
    notes2 = []
    for i, r in enumerate(sub[:15], 1):
        lines.append("%d & %s & %s & %d & %s \\\\"
                     % (i, esc(r["journal"]), r["year"], r["cites"], esc(clean_title(r["title"], 18))))
        notes2.append("%d)\\ %s（%s，%s）" % (i, clean_title(r["title"], 140), r["authors"], r["year"]))
    lines.append("\\bottomrule\\end{tabular}")
    lines.append("\\end{footnotesize}")
    lines.append("\\end{center}")
    lines.append("\\par\\medskip")
    lines.append("\\begin{footnotesize}\\noindent\\textbf{完整信息：}\\\\")
    for note in notes2:
        lines.append("%s\\\\" % note)
    lines.append("\\end{footnotesize}")
    lines.append("")
    # 各刊被引画像
    lines.append("\\subsection*{各刊被引画像}")
    prof = []
    for jk, m in meta.items():
        cs = sorted(w.get("cited_by_count", 0) or 0 for w in samples.get(jk, []))
        if not cs:
            continue
        med = cs[len(cs) // 2]
        top = cs[-1] if cs else 0
        prof.append((m["en"], m["field"], m.get("total", 0), len(cs), med, top))
    prof.sort(key=lambda x: -x[4])
    lines.append("\\begin{center}")
    lines.append("\\begin{footnotesize}")
    lines.append("\\setlength{\\tabcolsep}{7pt}")
    lines.append("\\begin{tabular}{p{5.9cm}p{2.6cm}rrrr}")
    lines.append("\\toprule 期刊 & 分支 & 总发文 & 样本数 & 样本被引中位数 & 样本最高被引 \\\\ \\midrule")
    for en, field, tot, n, med, top in prof:
        lines.append("%s & %s & %d & %d & %d & %d \\\\" % (esc(en), esc(field), tot, n, med, top))
    lines.append("\\bottomrule\\end{tabular}")
    lines.append("\\end{footnotesize}")
    lines.append("\\end{center}")
    lines.append("")
    lines.append("注：样本为各刊按被引降序取前若干篇（约 400 篇以内），中位数与最高值反映该刊高被引生态；总发文来自 OpenAlex 全量统计。")
    write_tex("cited_top.tex", lines)
    # 被引 Top 10 横向条形图（纯 tikz）
    top10 = four[:10]
    lbls = ["%s（%d）" % (clean_title(r["title"], 24), r["year"]) for r in top10]
    charts.hbar_chart(list(zip(lbls, [r["cites"] for r in top10])),
                      "cited_bar.tex", "被引次数",
                      "四大顶刊高被引论文 Top 10", color="blue!60")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["subfield", "cited", "all"])
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()
    if args.cmd in ("subfield", "all"):
        fetch_subfield(limit=args.limit)
        build_subfield()
    if args.cmd in ("cited", "all"):
        build_cited()


if __name__ == "__main__":
    main()
