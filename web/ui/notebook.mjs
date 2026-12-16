import { $, el, t, speakerLabel } from "./dom.mjs";
import { openDialog } from "./dialogs.mjs";
import { readForm, searchIdentity } from "./form-state.mjs";

const historyLimit = 20;
const favoriteLimit = 100;
const prefix = "ark-index:v1:";
const rows = new WeakMap();
let active = "saved";

function read(key) {
  try {
    const data = JSON.parse(localStorage.getItem(prefix + key));
    return Array.isArray(data) ? data.filter((item) => item?.id) : [];
  } catch {
    return [];
  }
}

function write(key, data) {
  try {
    localStorage.setItem(prefix + key, JSON.stringify(data));
    return true;
  } catch {
    window.alert(t("storage_error"));
    return false;
  }
}

function record(search) {
  const { speaker, target, q, interlocutor, lang } = search;
  const labels = [lang.slice(0, 2).toUpperCase()];
  if (speaker) labels.push(t("speaker") + " · " + speaker);
  if (target) labels.push(t("target") + " · " + target);
  if (search.mention_mode === "reference_candidates")
    labels.push(t("reference_mode"));
  if (search.mention_mode === "third_party_candidate")
    labels.push(t("third_party"), interlocutor);
  if (q) labels.push("“" + q + "”");
  if (search.spoilers === "1") labels.push(t("spoilers"));
  const params = new URLSearchParams({ ...search, ui: window.ASI.ui });
  params.delete("targetNames");
  return {
    id: searchIdentity(search),
    label: labels.filter(Boolean).join(" · "),
    params: params.toString(),
  };
}

export function rememberSearch(search) {
  if (!$("keep-history")?.checked) return;
  const item = record(search);
  const others = read("recent").filter((entry) => entry.id !== item.id);
  write("recent", [item, ...others.slice(0, historyLimit - 1)]);
}

function boxes() {
  return [...$("results").querySelectorAll(".line-select")];
}

function selected() {
  return boxes().filter((box) => box.checked);
}

function updateCount() {
  const loaded = boxes();
  const total = loaded.length;
  const count = loaded.filter((box) => box.checked).length;
  $("selection-bar").hidden = !total;
  $("all-lines").checked = count > 0 && count === total;
  $("all-lines").indeterminate = count > 0 && count < total;
  $("selection-count").textContent = count;
  $("copy-lines").disabled = !count;
  $("copy-feedback").textContent = "";
}

export function refreshNotebook() {
  if (!$("selection-bar")) return;
  const ids = new Set(read("saved").map((entry) => entry.id));
  for (const button of $("results").querySelectorAll(".line-save")) {
    const saved = ids.has(button.dataset.key);
    button.setAttribute("aria-pressed", String(saved));
    button.textContent = saved ? "★" : "☆";
  }
  updateCount();
}

export function lineTools(heading, row, search) {
  if (!$("selection-bar")) return;
  const box = el("input", "", "line-select");
  box.type = "checkbox";
  const label = speakerLabel(row) + " · " + row.text.slice(0, 36);
  box.setAttribute("aria-label", t("pick_line") + " · " + label);
  box.onchange = updateCount;
  rows.set(box, row);
  const save = el("button", "☆", "line-save");
  const id = JSON.stringify([row.lang, row.path, row.ordinal, row.revision]);
  save.dataset.key = id;
  save.title = t("saved");
  save.setAttribute("aria-label", t("saved") + " · " + label);
  save.onclick = () => {
    const saved = read("saved");
    const next = saved.filter((item) => item.id !== id);
    if (saved.length === next.length) {
      if (next.length >= favoriteLimit) return window.alert(t("save_full"));
      next.unshift({
        id,
        label: speakerLabel(row) + " · " + row.text,
        source: provenance(row).join(" · "),
        params: record({ ...search, show: readForm().show }).params,
      });
    }
    if (write("saved", next)) refreshNotebook();
  };
  heading.prepend(box);
  heading.append(save);
}

function renderList() {
  const list = $("book-list");
  const entries = read(active);
  list.replaceChildren();
  $("notebook-title").textContent = t(active);
  $("history-setting").hidden = active !== "recent";
  $("clear-entries").disabled = !entries.length;
  if (!entries.length) list.append(el("p", t("empty_book")));
  for (const item of entries) {
    const saved = active === "saved";
    const entry = el("div", "", saved ? "saved-line" : "recent-item");
    const body = el("div");
    if (saved) body.append(el("p", item.label), el("small", item.source));
    const link = el("a", saved ? t("repeat_search") : item.label);
    link.className = saved ? "repeat-search" : "recent-search";
    link.href = "/search?" + new URLSearchParams(item.params);
    body.append(link);
    const remove = el("button", t("remove_entry"), "remove-entry");
    remove.onclick = () => {
      const rest = read(active).filter((entry) => entry.id !== item.id);
      if (write(active, rest)) {
        renderList();
        refreshNotebook();
      }
    };
    entry.append(body, remove);
    list.append(entry);
  }
}

function provenance(row) {
  return [row.lang, row.path, row.ordinal + 1, row.branch, row.revision];
}

function cell(value) {
  const text = String(value ?? "").replace(/[\r\n\t]+/g, " ");
  return /^\s*[=+@-]/.test(text) ? "'" + text : text;
}

function languages() {
  return [...document.querySelectorAll("#export-languages input:checked")];
}

function table() {
  const codes = languages().map((input) => input.value);
  const source = $("include-source").checked;
  const labels = codes.map((code) => code.slice(0, 2).toUpperCase());
  const head = [t("speaker"), ...labels];
  if (source) {
    head.push(t("corpus"), t("source_file"), t("source_line"));
    head.push(t("branch"), t("source_revision"));
  }
  const lines = [head];
  for (const box of selected()) {
    const row = rows.get(box);
    const line = [speakerLabel(row)];
    for (const lang of codes) {
      const match = lang === row.lang ? row : row.variants?.[lang];
      line.push(match?.text ?? "");
    }
    if (source) line.push(...provenance(row));
    lines.push(line);
  }
  return lines.map((line) => line.map(cell).join("\t")).join("\n");
}

export function initNotebook() {
  if (!$("notebook")) return;
  const keep = $("keep-history");
  keep.checked = read("enabled").length > 0;
  keep.onchange = () => {
    const value = keep.checked ? [{ id: "history" }] : [];
    if (!write("enabled", value)) keep.checked = !keep.checked;
  };
  for (const key of ["saved", "recent"]) {
    $("open-" + key).onclick = () => {
      active = key;
      renderList();
      openDialog($("notebook"));
    };
  }
  $("clear-entries").onclick = () => {
    if (window.confirm(t("confirm_clear")) && write(active, [])) {
      renderList();
      refreshNotebook();
    }
  };
  $("all-lines").onchange = (event) => {
    for (const box of boxes()) box.checked = event.target.checked;
    updateCount();
  };
  initExport();
  window.addEventListener("storage", (event) => {
    if (event.key && !event.key.startsWith(prefix)) return;
    keep.checked = read("enabled").length > 0;
    refreshNotebook();
    if ($("notebook").open) renderList();
  });
}

function initExport() {
  const output = $("copy-output");
  const dialog = $("export-lines");
  function prepare() {
    $("copy-confirm").disabled = !languages().length;
    $("manual-copy").hidden = true;
    output.hidden = true;
    output.value = "";
  }
  dialog.onchange = prepare;
  $("copy-lines").onclick = () => {
    prepare();
    openDialog(dialog);
  };
  $("copy-confirm").onclick = async () => {
    const text = table();
    try {
      await navigator.clipboard.writeText(text);
      dialog.close();
      $("copy-feedback").textContent = t("done_copy");
    } catch {
      $("manual-copy").hidden = false;
      output.hidden = false;
      output.value = text;
      output.focus();
      output.select();
    }
  };
}
