# ⚡ Quick Start - 5 Minutes to Launch

Get Clean Coin running in less than 5 minutes!

---

## 🚀 Quick Launch (TL;DR)

### Step 1: Install Requirements
```bash
pip install -r requirements.txt
```

### Step 2: Start MySQL
- **Windows:** `net start MySQL80`
- **Mac:** `brew services start mysql`
- **Linux:** `sudo service mysql start`

### Step 3: Create Database
Open MySQL and run:
```sql
CREATE DATABASE clean_coin;
```

### Step 4: Update Credentials (if needed)
Open `app.py`, line 33:
```python
app.config['MYSQL_PASSWORD'] = 'your_password'  # Add your MySQL password
```

### Step 5: Run App
```bash
python app.py
```

### Step 6: Open Browser
Go to: **http://localhost:5000** ✅

---

## 🧪 Test Immediately

### Create User
1. Click "Register here"
2. Enter any name, email, mobile (10 digits)
3. Click "Create Account"

### Login
1. Enter your email
2. Click "Generate OTP"
3. **Check terminal for OTP** (e.g., 123456)
4. Enter OTP
5. Click "Verify & Login"

### Earn Credits
1. Click "Dispose Waste"
2. Select E-Waste (best points!)
3. Enter weight: 5
4. Click "Submit"
5. **Earn 75 Credits!** 🎉

### Check Admin Panel
1. Go to: **http://localhost:5000/admin**
2. Password: `admin123`
3. View all stats and download CSV

---

## 📁 File Structure

```
clean coin/
├── app.py                 # Main application (all logic here)
├── requirements.txt       # Dependencies
├── README.md             # Full documentation
├── SETUP_VSCODE.md       # Detailed VS Code guide
├── templates/            # HTML pages
│   ├── login.html
│   ├── register.html
│   ├── dispose.html
│   ├── dashboard.html
│   ├── redeem.html
│   └── admin.html
└── static/               # CSS & JavaScript
    ├── css/style.css
    └── js/script.js
```

---

## ⚙️ Configuration (Optional)

Edit `app.py` to customize:

**Line 30-34: Database**
```python
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'your_password'
app.config['MYSQL_DB'] = 'clean_coin'
```

**Line 33: Admin Password**
```python
if password != 'admin123':  # Change this
```

**Line 18: Points System**
```python
WASTE_POINTS = {
    'wet_waste': 5,        # Change values here
    'dry_waste': 8,
    'glass_plastic': 10,
    'e_waste': 15
}
```

---

## 🔑 Default Credentials

| Area | Username/Email | Password |
|------|---|---|
| User Login | Any email | Generated OTP |
| Admin Panel | N/A | admin123 |
| MySQL | root | (your password) |

---

## 🎯 What You Can Do

✅ Register & Login
✅ Dispose Waste (4 types)
✅ Earn Credits
✅ View Dashboard
✅ Check Leaderboard
✅ Redeem Rewards (3 tiers)
✅ Download Admin Reports

---

## 🆘 Quick Fixes

**MySQL Error?**
```bash
# Make sure MySQL is running
net start MySQL80  # Windows

# Check password in app.py line 33
```

**Port 5000 in use?**
```bash
# Change port in app.py last line:
app.run(debug=True, host='0.0.0.0', port=5001)
```

**Flask Error?**
```bash
pip install flask flask-mysqldb flask-session
```

**OTP not showing?**
- Check terminal/console output
- OTP is printed for demo purposes

---

## 📱 Mobile Friendly

Website works on:
- ✅ Desktop
- ✅ Tablet
- ✅ Mobile

No extra configuration needed!

---

## 🚀 Next Steps

1. **Customize:** Edit colors, text, tiers in `app.py`
2. **Database:** Integrate real MySQL
3. **OTP:** Add SMS/Email service (Twilio, SendGrid)
4. **Deploy:** Push to Heroku, AWS, or DigitalOcean
5. **Scale:** Add more features and waste categories

---

## 📚 Full Documentation

For detailed setup, troubleshooting, and deployment:
- Read **README.md**
- Read **SETUP_VSCODE.md**

---

## 💡 Pro Tips

- OTP in demo: Check terminal/console
- Add users with your phone number
- E-Waste gives most points (15/kg)
- Download CSV from admin panel
- Use Ctrl+K to clear terminal

---

**All set! 🌱 Enjoy Clean Coin!**

Questions? Check README.md or run: `python app.py --help`
