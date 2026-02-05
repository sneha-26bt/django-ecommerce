#  Django E-Commerce Website (with Recommendations)

A full-stack Django-based e-commerce web application with user authentication, cart, checkout, and a simple recommendation system.

## Features

- User Authentication (Login / Register)
- Product Listing & Product Details
- Session-Based Shopping Cart
- Checkout & Order Management
- User-Based Recommendation System (Jaccard Similarity)
- Admin Panel for Product Management
- SQLite Database (No External DB Required)

## Tech Stack

- Backend: Django (Python)
- Frontend: HTML, CSS, Bootstrap
- Database: SQLite
- Version Control: Git & GitHub

## Project Structure

- `accounts` → User authentication
- `store` → Products, cart, orders, recommendations
- `templates` → HTML templates
- `static` → Static assets
- `media` → Product images

## ⚙️ Setup Instructions (Windows / VS Code)

### 1️⃣ Install Requirements

Make sure Python 3.8+ is installed.

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

### 2️⃣ Apply Migrations & Create Admin
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser

### 3️⃣ (Optional) Add Sample Data
python store/seed_data.py

### 4️⃣ Run the Server
python manage.py runserver
Open in browser:
http://127.0.0.1:8000/products/

 Demo Login
Username: alice
Password: pass1234 Or use your superuser account.

-> Future Improvements

1.Add product ratings & reviews
2.Implement cosine similarity recommendations
3.Use PostgreSQL / MySQL for production
4.Payment gateway integration
5.REST API (Django REST Framework)

### Notes
-This project is intended for learning, college projects, and portfolio development.




