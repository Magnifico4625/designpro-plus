document.documentElement.classList.add("js");

const buttons = [...document.querySelectorAll("[data-viewport]")];
const setViewport = (viewport) => {
  document.body.dataset.viewport = viewport;
  buttons.forEach((button) => {
    button.setAttribute("aria-pressed", String(button.dataset.viewport === viewport));
  });
};

buttons.forEach((button) => {
  button.addEventListener("click", () => setViewport(button.dataset.viewport));
});

setViewport("desktop");
