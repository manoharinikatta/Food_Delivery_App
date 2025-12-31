const API_BASE = "http://localhost:8000";

// JWT token
const token = localStorage.getItem("token");

const headers = {
  "Authorization": "Bearer " + token
};

/* ===============================
   1️⃣ Average Delivery Time
================================ */
fetch(`${API_BASE}/analytics/avg-delivery-time`, { headers })
  .then(res => res.json())
  .then(data => {
    new Chart(document.getElementById("avgDeliveryChart"), {
      type: "bar",
      data: {
        labels: data.labels,
        datasets: [{
          label: "Average Delivery Time (minutes)",
          data: data.values,
          backgroundColor: "#ff8c1a"
        }]
      }
    });
  });

/* ===============================
   2️⃣ Peak Orders (Hour-wise)
================================ */
fetch(`${API_BASE}/analytics/peak-orders`, { headers })
  .then(res => res.json())
  .then(data => {
    new Chart(document.getElementById("peakOrdersChart"), {
      type: "bar",
      data: {
        labels: data.labels,
        datasets: [{
          label: "Number of Orders",
          data: data.values,
          backgroundColor: "#3498db"
        }]
      }
    });
  });

/* ===============================
   3️⃣ Top Restaurants (Ratings)
================================ */
fetch(`${API_BASE}/analytics/top-restaurants`, { headers })
  .then(res => res.json())
  .then(data => {
    new Chart(document.getElementById("topRestaurantsChart"), {
      type: "bar",
      data: {
        labels: data.labels,
        datasets: [{
          label: "Average Rating",
          data: data.values,
          backgroundColor: "#2ecc71"
        }]
      }
    });
  });
