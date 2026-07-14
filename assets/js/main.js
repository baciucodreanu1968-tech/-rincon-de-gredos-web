const toggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".main-nav");

toggle.addEventListener("click", () => {
  nav.classList.toggle("open");
});

nav.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => nav.classList.remove("open"));
});

const form = document.querySelector("#contact-form");
form.addEventListener("submit", (e) => {
  e.preventDefault();
  const note = document.querySelector("#form-confirmation");
  note.hidden = false;
  form.reset();
});
