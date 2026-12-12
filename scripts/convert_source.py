"""旧リポジトリ（a-masumura/R06-Noto-Peninsula-EQ-temporary-housing）の GeoJSON を、
災害復興GISデータアーカイブの形式（英語列名・JGD2011）に変換する。

使い方: python scripts/convert_source.py <旧GeoJSONのパス> [集計基準日 YYYY-MM-DD]

出力
- data/construction-phases.geojson  1点が石川県「着工済み団地一覧」の1行（団地・工期）
- data/housing-sites.csv            1行が1団地（工期をまとめたもの。代表点は最初の工期の点）
- data/municipality-summary.csv     市町別集計
"""
import csv
import json
import re
import sys
import unicodedata
from collections import OrderedDict
from pathlib import Path

from pyproj import Transformer

ROOT = Path(__file__).resolve().parent.parent
EVENT = "2024-noto-peninsula-eq"
PREF = "石川県"
QUAKE = "令和6年能登半島地震"
RAIN = "令和6年奥能登豪雨"
SOURCE_URL = {
    QUAKE: "https://www.pref.ishikawa.lg.jp/kenju/saigai/r6oukyuukasetsujyuutaku.html",
    RAIN: "https://www.pref.ishikawa.lg.jp/kenju/saigai/r6okunotogouukensetsugataoukyuu.html",
}
# 全国地方公共団体コード順
MUNI_ORDER = ["七尾市", "輪島市", "珠洲市", "羽咋市", "内灘町", "志賀町", "宝達志水町", "中能登町", "穴水町", "能登町"]
# 旧データの県管理仮設住宅団地IDの誤りの訂正（石川県資料「戸あたり単価_R6能登半島地震建設型仮設住宅関係（20251128）」と照合）
PREF_ID_FIX = {("輪島市", "小伊勢町第1団地"): ("W-18", "W-13")}
TO_JGD = Transformer.from_crs(3857, 6668, always_xy=True)


def text(value):
    """康熙部首（⽉・⼭など）を通常の漢字に直し、前後の空白を除く。全角括弧などはそのまま"""
    if value is None:
        return ""
    s = "".join(unicodedata.normalize("NFKC", c) if "⺀" <= c <= "⿟" else c for c in str(value))
    return s.replace("　", " ").strip()


def date(value):
    s = text(value)
    if not s:
        return ""
    m = re.fullmatch(r"(\d{4})/(\d{1,2})/(\d{1,2})", s)
    if not m:
        raise ValueError(f"日付として読めません: {s!r}")
    return f"{int(m[1]):04d}-{int(m[2]):02d}-{int(m[3]):02d}"


def structure_type(s):
    """石川県の3区分（従来型 / まちづくり型 / ふるさと回帰型）。区分の記載がない場合は空欄"""
    for t in ("従来型", "まちづくり型", "ふるさと回帰型"):
        if s.startswith(t):
            return t
    return ""


def fix_id(p):
    pid = text(p["県管理仮設住宅団地ID"])
    old, new = PREF_ID_FIX.get((text(p["自治体名"]), text(p["団地名"])), (None, None))
    return new if pid == old else pid


def name_key(s):
    return s.replace("ヶ", "ケ")


def main(src, as_of):
    gj = json.loads(Path(src).read_text(encoding="utf-8"))
    phases = []
    for f in gj["features"]:
        p = f["properties"]
        x, y = f["geometry"]["coordinates"]
        lon, lat = TO_JGD.transform(x, y)
        disaster = text(p["災害名"])
        term = text(p["工期"])
        st = text(p["建築タイプ"])
        phases.append({
            "object_id": p["ObjectId"],
            "pref_estate_id": fix_id(p),
            "event": EVENT,
            "disaster_name": disaster,
            "prefecture": text(p["都道府県"]),
            "municipality": text(p["自治体名"]),
            "name": text(p["団地名"]),
            "facility": text(p["名称_非公式_"]),
            "phase": f"第{int(term)}期" if term else "",
            "address": text(p["住所"]),
            "units": int(p["戸数"]),
            "structure": st,
            "structure_type": structure_type(st),
            "start_date": date(p["着工日_"]),
            "expected_completion": text(p["完成見込み"]),
            "completion_date": date(p["完成日_"]),
            "provision_end": "",
            "stage": text(p["完成フラグ"]),
            "has_meeting_room": text(p["集会所の有無"]),
            "first_listed": text(p["出典"]),
            "note": text(p["メモ"]),
            "as_of": as_of,
            "progress_source_url": SOURCE_URL[disaster],
            "lat": round(lat, 7),
            "lon": round(lon, 7),
        })

    # 団地にまとめる（同じ市町・同じ団地名。「ヶ」と「ケ」の表記ゆれは同じとみなす）
    order = {m: i for i, m in enumerate(MUNI_ORDER)}
    phases.sort(key=lambda r: (order[r["municipality"]], r["disaster_name"] != QUAKE,
                               r["start_date"], r["object_id"]))
    estates = OrderedDict()
    for r in phases:
        estates.setdefault((r["municipality"], name_key(r["name"])), []).append(r)
    sites = []
    for i, ((muni, _), rows) in enumerate(estates.items(), 1):
        eid = f"NT{i:03d}"
        rows.sort(key=lambda r: (r["phase"] != "", r["phase"], r["start_date"], r["object_id"]))
        if len(rows) == 1 and not rows[0]["phase"]:
            rows[0]["phase"] = "一括"
        for n, r in enumerate(rows, 1):
            r["estate_id"] = eid
            r["phase_id"] = f"{eid}-{n}"
            r["name"] = rows[0]["name"]
        uniq = lambda k: ";".join(OrderedDict.fromkeys(r[k] for r in rows if r[k]))
        first = rows[0]
        sites.append({
            "estate_id": eid,
            "event": EVENT,
            "disaster_name": uniq("disaster_name"),
            "prefecture": first["prefecture"],
            "municipality": muni,
            "name": first["name"],
            "facility": uniq("facility"),
            "address": uniq("address"),
            "units": sum(r["units"] for r in rows),
            "units_completed": sum(r["units"] for r in rows if r["stage"] == "完成"),
            "n_phases": len(rows),
            "phases": ";".join(r["phase"] or "工期記載なし" for r in rows),
            "pref_estate_ids": uniq("pref_estate_id"),
            "structure": uniq("structure"),
            "structure_type": uniq("structure_type"),
            "start_date": min(r["start_date"] for r in rows),
            "completion_date": max(r["completion_date"] for r in rows)
                if all(r["completion_date"] for r in rows) else "",
            "provision_end": "",
            "status": "全期完成" if all(r["stage"] == "完成" for r in rows) else "整備中",
            "has_meeting_room": "有" if any(r["has_meeting_room"] == "有" for r in rows)
                else ("無" if all(r["has_meeting_room"] == "無" for r in rows) else ""),
            "lat": first["lat"],
            "lon": first["lon"],
            "as_of": as_of,
            "progress_source_url": SOURCE_URL[first["disaster_name"]],
            "map_url": f"https://maps.gsi.go.jp/#17/{first['lat']:.6f}/{first['lon']:.6f}/",
        })

    # 点データ（団地・工期）
    point_cols = ["phase_id", "estate_id", "pref_estate_id", "event", "disaster_name", "prefecture", "municipality", "name",
                  "facility", "phase", "address", "units", "structure", "structure_type", "start_date",
                  "expected_completion", "completion_date", "provision_end", "stage", "has_meeting_room",
                  "first_listed", "note", "as_of", "progress_source_url", "map_url"]
    feats = []
    phases.sort(key=lambda r: r["phase_id"])
    for r in phases:
        r["map_url"] = f"https://maps.gsi.go.jp/#17/{r['lat']:.6f}/{r['lon']:.6f}/"
        props = {k: (r[k] if r[k] != "" else None) for k in point_cols}
        feats.append({"type": "Feature", "properties": props,
                      "geometry": {"type": "Point", "coordinates": [r["lon"], r["lat"]]}})
    out = {"type": "FeatureCollection", "name": "construction_phases_points",
           "crs": {"type": "name", "properties": {"name": "urn:ogc:def:crs:EPSG::6668"}}, "features": feats}
    data = ROOT / "data"
    data.mkdir(exist_ok=True)
    with open(data / "construction-phases.geojson", "w", encoding="utf-8") as fp:
        fp.write('{"type":"FeatureCollection","name":"construction_phases_points",\n')
        fp.write('"crs":{"type":"name","properties":{"name":"urn:ogc:def:crs:EPSG::6668"}},\n"features":[\n')
        fp.write(",\n".join(json.dumps(f, ensure_ascii=False, separators=(",", ":")) for f in feats))
        fp.write("\n]}\n")

    with open(data / "housing-sites.csv", "w", encoding="utf-8", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=list(sites[0]))
        w.writeheader()
        w.writerows(sites)

    # 市町別集計（災害別と合計）
    summary = []
    def add(name, row_type, rows):
        q = [s for s in rows if QUAKE in s["disaster_name"]]
        rn = [s for s in rows if RAIN in s["disaster_name"]]
        summary.append({
            "municipality": name, "row_type": row_type,
            "estates": len(rows), "units": sum(s["units"] for s in rows),
            "estates_earthquake": len(q), "units_earthquake": sum(s["units"] for s in q),
            "estates_heavy_rain": len(rn), "units_heavy_rain": sum(s["units"] for s in rn),
            "estates_meeting_room": sum(s["has_meeting_room"] == "有" for s in rows),
            "as_of": as_of,
        })
    for m in MUNI_ORDER:
        rows = [s for s in sites if s["municipality"] == m]
        if rows:
            add(m, "municipality", rows)
    add("合計", "total", sites)
    with open(data / "municipality-summary.csv", "w", encoding="utf-8", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=list(summary[0]))
        w.writeheader()
        w.writerows(summary)
    print(f"{len(phases)} 工期, {len(sites)} 団地, {summary[-1]['units']} 戸")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "2026-03-05")
