# ShopSphere — Full-Stack Django E-Commerce Demo

ShopSphere is a responsive e-commerce web application built with Python, Django, SQLite, Bootstrap 5 and JavaScript. It demonstrates common full-stack workflows: product discovery, search and category filtering, customer registration and login, a session-based shopping cart, checkout, inventory updates and order history.

> **Portfolio honesty note:** This repository is a working demo project, not a live business. Checkout creates a demo order and does not process payments. Run it locally, test the features, and personalise the content before listing it as your own completed project.

## Features

- Responsive storefront and product detail pages
- Product catalogue with search and category filtering
- Customer registration, login and logout
- Session-based cart with quantity updates and removal
- Authenticated checkout with server-side validation
- Order history for signed-in customers
- Inventory decrement after successful demo order
- Django admin for product and order management
- Sample product seeder for quick setup

## Tech stack

- **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript
- **Backend:** Python, Django
- **Database:** SQLite (local development)
- **Tools:** Git, GitHub, Django Admin

## Run locally

Requirements: Python 3.10+ and pip.

```bash
# 1. Clone your repository
 git clone https://github.com/YOUR-USERNAME/shopsphere.git
 cd shopsphere

# 2. Create and activate a virtual environment
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create database tables
python manage.py makemigrations store
python manage.py migrate

# 5. Load demo products
python manage.py seed_products

# 6. Create an admin account (optional)
python manage.py createsuperuser

# 7. Start the development server
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the storefront and http://127.0.0.1:8000/admin/ for the admin panel.

## Suggested manual test plan

1. Browse the product catalogue and search for a product.
2. Open a product and add it to the cart.
3. Change a quantity and remove a cart item.
4. Register a customer account and log in.
5. Complete the demo checkout with test details.
6. Open My Orders and confirm the order appears.
7. Open Django Admin and update a product's stock or an order's status.

## Project structure

```text
shopsphere/
├── manage.py
├── requirements.txt
├── README.md
├── shopsphere/          # Django project configuration
└── store/
    ├── management/      # sample data command
    ├── migrations/
    ├── templates/store/ # Django templates
    ├── static/store/    # CSS and frontend assets
    ├── models.py        # Product, Order, OrderItem
    ├── views.py         # storefront and checkout workflows
    ├── forms.py
    ├── admin.py
    └── urls.py
```

## Next improvements

- Add automated tests for cart, authentication and checkout
- Add payment integration using a payment provider's test environment
- Add product image uploads and pagination
- Add wishlist, reviews and order tracking
- Deploy with PostgreSQL, environment-based secrets, HTTPS and production settings

## Resume description (use after you have run and tested it)

**ShopSphere | Full-Stack E-Commerce Web Application**  
Built a responsive e-commerce platform using Python, Django, Bootstrap and SQLite, implementing user authentication, product search and filtering, session-based cart management, checkout workflows, inventory updates and order history. Integrated Django Admin for product and order management.
