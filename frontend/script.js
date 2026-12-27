const form = document.getElementById("form");
const result = document.getElementById("result");
const button = form.querySelector("button");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  button.disabled = true;
  result.textContent = "Calculating…";

  try {
    const response = await fetch("http://127.0.0.1:5000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(Object.fromEntries(new FormData(form))),
    });
    const data = await response.json();
    result.textContent = response.ok
      ? data.charges.toLocaleString("en-US", { style: "currency", currency: "USD" })
      : data.error;
  } catch {
    result.textContent = "Can’t reach the server. Check that app.py is running.";
  } finally {
    button.disabled = false;
  }
});
