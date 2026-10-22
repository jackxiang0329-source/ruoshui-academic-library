# -*- coding: utf-8 -*-
r"""纯 tikz 图表生成模块（避免 pgfplots 在此环境坐标解析损坏的问题）。
提供：折线图 line_chart / 竖向条形图 bar_chart / 横向条形图 hbar_chart。
生成的代码片段由 data/*.tex 引入，中文标签经 xeCJK 渲染。"""


def line_chart(series, fname, ylabel, caption, colors,
               x_step=4, y_ticks=5, fig_w=12.0, fig_h=5.2):
    """series: {名称: [(年份, 数值), ...]}；输出折线图到 data/fname。"""
    import io, os
    years = sorted({y for pts in series.values() for y, _ in pts})
    y0, y1 = years[0], years[-1]
    m = max(v for pts in series.values() for _, v in pts)
    span = (y1 - y0) or 1

    def X(y):
        return (y - y0) / span * fig_w

    def Y(v):
        return v / m * fig_h

    L = ["\\begin{figure}[htbp]", "\\centering",
         "\\resizebox{\\textwidth}{!}{\\begin{tikzpicture}",
         "\\draw[->,thick] (-0.25,0) -- (%.2f,0) node[right,font=\\scriptsize]{年份};" % (fig_w + 0.4),
         "\\draw[->,thick] (0,-0.2) -- (0,%.2f) node[above,font=\\scriptsize]{%s};" % (fig_h + 0.35, ylabel)]
    # 横向网格 + y 刻度
    for i in range(y_ticks + 1):
        yy = i / y_ticks * fig_h
        L.append("\\draw[gray!25] (0,%.2f) -- (%.2f,%.2f);" % (yy, fig_w, yy))
        L.append("\\node[left,font=\\scriptsize] at (0,%.2f) {%d};" % (yy, round(m * i / y_ticks)))
    # x 刻度（关键年份）
    for y in range(y0, y1 + 1, x_step):
        L.append("\\node[below,font=\\scriptsize] at (%.2f,0) {%d};" % (X(y), y))
    # 折线
    for i, (name, pts) in enumerate(series.items()):
        pts = sorted(pts)
        coords = " -- ".join("(%.2f,%.2f)" % (X(y), Y(v)) for y, v in pts)
        L.append("\\draw[%s,thick] %s;" % (colors[i % len(colors)], coords))
        for y, v in pts:
            L.append("\\fill[%s] (%.2f,%.2f) circle (1.3pt);" % (colors[i % len(colors)], X(y), Y(v)))
    # 图例（每行最多 4 项）
    n = len(series)
    for r in range((n + 3) // 4):
        items = list(series.items())[r * 4:(r + 1) * 4]
        txt = "\\hspace{1.2em}".join(
            "\\textcolor{%s}{\\rule{4pt}{1.2pt}\\;%s}" % (colors[(i + r * 4) % len(colors)], name)
            for i, (name, _) in enumerate(items))
        L.append("\\node[anchor=north west,font=\\scriptsize] at (0.1,%.2f) {%s};"
                 % (fig_h - 0.1 - r * 0.5, txt))
    L += ["\\end{tikzpicture}}", "\\caption{%s}" % caption, "\\end{figure}"]
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", fname)
    with io.open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("[ok] -> data\\%s" % fname)


def bar_chart(items, fname, ylabel, caption, color="teal!70", rotate=False,
              fig_w=None, fig_h=5.0, show_val=True):
    """items: [(标签, 数值)]；竖向条形图。"""
    import io, os
    n = len(items)
    m = max(v for _, v in items)
    fig_w = fig_w or max(9.0, n * 1.35)
    bw = fig_w / n * 0.62
    L = ["\\begin{figure}[htbp]", "\\centering",
         "\\resizebox{\\textwidth}{!}{\\begin{tikzpicture}",
         "\\draw[->,thick] (-0.3,0) -- (%.2f,0);" % (fig_w + 0.4),
         "\\draw[->,thick] (0,-0.2) -- (0,%.2f) node[above,font=\\scriptsize]{%s};" % (fig_h + 0.35, ylabel)]
    for i in range(6):
        yy = i / 5 * fig_h
        L.append("\\draw[gray!25] (0,%.2f) -- (%.2f,%.2f);" % (yy, fig_w, yy))
        L.append("\\node[left,font=\\scriptsize] at (0,%.2f) {%d};" % (yy, round(m * i / 5)))
    for i, (label, v) in enumerate(items):
        x = 0.25 + i * (fig_w - 0.5) / n
        h = v / m * fig_h
        L.append("\\fill[%s] (%.2f,0) rectangle (%.2f,%.2f);" % (color, x, x + bw, h))
        if show_val:
            L.append("\\node[above,font=\\scriptsize] at (%.2f,%.2f) {%d};" % (x + bw / 2, h + 0.08, v))
        if rotate:
            L.append("\\node[below,font=\\scriptsize,rotate=45,anchor=north east] at (%.2f,0) {%s};"
                     % (x + bw / 2, label))
        else:
            L.append("\\node[below,font=\\scriptsize] at (%.2f,0) {%s};" % (x + bw / 2, label))
    L += ["\\end{tikzpicture}}", "\\caption{%s}" % caption, "\\end{figure}"]
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", fname)
    with io.open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("[ok] -> data\\%s" % fname)


def hbar_chart(items, fname, xlabel, caption, color="blue!60", bar_h=0.55):
    """items: [(标签, 数值)]；横向条形图（Top 榜）。"""
    import io, os
    n = len(items)
    m = max(v for _, v in items)
    fig_w = 13.0
    fig_h = n * 0.9
    L = ["\\begin{figure}[htbp]", "\\centering",
         "\\resizebox{\\textwidth}{!}{\\begin{tikzpicture}",
         "\\draw[->,thick] (-0.2,0) -- (%.2f,0) node[right,font=\\scriptsize]{%s};" % (fig_w + 0.4, xlabel),
         "\\draw[->,thick] (0,-0.2) -- (0,%.2f);" % (fig_h + 0.3)]
    # 网格 + x 刻度
    for i in range(5):
        xx = i / 4 * fig_w
        L.append("\\draw[gray!25] (%.2f,0) -- (%.2f,%.2f);" % (xx, xx, fig_h))
        L.append("\\node[below,font=\\scriptsize] at (%.2f,0) {%d};" % (xx, round(m * i / 4)))
    for i, (label, v) in enumerate(items):
        y = fig_h - (i + 1) * 0.9 + 0.2
        w = v / m * fig_w
        L.append("\\fill[%s] (0,%.2f) rectangle (%.2f,%.2f);" % (color, y, w, y + bar_h))
        L.append("\\node[right,font=\\scriptsize] at (%.2f,%.2f) {%d};" % (w + 0.1, y + bar_h / 2 - 0.05, v))
        L.append("\\node[left,font=\\scriptsize,anchor=north east] at (-0.05,%.2f) {%s};"
                 % (y + bar_h / 2, label))
    L += ["\\end{tikzpicture}}", "\\caption{%s}" % caption, "\\end{figure}"]
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", fname)
    with io.open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("[ok] -> data\\%s" % fname)
