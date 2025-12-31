\#  Food Delivery System – Application







A complete \*\*Food Delivery Web Application\*\* built using \*\*FastAPI, MySQL, Docker, HTML, CSS, JavaScript\*\*, with \*\*JWT Authentication\*\* and a \*\*Bar Graph Analytics Dashboard\*\*.



---



\##  Project Overview



This project is a real-world food delivery system where users can:



\- Register \& Login securely

\- View restaurants and menus

\- Add items to cart

\- Place orders

\- Auto-assign delivery partners

\- Rate restaurants

\- View analytics insights using bar graphs



The entire system is \*\*Dockerized\*\* for easy deployment.



---



\## Tech Stack



\### Backend

\- FastAPI

\- SQLAlchemy

\- MySQL

\- JWT Authentication

\- Python 3.11



\### Frontend

\- HTML

\- CSS

\- JavaScript

\- Chart.js (for analytics)



\### DevOps

\- Docker

\- Docker Compose



---



\## Project Structure

Food\_Delivery\_App/

│

├── backend/

│ ├── main.py

│ ├── auth.py

│ ├── database.py

│ ├── models.py

│ ├── schemas.py

│ ├── deps.py

│ ├── routers/

│ │ ├── auth\_router.py

│ │ ├── restaurants.py

│ │ ├── menu.py

│ │ ├── cart.py

│ │ ├── orders.py

│ │ ├── ratings.py

│ │ └── analytics.py

│ └── Dockerfile

│

├── frontend/

│ ├── index.html

│ ├── restaurants.html

│ ├── menu.html

│ ├── cart.html

│ ├── analytics.html

│ ├── style.css

│ ├── app.js

│ ├── login.js

│ └── analytics.js

│

├── docker-compose.yml

└── README.md



---



\##  Authentication



\- JWT based authentication

\- Passwords encrypted using bcrypt

\- Token stored in browser `localStorage`

\- Protected APIs using `Authorization: Bearer <token>`



---



\##  Features Implemented



\###  User Module

\- User registration

\- User login

\- JWT token generation



\###  Restaurant Module

\- Create restaurant

\- List restaurants

\- Search restaurants



\###  Menu Module

\- Add menu items

\- View menu by restaurant



\###  Cart Module

\- Add items to cart

\- View cart



\###  Order Module

\- Place order

\- Auto-assign delivery partner

\- Mark order as delivered





\###  Rating Module

\- Rate restaurants





---



\## Analytics Dashboard (Bar Graphs)



Implemented using \*\*Chart.js\*\*.



\### Analytics Provided:

1\. \*\*Average Delivery Time\*\*

2\. \*\*Peak Orders (Hour-wise)\*\*

3\. \*\*Top Restaurants (Based on Ratings)\*\*



All analytics are displayed using \*\*bar graphs\*\*.



---



\## Docker Setup



\### Docker Services

\- `backend` → FastAPI application

\- `food\_mysql` → MySQL database

\- `frontend` → Static UI server





---



\## ▶ Run Backend (Without Docker)



```bash

cd backend

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

uvicorn main:app --reload





\### Run Application



```bash

docker compose up --build



🌐 Application URLs



Backend API: http://localhost:8000



Swagger Docs: http://localhost:8000/docs



Frontend: http://localhost:8080



Analytics Dashboard: http://localhost:8080/analytics.html



Completed Modules



Authentication \& JWT



Restaurant \& Menu CRUD



Cart \& Orders



Delivery Partner Assignment



Ratings 



Analytics Dashboard



Docker Deployment



Expected Output



Fully working food delivery system



Secure authentication

Real-time analytics visualization



Dockerized deployment



Clean and modular codebase



Project Summary



This project demonstrates a full-stack food delivery system with secure authentication, order processing, delivery analytics, and Docker-based deployment.



🚀 Future Enhancements



Payment gateway integration



Admin dashboard





