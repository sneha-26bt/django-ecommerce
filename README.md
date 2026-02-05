# Django E-commerce Demo (with Recommendations)

## What's included
- Django project with `store` and `accounts` apps
- Product listing, product detail
- Cart (session-based)
- Checkout -> orders
- Simple user-based recommendation (Jaccard similarity)
- SQLite DB (no external DB required)

## Quick setup (Windows, VS Code)
1. Install Python 3.8+ and open the project in VS Code.
2. Create and activate virtual env:
   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1   # or venv\Scripts\activate
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Apply migrations & create superuser:
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. Seed sample data (optional):
   ```powershell
   python store/seed_data.py
   ```
6. Run server:
   ```powershell
   python manage.py runserver
   ```
7. Open http://127.0.0.1:8000/products/ and login using `alice`/`pass1234` or your superuser.

## Notes
- To extend recommendations, you can add ratings and switch to item-based cosine similarity or matrix factorization.
- This demo is intended for learning and college projects.
