const paths = {
  home: "M3 11 12 3l9 8M5 10v11h5v-6h4v6h5V10",
  feed: "M4 4h16v17H4zM8 8h8M8 12h8M8 16h5",
  archive: "M3 4h18v5H3zM5 9v12h14V9M9 13h6",
  bookmark: "M6 3h12v18l-6-4-6 4z",
  profile:
    "M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M15 9a3 3 0 1 1-6 0 3 3 0 1 1 6 0M6 18q6-7 12 0",
  bell: "M4 17h16l-2-4V9a6 6 0 0 0-12 0v4zM10 20q2 3 4 0",
  sliders: "M3 6h8m4 0h6M3 12h2m4 0h12M3 18h12m4 0h2M11 3v6M6 9v6M16 15v6",
  clock: "M22 12A10 10 0 1 1 2 12a10 10 0 1 1 20 0M12 6v6l4 2",
  arrow: "M5 12h14m-6-6 6 6-6 6",
  edit: "M4 20l5-1L21 7l-4-4L5 15z",
  chart: "M4 3v18h17M9 17v-5m5 5V7m5 10v-8",
};
const icon = (k) =>
  '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linejoin="round" stroke-linecap="round">' +
  '<path d="' +
  paths[k] +
  '"/></svg>';
const photos = [
  "photo-1523050854058-8df90110c9f1",
  "photo-1532094349884-543bc11b234d",
  "photo-1546519638-68e109498ffc",
  "photo-1516280440614-37939bbacd81",
];
function tile(p, k) {
  return (
    '<button class="tile" data-page="' +
    p +
    '">' +
    icon(k) +
    "<span>" +
    p +
    "</span></button>"
  );
}
function shell() {
  const unread = state.news.filter((n) => n.priority !== "Обычный" && !n.confirmed).length;
  document.querySelector(".bell").innerHTML =
    icon("bell") + (unread ? "<b>" + unread + "</b>" : "");
  $("role").innerHTML =
    esc(state.name) + "<small>" + (state.editor ? "Редактор" : "Студент") + "</small>";
  const primary = [
    ["Главная", "home"],
    ["Лента новостей", "feed"],
    ["Личный кабинет", "profile"],
    ["Подписки", "sliders"],
  ];
  $("nav").innerHTML = primary
    .map(
      ([p, k]) =>
        '<button data-page="' +
        p +
        '" class="' +
        (p === page ? "active" : "") +
        '">' +
        icon(k) +
        "<span>" +
        p +
        "</span></button>",
    )
    .join("");
}
document.addEventListener("click", (e) => {
  const b = e.target.closest("[data-page]");
  if (b) {
    page = b.dataset.page;
    render();
    window.scrollTo(0, 0);
  }
});
