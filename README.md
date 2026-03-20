# PharmacyPro - Management System

## Production-Ready Pharmacy Database Management System

### Features
- ✅ User accounts with role-based access (Mega Admin, Pharmacists, Staff)
- ✅ Drug inventory management (CRUD, expiry/stock alerts)
- ✅ Drug dispensing with auto stock updates
- ✅ Customer receipt generation
- ✅ Sales tracking (daily/weekly/monthly)
- ✅ Monetization: 5% transaction fees + Premium subscriptions ($29.99/mo)
- ✅ Mega Admin dashboard with financial analytics, user management

## Quick Start

1. **Setup Environment**
```bash
cd pharmacy_system
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

2. **Seed Database** (creates mega_admin/admin123, pharm1/pharm123)
```bash
python seed.py
```

3. **Run Server**
```bash
python run.py
```
Open http://127.0.0.1:5000

## Usage
- Login as **mega_admin/admin123** for full admin access
- Register pharmacists or use **pharm1/pharm123**
- Add drugs → Dispense → Auto receipt + stock update
- View sales, manage subscriptions, pharmacy settings

## Key URLs
| Feature | URL |
|---------|-----|
| Dashboard | /dashboard |
| Inventory | /inventory/list |
| Dispense | /dispense |
| Sales | /sales/daily |
| Admin | /admin/dashboard |

## Deployment (Render)

1. Push to GitHub
2. New Web Service → Build: `pip install -r requirements.txt`
3. Start: `gunicorn run:app`
4. Env: `SECRET_KEY=your-secret`, `DATABASE_URL=postgresql://...`

## Architecture
```
Flask + SQLAlchemy (SQLite/Postgres)
Flask-Login (auth) + Flask-WTF (forms)
Bootstrap 5 frontend
Role-based: mega_admin (full), pharmacist (ops), staff (view)
Monetization: transaction fees + subscriptions
```

**Live Demo Ready! 🚀**

