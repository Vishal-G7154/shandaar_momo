# Shandaar MoMo

A Django web application for **Shandaar MoMo** (Whitefield, Bengaluru), featuring a dark-and-gold restaurant website, dynamic menu management, bestseller highlights, value combos, and interactive veg/non-veg filtering.

## Features

- **Home Page (`/`)**: Hero section, kitchen highlights, customer bestsellers, value combos, and location/contact details.
- **Interactive Menu (`/menu/`)**: Categorized menu (`Momos`, `Snacks`, `Parathas & Roti`, `Beverages`, and `Combos`) with live search and **All / Veg Only / Non-Veg** filtering.
- **Django Admin (`/admin/`)**: Manage categories, menu items (pricing, descriptions, images, availability, bestsellers), and combos.
- **Menu Seeder**: Built-in `seed_menu` management command to populate realistic menu items and combos.

## Tech Stack

- **Backend**: Python, Django 6.1.4
- **Database**: SQLite (`db.sqlite3`)
- **Media & Config**: Pillow, `python-dotenv`
- **Frontend**: Django Templates, Vanilla CSS & JavaScript

## Getting Started

1. **Clone and enter the project directory**
   ```bash
   git clone <your-repo-url>
   cd shandaar_momo
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root with your Django secret key:
   ```env
   SECRET_KEY=your-secret-key-here
   ```

5. **Run migrations and seed the menu**
   ```bash
   python manage.py migrate
   python manage.py seed_menu
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```
   Visit `http://127.0.0.1:8000/` in your browser.

## Project Structure

```text
shandaar_momo/
├── config/          # Project settings and root URL routing
├── core/            # Home and menu views
├── menu/            # Category, Item, and Combo models + seed_menu command
├── templates/       # base.html, home.html, and menu.html
├── manage.py
└── requirements.txt
```
