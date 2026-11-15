import { el, renderAnalysis } from "./renderers.js";

const $ = (id) => document.getElementById(id);

const SAMPLE = `Discharge Summary

The patient is a 58-year-old male who was admitted with chest pain and shortness of breath. The patient medical history includes type 2 diabetes mellitus and hypertension for the past ten years. He was started on aspirin and clopidogrel on admission.

An electrocardiogram showed ST elevation in the anterior leads. Cardiac enzymes were elevated, confirming an acute myocardial infarction. The patient was taken for emergency coronary angiography.

Angiography revealed a ninety percent blockage in the left anterior descending artery. A stent was placed successfully and blood flow was restored. The patient recovered well after the procedure with no complications.

During the hospital stay, blood pressure was controlled with metoprolol and lisinopril. The patient medical history of diabetes required close monitoring of glucose levels.

At discharge, the patient was advised to follow a low salt and low fat diet. He was asked to quit smoking and to walk for thirty minutes every day. Follow up with the cardiology clinic is scheduled in two weeks.`;

const state = { tab: "file", length: "medium", file: null };

/* ---------- Tabs ---------- */
document.querySelectorAll(".tab").forEach((btn) => {
  btn.addEventListener("click", () => {
    state.tab = btn.dataset.tab;
    document.querySelectorAll(".tab").forEach((b) => b.classList.toggle("active", b === btn));
    $("pane-file").classList.toggle("hidden", state.tab !== "file");
    $("pane-text").classList.toggle("hidden", state.tab !== "text");
    showError("");
  });
});

/* ---------- Summary length ---------- */
document.querySelectorAll("#length-seg button").forEach((btn) => {
  btn.addEventListener("click", () => {
    state.length = btn.dataset.v;
    document.querySelectorAll("#length-seg button").forEach((b) => b.classList.toggle("active", b === btn));
  });
});

/* ---------- File select + drag & drop ---------- */
function setFile(f) {
  state.file = f;
  $("drop").classList.toggle("has-file", !!f);
  $("drop-title").textContent = f ? f.name : "File yahan drag & drop karo";
  $("drop-sub").textContent = f
    ? (f.size / 1024).toFixed(1) + " KB. Dusri file ke liye dobara click karo"
    : "ya click karke chuno";
}
$("file").addEventListener("change", (e) => setFile(e.target.files[0] || null));
["dragenter", "dragover"].forEach((ev) =>
  $("drop").addEventListener(ev, (e) => { e.preventDefault(); $("drop").classList.add("over"); }));
["dragleave", "drop"].forEach((ev) =>
  $("drop").addEventListener(ev, (e) => { e.preventDefault(); $("drop").classList.remove("over"); }));
$("drop").addEventListener("drop", (e) => {
  if (e.dataTransfer.files[0]) setFile(e.dataTransfer.files[0]);
});

$("sample-btn").addEventListener("click", () => { $("text").value = SAMPLE; });

/* ---------- Helpers ---------- */
function showError(msg) {
  $("error").textContent = msg;
  $("error").classList.toggle("hidden", !msg);
}
function setLoading(on) {
  $("go").disabled = on;
  $("spin").classList.toggle("hidden", !on);
  $("go-text").textContent = on ? "Process ho raha hai..." : "Summarize karo";
}

/* ---------- Render result ---------- */
function render(r) {
  $("summary").textContent = r.summary;
  $("method").textContent = r.method;

  $("stats").replaceChildren(
    ...r.stats.map((s) => {
      const d = el("div", "stat");
      d.append(el("b", "", String(s.value)), el("span", "", s.label));
      return d;
    })
  );

  // Naya analyzer backend me add hua to yahan apne aap card ban jaayega
  $("analyses").replaceChildren(...r.analyses.map(renderAnalysis));

  $("key-sentences").replaceChildren(...r.key_sentences.map((t) => el("li", "", t)));

  $("results").classList.remove("hidden");
  $("results").scrollIntoView({ behavior: "smooth", block: "start" });
}

/* ---------- Submit ---------- */
$("go").addEventListener("click", async () => {
  showError("");
  const fd = new FormData();

  if (state.tab === "file") {
    if (!state.file) return showError("Pehle ek file chuno.");
    fd.append("file", state.file);
  } else {
    const t = $("text").value.trim();
    if (!t) return showError("Pehle text paste karo.");
    fd.append("text", t);
  }
  fd.append("use_llm", $("use-llm").checked ? "true" : "false");
  fd.append("length", state.length);

  setLoading(true);
  try {
    const res = await fetch("/api/summarize", { method: "POST", body: fd });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "Kuch galat ho gaya.");
    render(data);
  } catch (err) {
    showError(err.message || "Server se connect nahi ho pa raha.");
  } finally {
    setLoading(false);
  }
});

/* ---------- Copy summary ---------- */
$("copy").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText($("summary").textContent);
    $("copy").textContent = "Copied!";
  } catch {
    $("copy").textContent = "Copy nahi hua";
  }
  setTimeout(() => ($("copy").textContent = "Copy"), 1500);
});