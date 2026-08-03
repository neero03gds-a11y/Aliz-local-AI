document.querySelectorAll(".filters button").forEach((button) => button.addEventListener("click", () => {
  document.querySelectorAll(".filters button").forEach((item) => item.classList.toggle("active", item === button));
}));

document.querySelectorAll(".formation").forEach((formation) => formation.addEventListener("click", () => {
  document.querySelectorAll(".formation").forEach((item) => item.classList.remove("selected"));
  formation.classList.add("selected");
  const title = formation.querySelector("b")?.textContent;
  if (title) document.querySelector(".inspector h2").textContent = title;
}));
