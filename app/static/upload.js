"use strict";

document.querySelector("form").addEventListener("submit", () => {
  document.getElementById("upload-status").textContent =
    "Analyzing your dashboard. This can take up to a minute.";
  document.querySelector('button[type="submit"]').disabled = true;
});
