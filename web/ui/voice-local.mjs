const input = document.getElementById("local-voice-files");
const panel = document.getElementById("local-voice-panel");

if (input && panel) {
  const selector = panel.querySelector("select");
  const output = panel.querySelector("[data-local-audio-player]");
  const status = panel.querySelector("[data-local-audio-status]");
  const feedback = document.getElementById("local-voice-feedback");
  const records = document.querySelector(".voice-records");
  const formats = /\.(mp3|wav|ogg|m4a|aac|flac|opus|webm)$/i;
  let choosing = null;
  let active = null;
  let files = [];
  let url = null;

  function release() {
    const audio = output.querySelector("audio");
    if (audio) {
      audio.pause();
      audio.removeAttribute("src");
      audio.load();
      audio.remove();
    }
    if (url) URL.revokeObjectURL(url);
    url = null;
  }

  function clear() {
    release();
    files = [];
    selector.replaceChildren();
    status.textContent = "";
    feedback.textContent = "";
    panel.hidden = true;
    active = null;
  }

  function selectFile(index) {
    release();
    const file = files[index];
    const audio = document.createElement("audio");
    url = URL.createObjectURL(file);
    audio.controls = true;
    audio.preload = "metadata";
    audio.setAttribute("aria-label", panel.dataset.player);
    audio.addEventListener("error", () => {
      if (audio.isConnected) status.textContent = panel.dataset.error;
    });
    status.textContent = file.name;
    audio.src = url;
    output.append(audio);
  }

  records.addEventListener("click", (event) => {
    const button = event.target.closest("[data-local-audio-open]");
    if (!button) return;
    choosing = button;
    feedback.textContent = "";
    button.closest(".voice-copy-actions").after(feedback);
    input.click();
  });

  input.addEventListener("change", () => {
    const selected = Array.from(input.files).filter(
      (file) => file.type.startsWith("audio/") || formats.test(file.name),
    );
    input.value = "";
    if (!choosing) return;
    if (!selected.length) {
      feedback.textContent = panel.dataset.invalid;
      return;
    }
    clear();
    files = selected;
    active = choosing;
    active.closest(".voice-copy-actions").after(panel);
    files.forEach((file, index) => {
      selector.add(new Option(file.name, String(index)));
    });
    selector.closest("label").hidden = files.length < 2;
    panel.hidden = false;
    selectFile(0);
    panel.querySelector("audio").focus();
  });

  selector.addEventListener("change", () => selectFile(Number(selector.value)));
  const closeButton = panel.querySelector("[data-local-audio-clear]");
  closeButton.addEventListener("click", () => {
    const button = active;
    clear();
    button?.focus();
  });
  records.addEventListener(
    "play",
    (event) => {
      for (const audio of records.querySelectorAll("audio")) {
        if (audio !== event.target && !audio.paused) audio.pause();
      }
    },
    true,
  );
  window.addEventListener("pagehide", clear);
}
