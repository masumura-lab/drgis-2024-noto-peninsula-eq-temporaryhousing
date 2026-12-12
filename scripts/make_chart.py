"""市町別・建築タイプ区分別の戸数グラフ（charts/municipality-by-structure.svg）を作る。

使い方: python scripts/make_chart.py
data/construction-phases.geojson（工期ごとの戸数と建築タイプ）から集計する。
"""
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
MUNI_ORDER = ["七尾市", "輪島市", "珠洲市", "羽咋市", "内灘町", "志賀町", "宝達志水町", "中能登町", "穴水町", "能登町"]
# 色は区分に固定（順位で変えない）。CVD 検証済みの4色
TYPES = [("従来型", "#257de0"), ("まちづくり型", "#f47230"), ("ふるさと回帰型", "#00b894"), ("区分なし（木造）", "#f2a600")]
INK, INK2, GRID = "#191919", "#666666", "#e4e4e4"


def main():
    feats = json.loads((ROOT / "data/construction-phases.geojson").read_text(encoding="utf-8"))["features"]
    counts = {m: {t: 0 for t, _ in TYPES} for m in MUNI_ORDER}
    as_of = feats[0]["properties"]["as_of"]
    for f in feats:
        p = f["properties"]
        counts[p["municipality"]][p["structure_type"] or "区分なし（木造）"] += p["units"]
    total = sum(sum(c.values()) for c in counts.values())
    vmax = max(sum(c.values()) for c in counts.values())
    step = 500
    axis_max = ((vmax // step) + 1) * step

    W, left, right = 780, 120, 70
    top, bar_h, gap = 132, 24, 10
    plot_w = W - left - right
    H = top + len(MUNI_ORDER) * (bar_h + gap) + 56
    sx = lambda v: left + v / axis_max * plot_w
    font = 'font-family="Noto Sans JP, Hiragino Sans, Yu Gothic, Meiryo, sans-serif"'
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title description">',
        '  <title id="title">令和6年能登半島地震・奥能登豪雨の建設型応急住宅 市町別・建築タイプ区分別の戸数</title>',
        '  <desc id="description">' + escape("、".join(
            f"{m} {sum(counts[m].values()):,}戸（" + "・".join(f"{t}{v:,}" for t, v in counts[m].items() if v) + "）"
            for m in MUNI_ORDER)) + f"。計{total:,}戸。</desc>",
        f'  <rect width="{W}" height="{H}" fill="#FFFFFF"/>',
        f'  <g {font} fill="{INK}">',
        '    <text x="24" y="35" font-size="22" font-weight="700">市町別・建築タイプ区分別の建設型応急住宅</text>',
        f'    <text x="24" y="59" font-size="14" fill="{INK2}">令和6年能登半島地震・奥能登豪雨　{as_of[:4]}年{int(as_of[5:7])}月{int(as_of[8:])}日更新のデータ</text>',
        f'    <text x="{W - 24}" y="59" text-anchor="end" font-size="16" font-weight="700">計 {total:,}戸</text>',
    ]
    # 凡例
    x = 24
    for t, color in TYPES:
        out.append(f'    <rect x="{x}" y="84" width="14" height="14" rx="3" fill="{color}"/>')
        out.append(f'    <text x="{x + 20}" y="96" font-size="14">{escape(t)}</text>')
        x += 20 + len(t) * 14 + 28
    # 目盛り
    y_end = top + len(MUNI_ORDER) * (bar_h + gap)
    for v in range(0, axis_max + 1, step):
        out.append(f'    <line x1="{sx(v):.2f}" y1="{top - 8}" x2="{sx(v):.2f}" y2="{y_end}" stroke="{GRID}"/>')
        out.append(f'    <text x="{sx(v):.2f}" y="{y_end + 20}" text-anchor="middle" font-size="12" fill="{INK2}">{v:,}</text>')
    out.append(f'    <text x="{W - right + 10}" y="{y_end + 20}" font-size="12" fill="{INK2}">戸</text>')
    # 棒（区分の間に2pxの白い隙間、右端だけ角丸）
    for i, m in enumerate(MUNI_ORDER):
        y = top + i * (bar_h + gap)
        out.append(f'    <text x="{left - 12}" y="{y + 17}" text-anchor="end" font-size="14">{m}</text>')
        x0 = 0
        segs = [(t, c, counts[m][t]) for t, c in TYPES if counts[m][t]]
        for j, (t, color, v) in enumerate(segs):
            x1, x2 = sx(x0), sx(x0 + v)
            w = max(x2 - x1 - (2 if j < len(segs) - 1 else 0), 1)
            last = j == len(segs) - 1
            if last and w > 4:
                r = 4
                path = (f"M{x1:.2f},{y} h{w - r:.2f} a{r},{r} 0 0 1 {r},{r} v{bar_h - 2 * r} "
                        f"a{r},{r} 0 0 1 -{r},{r} h-{w - r:.2f} z")
                out.append(f'    <path d="{path}" fill="{color}"><title>{m} {escape(t)} {v:,}戸</title></path>')
            else:
                out.append(f'    <rect x="{x1:.2f}" y="{y}" width="{w:.2f}" height="{bar_h}" fill="{color}"><title>{m} {escape(t)} {v:,}戸</title></rect>')
            x0 += v
        out.append(f'    <text x="{sx(x0) + 8:.2f}" y="{y + 17}" font-size="14" font-weight="700">{x0:,}</text>')
    out.append(f'    <text x="24" y="{H - 12}" font-size="12" fill="{INK2}">石川県の区分（従来型・まちづくり型・ふるさと回帰型）。奥能登豪雨の5団地は区分の記載がなく「木造」。</text>')
    out += ["  </g>", "</svg>", ""]
    (ROOT / "charts/municipality-by-structure.svg").write_text("\n".join(out), encoding="utf-8")
    print("wrote charts/municipality-by-structure.svg", total)


if __name__ == "__main__":
    main()
