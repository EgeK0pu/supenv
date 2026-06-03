# Supenv - Supermarket Inventory Management System

## 📌 Project Description
Supenv is a comprehensive, web-based inventory management system designed for supermarkets. Built with the Django framework, it provides a robust solution for tracking products, managing stock levels, categorizing items, and monitoring supplier details. The system includes an automated stock calculation feature and a fully functional management dashboard.

## ✨ Key Features
- **CRUD Operations:** Full Create, Read, Update, and Delete capabilities for products.
- **Advanced Search & Filtering:** Users can filter products by category or search by product name and SKU.
- **Automated Stock Movements:** A dynamic ledger system that automatically updates product quantities.
- **Authentication & Security:** Secure login/logout system to restrict access to authorized personnel only.
- **UI/UX:** Responsive frontend built with Bootstrap 5 and utilizing Django's powerful default admin interface.
- **Low Stock Alerts:** Visual warnings in the UI when a product's stock falls below its defined critical level.

---

## ⚙️ Technical Documentation & Architecture

### System Architecture
The project strictly follows Django's **MVT (Model-View-Template)** architecture.

### Database Design & Models
1. **Category:** Groups products.
2. **Supplier:** Holds contact information for vendors.
3. **Product:** The core model. It uses a `ForeignKey` to link to a Category and a `ManyToManyField` to link to Suppliers.
4. **StockMovement:** Acts as a ledger.
5. **AuditLog:** Tracks critical system events.

### Design Choices & Innovations
- **Django Signals:** A `@receiver(post_save)` signal is implemented on the `StockMovement` model. Any new stock movement automatically calculates and updates the main `Product` stock.
- **Fixture Seeding:** A `supermarket_data.json` fixture is provided to instantly populate the system.

---

## 🚀 Setup & Installation Instructions

**1. Clone the repository & navigate into it:**
```bash
git clone [https://github.com/EgeK0pu/supenv_projesi.git](https://github.com/EgeK0pu/supenv_projesi.git)
cd supenv_projesi
```

**2. Create a virtual environment and install dependencies:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**3. Apply migrations and load data:**
```bash
python3 manage.py migrate
python3 manage.py loaddata supermarket_data.json
```

**4. Create a superuser and run the server:**
```bash
python3 manage.py createsuperuser
python3 manage.py runserver
```
