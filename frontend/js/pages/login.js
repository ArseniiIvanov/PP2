function signIn(register) {
  document.body.classList.add("auth");
  $("heading").textContent = register ? "Создать аккаунт" : "Вход в аккаунт";
  $("controls").innerHTML = "";
  $("status").textContent = "";
  $("content").innerHTML =
    '<form class="panel" id="authform">' +
    (register
      ? "<label>Имя" +
        '<input name="name" maxlength="100" required autocomplete="name">' +
        "</label>"
      : "") +
    ("<label>Логин" +
      '<input name="login" required minlength="3" maxlength="100" pattern="[a-zA-Z0-9._@+\\-]{3,100}" autocomplete="username">' +
      "</label><label>Пароль" +
      '<input name="password" type="password" minlength="8" maxlength="128" required autocomplete="') +
    (register ? "new-password" : "current-password") +
    '"></label><button class="primary">' +
    (register ? "Зарегистрироваться" : "Войти") +
    '</button><button type="button" id="mode">' +
    (register ? "Уже есть аккаунт" : "Создать аккаунт") +
    "</button></form>";
  $("mode").onclick = () => signIn(!register);
  $("authform").onsubmit = async (e) => {
    e.preventDefault();
    await request(
      register ? "register" : "login",
      Object.fromEntries(new FormData(e.target)),
    );
    page = "Главная";
    await load();
    document.body.classList.remove("auth");
  };
}
