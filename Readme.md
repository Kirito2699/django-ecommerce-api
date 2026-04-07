# Django E-commerce API (Basic)

## 📌 Overview
This is a basic backend API for an e-commerce system built using Django.  
It supports CRUD operations for managing products.

---

## 🚀 Features
- Create product (POST)
- View all products (GET)
- View single product (GET)
- Update product (PUT)
- Delete product (DELETE)
- Admin panel for managing products

---

## 🛠 Tech Stack
- Python
- Django
- SQLite
- Postman (for API testing)

---

## 🔗 API Endpoints

| Method | Endpoint | Description |
|--------|--------|-------------|
| GET | /products/ | Get all products |
| GET | /products/<id>/ | Get single product |
| POST | /products/ | Create product |
| PUT | /products/<id>/ | Update product |
| DELETE | /products/<id>/ | Delete product |

---

## 🧠 Learnings
- Understanding Django MVT architecture
- Building APIs without Django REST Framework
- Handling HTTP methods (GET, POST, PUT, DELETE)
- Working with Django models and database
- Debugging real-world backend errors

---

## ⚠️ Notes
- CSRF protection is disabled for testing APIs using Postman
- SQLite is used for development purposes

---

## 📌 Future Improvements
- Use Django REST Framework (DRF)
- Add authentication (JWT)
- Add validation and error handling
- Improve API structure

---

## 👨‍💻 Author
Siddharth