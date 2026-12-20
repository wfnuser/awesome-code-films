"""Make the two-clock diagram and a local reader. Only the Python standard library."""

from pathlib import Path
from html import escape

HERE = Path(__file__).resolve().parent
# Observations of Dzy's 126s edit. The drawn line joins selected cues only.
# See ../../studies/longest-second.md for links and interpretation.
CUES = [
    (0, 0, "房间里的问题"),
    (2.85, 0, "按下发送"),
    (5.25, 1, "离开发送设备"),
    (10.5, 16, "水下的脉冲"),
    (19, 136, "抵达机房"),
    (27, 161, "分解文字"),
    (33.5, 189, "语义空间"),
    (44, 244, "词与词的关联"),
    (53.5, 351, "模型各层"),
    (60.5, 574, "选择下一个词元"),
    (72.5, 661, "返回"),
    (78.05, 800, "首个词元到达"),
    (81.5, 800, "生成后续回答"),
    (94.5, 800, "拉远到地球"),
    (102.5, 800, "回到房间"),
    (114.5, 800, "尾声"),
    (126, 800, "结束"),
]
L, R, TOP, BASE = 107, 1094, 160, 456
ink, warm, soft, gold = "#f7f1e2", "#ffa16d", "#b1c7c9", "#ffda95"


def x(sec):
    return L + (R - L) * sec / CUES[-1][0]


def y(ms):
    return BASE - (BASE - TOP) * ms / CUES[-1][1]


def render():
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 580" '
        'width="1160" height="580" role="img" aria-labelledby="t d">',
        '<title id="t">一条消息的两只钟</title>',
        '<desc id="d">横轴是观看时间，纵轴是片中的等待毫秒数。'
        "影片播放至 78.05 秒，片中计时停在 800 毫秒，余下 47.95 秒保持不动。</desc>",
        '<rect width="1160" height="580" rx="18" fill="#11282e"/>',
        '<g font-family="PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif">',
    ]

    def label(a, b, txt, size=20, color=soft, anchor="start", weight=400):
        out.append(
            f'<text x="{a:.1f}" y="{b}" font-size="{size}" fill="{color}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{escape(txt)}</text>'
        )

    def rule(a, b, c, d, color, dash="none"):
        out.append(
            f'<path d="M{a:.1f} {b:.1f} L{c:.1f} {d:.1f}" '
            f'fill="none" stroke="{color}" stroke-dasharray="{dash}"/>'
        )

    label(50, 67, "等一个字，要多久？", 36, ink, weight=600)
    label(1100, 62, "THE LONGEST SECOND     /     DZY", 18, soft, "end")
    rule(52, 95, 1104, 95, "#41585c")
    label(L, 134, "片中时间  ·  毫秒", 18)
    split = x(78.05)
    out.append(
        f'<rect x="{split:.1f}" y="{TOP}" width="{R - split:.1f}" '
        f'height="{BASE - TOP}" fill="#1d393c"/>'
    )
    for ms in range(0, 801, 200):
        label(87, y(ms) + 7, str(ms), 19, soft, "end")
        rule(L, y(ms), R, y(ms), "#41585c")
    for sec in [0, 19, 44, 60.5, 78.05, 102.5, 126]:
        a = x(sec)
        rule(a, BASE, a, BASE + 8, soft)
        label(a, BASE + 36, str(sec), 20, warm if sec == 78.05 else soft, "middle")
    pts = " ".join(f"{x(s):.1f},{y(m):.1f}" for s, m, _ in CUES)
    out.append(
        f'<polyline points="{pts}" fill="none" stroke="{warm}" '
        'stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
    )
    rule(split, TOP + 7, split, BASE, warm, "5 6")
    for sec, ms, _ in CUES:
        if sec in [19, 44, 60.5, 78.05, 102.5]:
            out.append(
                f'<circle cx="{x(sec):.1f}" cy="{y(ms):.1f}" r="6.4" '
                f'fill="{gold}" stroke="#11282e" stroke-width="2"/>'
            )
    label(x(19), y(136) - 23, "机房", 21, ink, "middle")
    label(x(44), y(244) - 23, "注意力", 21, ink, "middle")
    label(x(60.5) - 12, y(574) - 18, "选词", 21, ink, "end")
    label(split - 13, 136, "首个词元到达", 21, gold, "end")
    label(x(102.5), 136, "回到房间", 20, ink, "middle")
    label((split + R) / 2, 292, "钟停了", 24, ink, "middle", 600)
    label((split + R) / 2, 330, "还剩 47.95 秒", 22, gold, "middle")
    label(53, 547, "按公开双语版的节点连线，段间为近似值。", 17)
    label(R, 547, "播放时间  ·  秒", 18, soft, "end")
    return "\n".join(out + ["</g>", "</svg>"]) + "\n"


if __name__ == "__main__":
    import json

    svg = render()
    (HERE / "../../art/two-clocks.svg").resolve().write_text(svg, encoding="utf8")
    doc = (HERE / "reader.tmpl").read_text(encoding="utf8")
    build = doc.replace("@@data@@", json.dumps(CUES, ensure_ascii=False)).replace(
        "@@svg@@", svg
    )
    (HERE / "index.html").write_text(build, encoding="utf8")
