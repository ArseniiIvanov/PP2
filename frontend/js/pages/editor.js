function editor() {
  $("content").innerHTML =
    '<form class="panel" id="publish"><h2>Новая публикация</h2>' +
    '<label>Заголовок<input required name="title"></label>' +
    '<label>Текст новости<textarea required name="body"></textarea>' +
    '</label><label>Категория<select name="category">' +
    options("category") +
    '</select></label><label>Факультет<select name="faculty">' +
    options("faculty") +
    ('</select></label><label>Приоритет<select name="priority">' +
      "<option>Обычный</option><option>Важный</option>" +
      "<option>Критический</option></select></label>") +
    checks("tag", []) +
    ('<button class="primary">Опубликовать</button></form>' +
      '<form class="panel" id="newcat"><label>Новая категория' +
      '<input required name="name"></label><button>Добавить категорию' +
      "</button></form>");
  $("publish").onsubmit = async (e) => {
    e.preventDefault();
    const f = new FormData(e.target);
    await request("news", { ...Object.fromEntries(f), tags: f.getAll("tag").map(Number) });
    page = "Лента новостей";
    personal = false;
    await load();
    $("status").textContent = "Новость опубликована";
  };
  $("newcat").onsubmit = async (e) => {
    e.preventDefault();
    await request("category", { name: new FormData(e.target).get("name") });
    await load();
    $("status").textContent = "Категория добавлена";
  };
}
async function analytics() {
  const rows = await request("analytics");
  if (page !== "Аналитика") return;
  $("content").innerHTML = rows
    .map(
      (r) =>
        '<section class="panel"><h2>' +
        esc(r.title) +
        "</h2>Уникальные читатели: <b>" +
        r.reads +
        "</b> · Подтверждения: <b>" +
        r.confirmations +
        "</b></section>",
    )
    .join("");
}
