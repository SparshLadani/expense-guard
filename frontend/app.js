const API_BASE = window.location.origin.replace(":8080", ":5000") + "/api";

function getToken() {
  return localStorage.getItem("token");
}

async function login() {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  const resp = await fetch(`${API_BASE}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });

  if (!resp.ok) {
    alert("Login failed");
    return;
  }

  const data = await resp.json();
  localStorage.setItem("token", data.token);
  document.getElementById("login").style.display = "none";
  document.getElementById("app").style.display = "block";
  loadExpenses();
}

async function submitExpense() {
  const form = new FormData();
  form.append("amount_cents", document.getElementById("amount").value);
  form.append("category", document.getElementById("category").value);
  form.append("description", document.getElementById("description").value);
  const receiptFile = document.getElementById("receipt").files[0];
  if (receiptFile) form.append("receipt", receiptFile);

  const resp = await fetch(`${API_BASE}/expenses`, {
    method: "POST",
    headers: { Authorization: `Bearer ${getToken()}` },
    body: form,
  });

  if (!resp.ok) {
    alert("Submission failed");
    return;
  }

  loadExpenses();
}

async function loadExpenses() {
  const resp = await fetch(`${API_BASE}/expenses`, {
    headers: { Authorization: `Bearer ${getToken()}` },
  });
  const expenses = await resp.json();
  const container = document.getElementById("expenses");
  container.innerHTML = expenses.map(e => `
    <div class="card">
      <div><strong>${e.category}</strong> — $${(e.amount_cents / 100).toFixed(2)} ${e.currency}</div>
      <div class="status-${e.status}">${e.status}</div>
      <div>${e.description || ""}</div>
    </div>
  `).join("");
}
