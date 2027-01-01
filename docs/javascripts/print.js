// Add a Print button to interview pages (those with the summary strip).
document.addEventListener("DOMContentLoaded", () => {
  const strip = document.querySelector(".iv-meta");
  if (!strip || document.querySelector(".print-button")) return;
  const button = document.createElement("button");
  button.className = "print-button md-button";
  button.type = "button";
  button.textContent = "Print / save as PDF";
  button.addEventListener("click", () => window.print());
  strip.after(button);
});
