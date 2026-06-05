# ☕ CoffeeShop API

A simple Django REST API for managing coffee orders. Built with Django, Django REST Framework, and Swagger (drf-spectacular) for API documentation.

> Note: we are testing cloud mode

---

## 🚀 Features

- Create, read, update, delete coffee orders
- Assign orders to users
- Swagger UI for API documentation
- Admin panel for managing orders

---

## 🛠️ Tech Stack

- Python 3.x
- Django 
- Django REST Framework
- drf-spectacular (Swagger & Redoc)

---

## 📦 Installation

```bash
git clone https://github.com/saqiba123/coffeeshop-crud-api-django.git
cd coffeeshop
python -m venv venv
venv\Scripts\activate  # or source venv/bin/activate on mac/linux
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser  # optional
python manage.py runserver
