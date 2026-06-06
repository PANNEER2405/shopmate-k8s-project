const API_URL = "http://localhost:5000";

async function saveCustomer() {
  const name = document.getElementById("name").value;

  if (!name) {
    alert("Enter customer name");
    return;
  }

  await fetch(`${API_URL}/customers`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({name})
  });

  document.getElementById("name").value = "";
  loadCustomers();
}

async function loadCustomers() {
  const response = await fetch(`${API_URL}/customers`);
  const customers = await response.json();

  document.getElementById("customerList").innerHTML =
    customers.map(c => `<li>${c.name}</li>`).join("");
}

loadCustomers();
