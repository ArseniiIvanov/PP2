function cards() {
  const rows = state.news.filter((n) => {
    if (page === "Сохранённое") return n.saved;
    if (page === "История") return n.confirmed !== null;
    if (page === "Уведомления") return n.priority !== "Обычный" && !n.confirmed;
    const q = $("q")?.value.toLocaleLowerCase() || "";
    return (
      (n.title + " " + n.body).toLocaleLowerCase().includes(q) &&
      (!$("cat")?.value || n.category === $("cat").value * 1) &&
      (!$("date")?.value || n.date === $("date").value) &&
      (!$("tag")?.value || n.tags.includes(+$("tag").value)) &&
      (page !== "Лента новостей" ||
        !personal ||
        state.subs.category.includes(n.category) ||
        state.subs.faculty.includes(n.faculty) ||
        n.tags.some((t) => state.subs.tag.includes(t)))
    );
  });
  $("content").innerHTML =
    rows
      .map(
        (n) =>
          '<article class="card"><div class="meta">' +
          esc(name("category", n.category)) +
          (n.priority !== "Обычный"
            ? '<span class="pill">' + esc(n.priority) + "</span>"
            : "") +
          '</div><h2><button class="title" data-open="' +
          n.id +
          '">' +
          esc(n.title) +
          "</button></h2><p>" +
          esc(n.body) +
          "</p><small>" +
          esc(n.date) +
          " · " +
          esc(name("faculty", n.faculty)) +
          "</small></article>",
      )
      .join("") || '<div class="panel">Пока нет новостей по выбранным условиям.</div>';
}
$("content").addEventListener("click", (e) => {
  const b = e.target.closest("[data-open]");
  if (b) openNews(+b.dataset.open);
});
async function openNews(id) {
  await request("read", { id });
  state = await request("feed");
  shell();
  if (page === "Главная") dashboard();
  else cards();
  const n = state.news.find((x) => x.id === id);
  $("article").innerHTML =
    '<p class="meta">' +
    esc(name("category", n.category)) +
    " · " +
    esc(n.date) +
    "</p><h2>" +
    esc(n.title) +
    "</h2><p>" +
    esc(n.body) +
    '</p><p class="meta">' +
    n.tags.map((t) => "#" + esc(name("tag", t))).join(" ") +
    "</p><p>" +
    (n.confirmed
      ? "Ознакомление подтверждено"
      : n.priority === "Критический"
        ? "Требуется подтверждение ознакомления"
        : "Прочитано") +
    '</p><div class="row"><button id="save">' +
    (n.saved ? "Убрать из сохранённого" : "Сохранить") +
    "</button>" +
    (!n.confirmed && n.priority !== "Обычный"
      ? '<button id="confirm" class="primary">Подтвердить прочтение</button>'
      : "") +
    "</div>";
  if (!$("detail").open) $("detail").showModal();
  $("save").onclick = async () => {
    await request("bookmark", { id, saved: !n.saved });
    await openNews(id);
  };
  if ($("confirm"))
    $("confirm").onclick = async () => {
      await request("read", { id, confirm: true });
      await openNews(id);
    };
}
$("close").onclick = () => $("detail").close();
$("role").onclick = () => {
  page = "Личный кабинет";
  render();
};
document.addEventListener("click", async (e) => {
  if (e.target.id === "logout") {
    await request("logout", {});
    location.reload();
  }
});
