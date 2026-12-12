"use strict";

const byId = (id) => document.getElementById(id);
const formatNumber = new Intl.NumberFormat("ja-JP");
const formatDate = new Intl.DateTimeFormat("ja-JP", { dateStyle: "long", timeZone: "UTC" });
const RAIN = "令和6年奥能登豪雨";
const NO_TYPE = "区分なし（木造）";

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text != null) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function sourceLink(url, label) {
  if (typeof url !== "string" || !url.startsWith("https://")) return null;
  const link = element("a", label);
  link.href = url;
  return link;
}

function dateText(value) {
  return value && /^\d{4}-\d{2}-\d{2}$/.test(value) ? formatDate.format(new Date(value)) : "—";
}

function numeral(number, suffix) {
  return formatNumber.format(number) + suffix;
}

function setFigure(id, number, unit) {
  byId(id).replaceChildren(
    document.createTextNode(formatNumber.format(number)),
    element("small", unit)
  );
}

const unitsOf = (rows) => rows.reduce((total, row) => total + row.units, 0);
const isRain = (row) => row.disaster_name.includes(RAIN);

function renderSummary(estates, municipalities, asOf) {
  const rain = estates.filter(isRain);
  setFigure("estate-total", estates.length, "団地");
  setFigure("unit-total", unitsOf(estates), "戸");
  setFigure("rain-total", unitsOf(rain), "戸");
  byId("as-of").textContent = "データの更新日 " + dateText(asOf);

  const rows = [
    ...municipalities.map((name) => [name, estates.filter((row) => row.municipality === name)]),
    ["合計", estates, "total"]
  ];
  byId("summary-rows").replaceChildren(...rows.map(([name, list, className]) => {
    const tr = element("tr", null, className);
    const heading = element("th", name);
    heading.scope = "row";
    const r = list.filter(isRain);
    tr.append(heading, ...[list.length, unitsOf(list), r.length, unitsOf(r)]
      .map((value) => element("td", formatNumber.format(value), "number")));
    return tr;
  }));
}

function popupFor(point) {
  const p = point.properties;
  const container = element("div");
  const title = element("strong", p.name + (p.phase && p.phase !== "一括" ? "（" + p.phase + "）" : ""), "popup-title");
  container.append(
    title,
    element("p", [p.municipality, p.facility].filter(Boolean).join("　")),
    element("p", p.address),
    element("p", numeral(p.units, "戸") + "　" + (p.structure || "")),
    element("p", "着工 " + dateText(p.start_date) + "　完成 " + dateText(p.completion_date))
  );
  if (p.disaster_name === RAIN) container.append(element("p", RAIN, "popup-note"));
  if (p.has_meeting_room === "有") container.append(element("p", "集会所あり", "popup-note"));
  const links = element("p", null, "popup-links");
  const mapLink = sourceLink(p.map_url, "地理院地図");
  if (mapLink) links.append(mapLink);
  container.append(links);
  return container;
}

function setUpMap() {
  const container = byId("map");
  if (!window.L) {
    byId("map-error").hidden = false;
    return null;
  }
  container.hidden = false;
  const map = L.map(container, { scrollWheelZoom: false, minZoom: 5, maxZoom: 18 });
  map.setView([37.2, 136.9], 9);
  L.tileLayer("https://cyberjapandata.gsi.go.jp/xyz/pale/{z}/{x}/{y}.png", {
    attribution: '背景地図 <a href="https://maps.gsi.go.jp/development/ichiran.html">国土地理院</a>',
    noWrap: true
  }).addTo(map);
  return { map, layer: L.featureGroup().addTo(map), markers: new Map() };
}

function drawMap(mapState, estates) {
  if (!mapState) return;
  const { map, layer, markers } = mapState;
  layer.clearLayers();
  markers.clear();
  for (const estate of estates) {
    const list = [];
    for (const point of estate.points) {
      const [lon, lat] = point.geometry.coordinates;
      const p = point.properties;
      const rain = p.disaster_name === RAIN;
      const icon = L.divIcon({ html: "<span></span>", className: rain ? "site-marker rain" : "site-marker", iconSize: [22, 22] });
      const title = p.name + (p.phase && p.phase !== "一括" ? " " + p.phase : "") + (rain ? "（奥能登豪雨）" : "");
      const marker = L.marker([lat, lon], { icon, title, alt: title })
        .bindPopup(popupFor(point))
        .addTo(layer);
      marker.getElement()?.setAttribute("aria-label", title);
      list.push(marker);
    }
    markers.set(estate, list);
  }
  if (layer.getLayers().length) map.fitBounds(layer.getBounds(), { padding: [28, 28], maxZoom: 14, animate: false });
}

function estateRow(row, mapState) {
  const tr = element("tr");
  const title = element("th");
  title.scope = "row";
  title.append(element("span", row.municipality, "city-label"), document.createTextNode(row.name));
  if (isRain(row)) title.append(element("span", "奥能登豪雨", "disaster-label"));
  const address = element("td", row.facility.split(";").join("／"));
  address.append(element("span", row.address.split(";").join("／"), "subvalue"));
  const number = element("td", numeral(row.units, "戸"), "number");
  if (row.n_phases > 1) number.append(element("span", row.n_phases + "工期", "subvalue"));
  const structure = element("td", row.structure.split(";").join("／") || "—");
  const dates = element("td", dateText(row.start_date), "dates");
  dates.append(element("span", "完成 " + dateText(row.completion_date), "subvalue"));
  const links = element("td");
  const actions = element("div", null, "row-links");
  if (mapState) {
    const button = element("button", "地図で表示", "map-action");
    button.type = "button";
    button.setAttribute("aria-label", row.name + "を地図で表示");
    button.addEventListener("click", () => {
      const list = mapState.markers.get(row);
      if (!list || !list.length) return;
      byId("map").scrollIntoView({ block: "center" });
      if (list.length > 1) {
        mapState.map.fitBounds(L.featureGroup(list).getBounds(), { padding: [40, 40], maxZoom: 16, animate: false });
      } else {
        mapState.map.setView(list[0].getLatLng(), 16, { animate: false });
      }
      list[0].openPopup();
      list[0].getElement()?.focus({ preventScroll: true });
    });
    actions.append(button);
  } else {
    const mapLink = sourceLink(row.map_url, "地理院地図");
    if (mapLink) actions.append(mapLink);
  }
  links.append(actions);
  tr.append(title, address, number, structure, dates, links);
  return tr;
}

function normalize(text) {
  return text.normalize("NFKC").replace(/ヶ/g, "ケ").toLocaleLowerCase("ja-JP");
}

// RFC 4180 の CSV を、見出し行をキーにしたオブジェクトの配列にする
function parseCsv(text) {
  const rows = [];
  let row = [], field = "", quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c === '"' && text[i + 1] === '"') { field += '"'; i++; }
      else if (c === '"') quoted = false;
      else field += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") { row.push(field); field = ""; }
    else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      row.push(field); rows.push(row); row = []; field = "";
    } else field += c;
  }
  if (field || row.length) { row.push(field); rows.push(row); }
  const [header, ...body] = rows.filter((r) => r.some(Boolean));
  return body.map((r) => Object.fromEntries(header.map((key, i) => [key, r[i] ?? ""])));
}

function addOptions(select, values) {
  for (const value of values) select.add(new Option(value, value));
  select.disabled = false;
}

function showEstates([collection, rows]) {
  const pointsByEstate = new Map();
  for (const point of collection.features) {
    const id = point.properties.estate_id;
    if (!pointsByEstate.has(id)) pointsByEstate.set(id, []);
    pointsByEstate.get(id).push(point);
  }
  const estates = rows.map((row) => ({
    ...row,
    units: Number(row.units),
    n_phases: Number(row.n_phases),
    types: row.structure_type ? row.structure_type.split(";") : [NO_TYPE],
    points: pointsByEstate.get(row.estate_id) || []
  }));
  const municipalities = [...new Set(estates.map((row) => row.municipality))];
  renderSummary(estates, municipalities, rows[0].as_of);

  const mapState = setUpMap();
  const municipality = byId("municipality");
  const disaster = byId("disaster");
  const structureType = byId("structure-type");
  const query = byId("query");
  addOptions(municipality, municipalities);
  addOptions(disaster, [...new Set(estates.flatMap((row) => row.disaster_name.split(";")))]);
  addOptions(structureType, ["従来型", "まちづくり型", "ふるさと回帰型", NO_TYPE]
    .filter((type) => estates.some((row) => row.types.includes(type))));
  query.disabled = false;

  function render() {
    const terms = normalize(query.value).trim().split(/\s+/).filter(Boolean);
    const filtered = estates.filter((row) => {
      if (municipality.value && row.municipality !== municipality.value) return false;
      if (disaster.value && !row.disaster_name.includes(disaster.value)) return false;
      if (structureType.value && !row.types.includes(structureType.value)) return false;
      const searchable = normalize([row.name, row.facility, row.address, row.municipality].join(" "));
      return terms.every((term) => searchable.includes(term));
    });
    byId("result-count").textContent = filtered.length ?
      numeral(filtered.length, "団地・") + numeral(unitsOf(filtered), "戸を表示") :
      "条件に一致する団地はありません。";
    byId("estate-rows").replaceChildren(...filtered.map((row) => estateRow(row, mapState)));
    byId("estate-table").hidden = filtered.length === 0;
    byId("estate-table").parentElement.hidden = filtered.length === 0;
    drawMap(mapState, filtered);
  }

  for (const control of [municipality, disaster, structureType]) control.addEventListener("change", render);
  query.addEventListener("input", render);
  byId("filters").addEventListener("submit", (event) => event.preventDefault());
  byId("filters").addEventListener("reset", () => setTimeout(render, 0));
  render();
}

function load(url, parse) {
  return fetch(url).then((response) => {
    if (!response.ok) throw new Error("Cannot load " + url + " " + response.status);
    return parse(response);
  });
}

Promise.all([
  load("data/construction-phases.geojson", (response) => response.json()),
  load("data/housing-sites.csv", (response) => response.text().then(parseCsv))
])
  .then(showEstates)
  .catch((error) => {
    byId("result-count").textContent = "団地データを表示できませんでした。「データのダウンロード」欄のリンク先で公開データをご利用ください。";
    console.error(error);
  });
