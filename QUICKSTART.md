# QUICK START - Blood Bank Django System

## One-Click Setup (Windows)

1. **Double-click `setup.bat`** to automatically:
   - Create virtual environment
   - Install all dependencies
   - Run database migrations
   - Load sample data

2. **Create admin account:**
   ```
   python manage.py createsuperuser
   ```
   
   Enter:
   - Username: `admin`
   - Email: `admin@bloodbank.com`
   - Password: (your choice)
   - Confirm password

3. **Start the server by double-clicking `run.bat`**

4. **Open in browser:**
   - Website: http://localhost:8000
   - Admin: http://localhost:8000/admin

---

## Manual Setup (If setup.bat doesn't work)

### Step 1: Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Migrations
```bash
python manage.py migrate
```

### Step 4: Load Sample Data
```bash
python manage.py shell < setup_data.py
```

### Step 5: Create Admin Account
```bash
python manage.py createsuperuser
```

### Step 6: Run Server
```bash
python manage.py runserver
```

---

## Quick Test

After starting the server, test these features:

### 1. **Home Page**
- Visit: http://localhost:8000
- See blood availability stats
- See upcoming campaigns

### 2. **Blood Availability**
- Click "Availability" in navbar
- Filter by city and blood group
- See live stock levels

### 3. **Campaigns**
- Click "Campaigns" in navbar
- View all donation drives
- Join campaigns (requires login)

### 4. **User Registration**
- Click "Register" button
- Create test account
- Full name, email, password

### 5. **Request Blood**
- Login to your account
- Click "Request Blood"
- Submit blood request form
- Track request status in profile

### 6. **Become Donor**
- Click "Become Donor"
- Register blood group
- Add contact info

### 7. **Admin Panel**
- Visit: http://localhost:8000/admin
- Login with admin credentials
- Manage blood, campaigns, requests, donors
- View analytics

---

## Project Files

```
bloodbank_django/
├── setup.bat          👈 Run this first
├── run.bat            👈 Run server with this
├── setup_data.py      👈 Sample data loader
├── requirements.txt   👈 Dependencies
├── manage.py          👈 Django management
├── README.md          👈 Full documentation
├── bloodbank/         👈 Project config
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── app/               👈 Main app
    ├── models.py      👈 Database models
    ├── views.py       👈 View logic
    ├── urls.py        👈 Routes
    ├── forms.py       👈 Forms
    ├── admin.py       👈 Admin config
    ├── templates/     👈 HTML templates
    └── static/        👈 CSS & JS
```

---

## Troubleshooting

### "Python not found"
- Install Python from python.org
- Add Python to system PATH
- Restart terminal

### "Permission denied"
- Right-click setup.bat → Run as Administrator

### "Port 8000 already in use"
```bash
python manage.py runserver 8001
```
Then visit: http://localhost:8001

### "Database locked"
- Delete `db.sqlite3`
- Run migrations again: `python manage.py migrate`

---

## Features Ready to Use

✅ User Authentication (Register/Login/Logout)
✅ Blood Availability Tracking
✅ Blood Donations Campaigns
✅ Blood Request System
✅ Donor Registration
✅ Admin Dashboard
✅ Responsive Design
✅ Real-time Filtering

---

## Next Steps

1. ✓ Setup complete
2. ✓ Database ready
3. ✓ Sample data loaded
4. Run the application
5. Create test accounts
6. Explore all features
7. Customize for your needs

---

**Questions?** Check README.md for detailed documentation

**Made with Django • Save Lives** ❤️
