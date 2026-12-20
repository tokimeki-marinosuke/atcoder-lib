/* 静的な教材検索。ヘッダーのMkDocs全文検索とは独立し、ページ全体のキー入力は奪わない。 */
(() => {
  "use strict";
  const root = new URL("../", document.currentScript.src);
  const article = document.querySelector("article.md-content__inner");
  if (!article) return;

  function node(tag, text, className) {
    const el = document.createElement(tag);
    if (text) el.textContent = text;
    if (className) el.className = className;
    return el;
  }

  function button(label, action, className) {
    const b = node("button", label, className);
    b.type = "button";
    b.addEventListener("click", action);
    return b;
  }

  const spellings = new Map([
    ["biseact_right", "bisect_right"], ["biseact_left", "bisect_left"],
    ["辞書追加", "辞書 追加"], ["部屋一斉移動", "部屋 一斉移動"],
  ]);
  function normalize(raw) {
    const text = raw.normalize("NFKC").toLowerCase().trim()
      .replace(/\s+/g, " ").replace(/(?:abc[ _-]*)?(\d{3})[ _-]*([a-g])\b/g, "abc$1-$2")
      .replace(/\b(bisect|biseact)[ ._-]+(left|right)\b/g, "$1_$2")
      .replace(/\bdict[ _]+(get|items|pop|setdefault)\b/g, "dict.$1")
      .replace(/\(\)/g, "").replace(/o\([^)]*\)/g, v => v.replaceAll(" ", ""));
    return text.split(" ").map(word => spellings.get(word) || word).join(" ");
  }
  function contains(value, term) {
    if (["<", "<=", ">", ">="].includes(term)) return (value.match(/[<>]=?/g) || []).includes(term);
    return value.includes(term);
  }
  function index(row) {
    const name = normalize(row.title);
    const exact = [row.id];
    if (row.kind === "Python") {
      for (const part of name.split(" / ")) {
        const api = part.split("(")[0];
        exact.push(api, api.split(".").pop());
      }
    }
    const identifiers = exact.map(normalize);
    const aliases = row.aliases.map(normalize);
    return {row, name, identifiers, aliases,
      fields: [name, aliases.join(" "), normalize([row.source, row.summary, row.context, row.method, row.time].join(" ")),
               normalize([row.first, row.trap, row.body].join(" "))]};
  }
  function score(entry, query, terms) {
    const {row, name, identifiers, aliases, fields} = entry;
    let points = 0;
    const matches = [];
    if (identifiers.includes(query)) points += 2000;
    else if (name === query) points += 1500;
    else if (aliases.includes(query)) points += 220;
    for (const term of terms) {
      let weight = 0;
      if (identifiers.includes(term)) weight = 520;
      else if (aliases.includes(term)) weight = 150;
      else if (identifiers.some(id => contains(id, term))) weight = 115;
      else {
        const pos = fields.findIndex(text => contains(text, term));
        if (pos >= 0) weight = [125, 90, 45, 10][pos];
      }
      if (weight) matches.push(term);
      points += weight;
    }
    if (row.source === "教材の小例") points -= 4;
    return {row, points, matches};
  }

  function timeGroup(value) {
    // 判定対象は主解だけ。次数の異なる式や目標値Xを二乗へ丸めない。
    const s = value.replaceAll(" ", "");
    if (/O\(N[XWVMQ]\)|O\(HW\)|O\(NM\)/.test(s)) return "積（NX・HW など）";
    if (/O\(N²\)|O\(N\^2\)/.test(s)) return "二乗";
    if (s.includes("logN") && /[NQ)]logN/.test(s)) return "N log N・Q log N";
    if (s.includes("O(log")) return "対数";
    if (/O\((N|L|K|M|N\+M|N\+Q|V\+E)\)/.test(s)) return "線形・和";
    if (s.includes("O(1)")) return "定数";
    return "その他の式";
  }

  function mountSearch(home) {
    const state = new URL(location.href);
    const section = node("section", "", "lib-search");
    section.setAttribute("aria-label", "教材を検索");
    const search = node("input");
    search.type = "search";
    search.placeholder = "会議　489C　辞書 追加　bisect_right　ぐるぐる";
    search.setAttribute("aria-label", "問題・Python・解法・振り返りを検索");
    search.autocomplete = "off";
    search.value = state.searchParams.get("find") || "";
    const controls = node("div", "", "lib-controls");
    const filters = node("div", "", "lib-filters");
    const info = node("div", "", "lib-info");
    info.setAttribute("role", "status");
    const results = node("div", "", "lib-results");
    const examples = node("div", "", "lib-examples");
    const selects = {};
    let data = null;
    let all = state.searchParams.has("all");
    let composing = false;

    function reset(showAll) {
      for (const select of Object.values(selects)) select.value = "";
      search.value = "";
      all = showAll;
      render();
      search.focus();
    }

    const clear = button("解除", () => reset(false));
    clear.setAttribute("aria-label", "検索とフィルターを全解除");
    controls.append(search, clear, button("全件表示", () => reset(true)));
    for (const phrase of ["会議", "489C", "辞書 追加", "bisect_right", "ぐるぐる"]) {
      examples.append(button(phrase, () => {
        search.value = phrase;
        all = false;
        search.focus();
        render();
      }));
    }
    section.append(controls, filters, examples, info, results);
    if (home) home.append(section);
    else {
      const open = button("教材を検索", () => {
        section.hidden = !section.hidden;
        open.setAttribute("aria-expanded", String(!section.hidden));
        if (!section.hidden) {
          search.focus();
          load();
        }
      }, "lib-open");
      section.hidden = !state.searchParams.has("find") && !all;
      open.setAttribute("aria-expanded", String(!section.hidden));
      article.prepend(open, section);
    }

    function filter(key, title, values) {
      const select = node("select");
      select.setAttribute("aria-label", title);
      select.append(new Option(title, ""));
      for (const value of values) select.append(new Option(value, value));
      select.value = state.searchParams.get(key) || "";
      select.addEventListener("change", () => {
        all = false;
        render();
      });
      selects[key] = select;
      filters.append(select);
    }

    function save() {
      const url = new URL(location.href);
      if (search.value || Object.values(selects).some(s => s.value)) url.searchParams.set("find", search.value);
      else url.searchParams.delete("find");
      if (all) url.searchParams.set("all", "1");
      else url.searchParams.delete("all");
      for (const [key, select] of Object.entries(selects)) {
        if (select.value) url.searchParams.set(key, select.value);
        else url.searchParams.delete(key);
      }
      if (url.href !== location.href) history.replaceState({...history.state, study: null}, "", url);
    }
    function remember(anchor) {
      history.replaceState({...history.state, study: {y: window.scrollY, id: anchor.dataset.id}}, "", location.href);
    }
    function restore() {
      const saved = history.state?.study;
      if (!saved) return;
      const anchor = [...results.querySelectorAll("a")].find(a => a.dataset.id === saved.id);
      if (anchor) requestAnimationFrame(() => {
        anchor.focus({preventScroll: true});
        window.scrollTo({top: saved.y, behavior: "instant"});
      });
    }
    function render() {
      if (!data) return;
      save();
      const raw = normalize(search.value);
      const query = raw.replace(/^前に(?:やった|解いた)/, "").replace(/の(?:やつ|問題)$/, "").trim() || raw;
      const terms = [...new Set(query.split(" ").filter(Boolean))];
      const active = Object.entries(selects).filter(([, s]) => s.value);
      examples.hidden = Boolean(query || active.length || all);
      results.replaceChildren();
      info.replaceChildren();
      if (!query && !active.length && !all) return;
      const candidates = data.filter(({row}) => active.every(([key, s]) =>
        key === "method" ? row.tags.includes(s.value) : row[key] === s.value));
      const ranked = candidates.map(e => score(e, query, terms));
      const best = Math.max(0, ...ranked.map(r => r.matches.length));
      const matches = ranked.filter(r => r.matches.length === best && (!query || best));
      if (query) matches.sort((a, b) => b.points - a.points);
      const loose = best > 0 && best < terms.length;
      const message = !matches.length ? "一致する教材はありません。語を減らすか条件を解除してください。" :
        (loose ? "全語一致なし。一部の語に一致する候補 " : "") + matches.length + "件";
      info.append(node("strong", message));
      for (const [, s] of active) info.append(button(s.value + " ×", () => {
        s.value = "";
        render();
        search.focus();
      }));
      if (!matches.length) {
        const start = node("a", "最初のループから探す");
        start.href = new URL("learning-notes/basics/", root);
        info.append(start, button("すべての条件を解除", () => reset(true)));
      }
      const fragment = document.createDocumentFragment();
      for (const {row, matches: words} of matches) {
        const anchor = node("a", "", "lib-result");
        anchor.href = new URL(row.url, root);
        anchor.dataset.id = row.id;
        const title = node("strong", row.title);
        const detail = node("span", row.summary);
        const reason = words.length ? "一致 " + words.join("・") : row.level;
        title.append(node("small", row.kind + " · " + row.source));
        detail.append(node("small", row.method + "　" + reason));
        anchor.append(title, node("span", row.time, "lib-time"), detail);
        anchor.addEventListener("click", () => remember(anchor));
        fragment.append(anchor);
      }
      results.append(fragment);
    }

    function navigate(event) {
      if (event.isComposing || composing || event.keyCode === 229) return;
      const links = [...results.querySelectorAll("a")];
      const i = links.indexOf(event.target);
      if (event.target === search && event.key === "Enter") {
        event.preventDefault();
        links[0]?.click();
      } else if (["ArrowDown", "ArrowUp"].includes(event.key) && links.length) {
        event.preventDefault();
        const next = event.key === "ArrowDown" ? Math.min(links.length-1, i+1) : i-1;
        (links[next] || search).focus();
      }
    }
    search.addEventListener("compositionstart", () => composing = true);
    search.addEventListener("compositionend", () => { composing = false; render(); });
    search.addEventListener("input", () => {
      all = false;
      if (!composing) render();
    });
    search.addEventListener("keydown", navigate);
    results.addEventListener("keydown", navigate);

    let loading = false;
    async function load() {
      if (data || loading) return;
      loading = true;
      try {
        const response = await fetch(new URL("assets/catalog.json", root));
        if (!response.ok) throw Error(response.status);
        const rows = await response.json();
        const byId = new Map(rows.map(r => [r.id, r]));
        for (const r of rows) {
          r.cost = timeGroup(r.approaches[r.primary].time);
          r.tags = [r.method, ...r.method.split("・"),
                    ...r.related.map(id => byId.get(id)).filter(it => it.kind === "解法").map(it => it.title)];
        }
        data = rows.map(index);
        const choices = key => [...new Set(rows.map(r => r[key]))].sort();
        filter("kind", "分類", ["問題", "Python", "解法", "振り返り"]);
        filter("source", "出典", choices("source"));
        filter("method", "手法", [...new Set(rows.flatMap(r => r.tags))].sort());
        filter("cost", "主な計算量", choices("cost"));
        filter("level", "基本・応用", ["基本", "応用"]);
        render();
        restore();
      } catch (error) {
        info.textContent = "検索データを読み込めませんでした。各一覧のリンクをご利用ください。";
        console.error(error);
      } finally {
        loading = false;
      }
    }
    window.addEventListener("pageshow", e => { if (e.persisted) restore(); });
    if (!section.hidden) load();
  }

  function calculator(mount) {
    const inputs = {};
    const values = {};
    const fields = node("div", "", "lib-fields");
    const output = node("dl");
    output.setAttribute("aria-live", "polite");
    mount.append(fields, output);
    for (const name of ["N", "Q", "X"]) {
      const label = node("label", name);
      const input = node("input");
      input.inputMode = "numeric";
      input.placeholder = name === "X" ? "10000" : "200000";
      input.addEventListener("input", update);
      inputs[name] = input;
      label.append(input);
      fields.append(label);
    }
    for (const title of ["NQ", "NX", "N²", "N log₂N", "Q log₂N", "2^N"]) {
      output.append(node("dt", title));
      values[title] = node("dd");
      output.append(values[title]);
    }
    function parse(el) {
      const text = el.value.normalize("NFKC").trim();
      if (!text) return null;
      if (!/^\d+$/.test(text)) return "非負整数を入力";
      if (text.length > 100) return "100桁まで";
      return BigInt(text);
    }
    function update() {
      const [n, q, x] = Object.values(inputs).map(parse);
      const product = (a, b) => (a*b).toLocaleString("ja");
      const log = (a, b) => {
        if (!a) return "log₂0 は未定義";
        const result = Number(b)*Math.log2(Number(a));
        return result >= 1e12 ? "約 " + result.toExponential(3) :
          result.toLocaleString("ja", {maximumFractionDigits: 2});
      };
      function put(key, fn, ...args) {
        const error = args.find(v => typeof v === "string");
        values[key].textContent = error || (args.includes(null) ? "未計算" : fn(...args));
      }
      put("NQ", product, n, q);
      put("NX", product, n, x);
      put("N²", product, n, n);
      put("N log₂N", log, n, n);
      put("Q log₂N", log, n, q);
      put("2^N", k => {
        if (k <= 60n) return (2n**k).toLocaleString("ja");
        if (k > 1000000000000n) return "log₁₀ ≈ " + (Number(k)*Math.LOG10E*Math.LN2).toExponential(3);
        return "約 " + (Math.floor(Number(k)*Math.log10(2))+1).toLocaleString("ja") + " 桁";
      }, n);
    }
    update();
  }

  const home = document.querySelector("#catalog-home");
  if (home) {
    document.body.classList.add("lib-home");
    const table = article.querySelector("table");
    if (table) table.classList.add("lib-menu");
  }
  const calc = document.querySelector("#cost-calculator");
  if (calc) calculator(calc);
  for (const table of article.querySelectorAll("table")) {
    if (table.classList.contains("lib-menu")) continue;
    const headers = [...table.querySelectorAll("thead th")].map(h => h.textContent);
    if (headers.length < 3 || (!home && !location.pathname.includes("/catalog/"))) continue;
    table.classList.add("lib-table");
    for (const row of table.querySelectorAll("tbody tr")) {
      [...row.cells].forEach((td, i) => td.dataset.label = headers[i]);
    }
  }
  mountSearch(home);
})();
