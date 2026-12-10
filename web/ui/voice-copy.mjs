const columns = [
  "Language",
  "Title",
  "Text",
  "Unlock condition",
  "Source ID",
  "Recording set",
  "Source revision",
];

function spreadsheetCell(value) {
  // A spreadsheet must treat source text as data, even if it starts with "=".
  const text = /^\s*[=+\-@]/u.test(value) ? "'" + value : value;
  return /[\t\r\n"]/.test(text) ? '"' + text.replaceAll('"', '""') + '"' : text;
}

function comparisonTable(rows) {
  return [columns, ...rows]
    .map((row) => row.map(spreadsheetCell).join("\t"))
    .join("\r\n");
}

const voicePage = document.querySelector(".character-voice");
if (voicePage) {
  for (const actions of voicePage.querySelectorAll(".voice-copy-actions")) {
    const status = actions.querySelector('[role="status"]');
    const manual = actions.querySelector("textarea");
    actions.hidden = false;
    actions.addEventListener("click", async (event) => {
      const button = event.target.closest("[data-copy-link], [data-copy-rows]");
      if (!button) return;
      const value = button.hasAttribute("data-copy-link")
        ? new URL(button.dataset.copyLink, location.origin).href
        : comparisonTable(JSON.parse(button.dataset.copyRows));

      manual.hidden = true;
      status.textContent = "";
      try {
        await navigator.clipboard.writeText(value);
        status.textContent = voicePage.dataset.copySuccess;
      } catch {
        manual.value = value;
        manual.hidden = false;
        manual.focus();
        manual.select();
        status.textContent = voicePage.dataset.copyManual;
      }
    });
  }

  const openSharedLine = () => {
    if (!location.hash.startsWith("#voice-")) return;
    let id;
    try {
      id = decodeURIComponent(location.hash.slice(1));
    } catch {
      return;
    }
    const record = document.getElementById(id);
    if (!record?.matches(".voice-records > li")) return;
    record.querySelector("details").open = true;
    record.scrollIntoView({ block: "start" });
  };
  openSharedLine();
  window.addEventListener("hashchange", openSharedLine);
}
