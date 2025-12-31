const API_BASE = "http://localhost:8000";

function getToken() {
  return localStorage.getItem("token");
}

/* ---------------- RESTAURANTS ---------------- */
function loadRestaurants() {
  fetch(`${API_BASE}/restaurants`, {
    headers: {
      "Authorization": "Bearer " + getToken()
    }
  })
    .then(res => res.json())
    .then(data => {
      const container = document.getElementById("restaurants");
      if (!container) return;

      container.innerHTML = "";

      data.forEach(r => {
        const div = document.createElement("div");
        div.className = "restaurant";
        div.innerHTML = `<h3>${r.name}</h3>`;
        div.onclick = () => {
          localStorage.setItem("restaurant_id", r.id);
          window.location.href = "menu.html";
        };
        container.appendChild(div);
      });
    });
}

/* ---------------- MENU ---------------- */
function loadMenu() {
  const restaurantId = localStorage.getItem("restaurant_id");
  if (!restaurantId) return;

  fetch(`${API_BASE}/menu/${restaurantId}`, {
    headers: {
      "Authorization": "Bearer " + getToken()
    }
  })
    .then(res => res.json())
    .then(data => {
      const container = document.getElementById("menu");
      if (!container) return;

      container.innerHTML = "";

      data.forEach(item => {
        const div = document.createElement("div");
        div.className = "menu-item";
        div.innerHTML = `
          <h4>${item.name}</h4>
          <p>₹${item.price}</p>
          <button onclick="addToCart(${item.id})">Add to Cart</button>
        `;
        container.appendChild(div);
      });
    });
}

/* ---------------- CART ---------------- */
function addToCart(menuId) {
  fetch(`${API_BASE}/cart/add?menu_id=${menuId}`, {
    method: "POST",
    headers: {
      "Authorization": "Bearer " + getToken()
    }
  })
    .then(res => res.json())
    .then(() => {
      alert("Added to cart ✅");
      window.location.href = "cart.html";
    });
}

function loadCart() {
  fetch(`${API_BASE}/cart`, {
    headers: {
      "Authorization": "Bearer " + getToken()
    }
  })
    .then(res => res.json())
    .then(data => {
      const container = document.getElementById("cart");
      if (!container) return;

      container.innerHTML = "";

      data.forEach(item => {
        const div = document.createElement("div");
        div.className = "item";
        div.innerHTML = `
          <p>Menu ID: ${item.menu_id}</p>
          <p>Quantity: ${item.quantity}</p>
        `;
        container.appendChild(div);
      });
    });
}
