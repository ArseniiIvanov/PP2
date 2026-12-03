async function request(path, data) {
  const r = await fetch(
    "/api/" + path,
    data === undefined
      ? {}
      : {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(data),
        },
  );
  if (!r.ok) {
    if (r.status === 401 && !["login", "register"].includes(path)) signIn(false);
    const issue = await r.json();
    throw Error(
      typeof issue.detail === "string"
        ? issue.detail
        : issue.error || "Проверьте введённые данные",
    );
  }
  return r.json();
}
