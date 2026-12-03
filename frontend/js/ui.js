const $ = (id) => document.getElementById(id);
const esc = (v) =>
  String(v ?? "").replace(
    /[&<>"']/g,
    (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c],
  );
let state,
  page = document.querySelector("main").dataset.start,
  personal = false;
window.addEventListener("unhandledrejection", (e) => {
  $("status").textContent = e.reason.message;
});
const names = { category: "Категории", faculty: "Факультеты", tag: "Теги" };
const name = (t, id) => state.catalog[t].find((x) => x.id === id)?.name || "";
const options = (t) =>
  state.catalog[t]
    .map((x) => '<option value="' + x.id + '">' + esc(x.name) + "</option>")
    .join("");
const checks = (t, selected) =>
  "<fieldset><legend>" +
  names[t] +
  "</legend>" +
  state.catalog[t]
    .map(
      (x) =>
        '<label><input type="checkbox" name="' +
        t +
        '" value="' +
        x.id +
        '" ' +
        (selected.includes(x.id) ? "checked" : "") +
        ">" +
        esc(x.name) +
        "</label>",
    )
    .join("") +
  "</fieldset>";
