# 🍋 Little Lemon Restaurant API

A RESTful API backend for the **Little Lemon Restaurant** built using **Django REST Framework** as part of the **Meta Full Stack Developer Certificate** on Coursera.

---

## 🚀 Features

- 🍽️ **Menu Management** — List, create, update menu items with category support
- 🛒 **Cart System** — Add, view and delete cart items per user
- 📦 **Order Management** — Place and track orders
- 👥 **Role-Based Access Control** — Manager and Delivery Crew group management
- 🔍 **Search, Filter & Sort** — Search menu items by title, filter by category, sort by price
- 📄 **Pagination** — Page-based pagination on menu item listings
- 🔐 **Authentication** — Token-based authentication using Django REST Framework

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python |
| Framework | Django, Django REST Framework |
| Database | SQLite |
| Auth | DRF Token Authentication |
| Tools | Git, GitHub, VS Code, Pipenv |

---

## 📁 Project Structure

```
LittleLemon/
├── LittleLemon/          # Main Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── LittleLemonAPI/       # Main API app
│   ├── models.py         # Category, MenuItem, Cart, Order, OrderItem
│   ├── views.py          # API views
│   ├── serializers.py    # DRF serializers
│   ├── urls.py           # API routes
│   └── migrations/       # Database migrations
├── manage.py
└── Pipfile
```

---

## 📌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET, POST | `/api/categories` | List and create categories |
| GET, POST | `/api/menu-items` | List and create menu items |
| GET, PATCH | `/api/menu-items/<id>` | Get or update single menu item |
| GET, POST | `/api/cart/menu-items` | View and add to cart |
| DELETE | `/api/cart/menu-items/<id>` | Remove item from cart |
| GET, POST | `/api/orders` | View and place orders |
| GET, POST | `/api/groups/manager/users` | Manage manager group |
| GET, POST | `/api/groups/delivery-crew/users` | Manage delivery crew group |

---

## ⚙️ How to Run Locally

**1. Clone the repository**
```bash
git clone https://github.com/chandanab-09/little-lemon-api.git
cd little-lemon-api
```

**2. Install dependencies**
```bash
pip install pipenv
pipenv install
pipenv shell
```

**3. Run migrations**
```bash
python manage.py migrate
```

**4. Start the server**
```bash
python manage.py runserver
```

**5. Open in browser**
```
http://127.0.0.1:8000/api/menu-items
```

---

## 👩‍💻 Author

**Chandana B**
- GitHub: [github.com/chandanab-09](https://github.com/chandanab-09)
- LinkedIn: [linkedin.com/in/chandanab-09](https://linkedin.com/in/chandanab-09)

---

## 📜 Certificate

This project was built as part of the **Meta Full Stack Developer Professional Certificate** on Coursera.
