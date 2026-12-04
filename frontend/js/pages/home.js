function dashboard() {
  const links =
    page === "Главная"
      ? [
          ["Лента новостей", "feed"],
          ["Уведомления", "bell"],
          ["Сохранённое", "bookmark"],
          ["Архив", "archive"],
        ]
      : [
          ["Сохранённое", "bookmark"],
          ["История", "clock"],
          ["Подписки", "sliders"],
          ["Уведомления", "bell"],
          ...(state.editor
            ? [
                ["Редакция", "edit"],
                ["Аналитика", "chart"],
              ]
            : []),
        ];
  $("content").innerHTML =
    '<div class="tiles">' +
    links.map(([p, k]) => tile(p, k)).join("") +
    "</div>" +
    (page === "Главная"
      ? '<div class="sectionhead"><h2>Новости</h2>' +
        '<button data-page="Лента новостей" aria-label="Все новости">' +
        icon("arrow") +
        '</button></div><div class="rail">' +
        state.news
          .slice(0, 8)
          .map(
            (n) =>
              '<button class="story" data-open="' +
              n.id +
              ('">' +
                '<div class="cover" style="background-image:url(https://images.unsplash.com/') +
              photos[(n.category - 1) % photos.length] +
              '?auto=format&fit=crop&w=560&q=80)"></div><div class="caption"><small>' +
              esc(n.date.split("-").reverse().join(".")) +
              "</small><strong>" +
              esc(n.title) +
              "</strong></div></button>",
          )
          .join("") +
        "</div>"
      : '<p><a href="/docs">Swagger API</a></p>' +
        '<button id="logout">Выйти из аккаунта</button>');
}
