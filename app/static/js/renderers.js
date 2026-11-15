export function el(tag, cls, text) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (text !== undefined) e.textContent = text;
  return e;
}

const empty = () => el("span", "empty", "Kuch nahi mila");

/* Har renderer: data leta hai, ek DOM element return karta hai.
   innerHTML use nahi kiya, sirf textContent, taaki XSS na ho. */
const tags = (data) => {
  if (!data.length) return empty();
  const box = el("div", "tags");
  data.forEach((it) => {
    const t = el("span", "tag", it.text);
    if (it.count !== undefined && it.count !== null) t.append(el("em", "", "x" + it.count));
    box.append(t);
  });
  return box;
};

const list = (data) => {
  if (!data.length) return empty();
  const ol = el("ol", "key-list");
  data.forEach((x) => ol.append(el("li", "", String(x))));
  return ol;
};

const rows = (data) => {
  if (!data.length) return empty();
  const box = el("div", "cfd");
  data.forEach((r) => {
    const d = el("div", "cfd-row");
    d.append(el("b", "", r.label), el("span", "", r.value));
    box.append(d);
  });
  return box;
};

export const RENDERERS = { tags, list, rows };

export function renderAnalysis(a) {
  const card = el("section", "card" + (a.wide ? " wide" : ""));
  const h = el("h3", "", a.title);
  if (a.subtitle) h.append(" ", el("small", "", a.subtitle));
  card.append(h);
  const fn = RENDERERS[a.display] || RENDERERS.list;
  card.append(fn(a.data));
  return card;
}