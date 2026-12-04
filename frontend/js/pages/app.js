async function load() {
  state = await request("feed");
  render();
}
function render() {
  if (!state.editor && ["Редакция", "Аналитика"].includes(page)) page = "Личный кабинет";
  shell();
  $("heading").textContent = page;
  $("controls").innerHTML = "";
  $("status").textContent = "";
  if (page === "Главная" || page === "Личный кабинет") {
    dashboard();
    return;
  }
  if (page === "Подписки") {
    $("content").innerHTML =
      '<form class="panel" id="subs">' +
      Object.keys(names)
        .map((t) => checks(t, state.subs[t]))
        .join("") +
      '<button class="primary">Сохранить подписки</button></form>';
    $("subs").onsubmit = async (e) => {
      e.preventDefault();
      const f = new FormData(e.target);
      await request(
        "subscriptions",
        Object.fromEntries(Object.keys(names).map((t) => [t, f.getAll(t).map(Number)])),
      );
      await load();
      $("status").textContent = "Подписки сохранены";
    };
    return;
  }
  if (page === "Редакция") {
    editor();
    return;
  }
  if (page === "Аналитика") {
    analytics();
    return;
  }
  if (["Лента новостей", "Архив"].includes(page)) {
    $("controls").innerHTML =
      '<input id="q" type="search" aria-label="Поиск" placeholder="Поиск по новостям">' +
      '<select id="cat" aria-label="Категория">' +
      '<option value="">Все категории</option>' +
      options("category") +
      "</select>" +
      (page === "Архив"
        ? '<input type="date" id="date" aria-label="Дата публикации">' +
          '<select id="tag" aria-label="Тег"><option value="">Все теги' +
          "</option>" +
          options("tag") +
          "</select>"
        : '<label class="row"><input id="personal" type="checkbox" ' +
          (personal ? "checked" : "") +
          ">Мои подписки</label>");
    $("controls").oninput = () => {
      if ($("personal")) personal = $("personal").checked;
      cards();
    };
  }
  cards();
}
load().catch((e) => {
  if (!document.body.classList.contains("auth")) $("status").textContent = e.message;
});
