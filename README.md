# TechNest Django eCommerce Store

A modern, responsive eCommerce demo for mobile, laptop, and electronic accessories built with Django, SQLite, Tailwind CSS, and vanilla JavaScript.

Use high-quality real product images from online sources (like Unsplash, Pexels, or similar) for demo products.

## Features

- Responsive homepage with hero banner, featured products, and category showcase
- Category and subcategory filtering
- Product gallery with multiple images
- Basic cart with add, update, and remove actions
- Django admin support for managing categories, products, and uploaded product images
- Media file configuration for real image uploads
- Demo seed command with sample accessories and online image links

## Run locally

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_store
python manage.py createsuperuser
python manage.py runserver
```

Open:

- Storefront: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`

## Notes

- Product images support both uploaded files and demo image URLs.
- Cart data is stored in the database and linked to the visitor session.
