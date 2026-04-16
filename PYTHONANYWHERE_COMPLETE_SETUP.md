# 🚀 Clean Coin - Complete PythonAnywhere Deployment (For saisahasra)

## Your Deployment Summary
- **PythonAnywhere Username**: saisahasra
- **GitHub Repository**: https://github.com/siri085/clean-coin
- **Web App URL**: https://saisahasra.pythonanywhere.com
- **MySQL Database**: saisahasra$clean_coin

---

## ✅ PART 1: Setup MySQL Database (WEB INTERFACE)

### Step 1: Log into PythonAnywhere
- Go to https://www.pythonanywhere.com/
- Login with your credentials

### Step 2: Create MySQL Database
1. Click **"Databases"** tab
2. Click **"Create a database"**
3. Fill in:
   - **Database name**: `clean_coin`
   - **MySQL type**: Choose MySQL
   - **Password**: Create a strong password (save this!)
4. Click **"Create"**

⚠️ **IMPORTANT: Save your MySQL password! You'll need it for the WSGI file.**

### Step 3: View Database Details
- Write down (or copy):
  ```
  MySQL Host: saisahasra.mysql.pythonanywhere-services.com
  MySQL Username: saisahasra
  MySQL Password: [what you just set]
  MySQL Database: saisahasra$clean_coin
  ```

---

## ✅ PART 2: Run Deployment Commands (BASH CONSOLE)

### Step 1: Open Bash Console
- In PythonAnywhere dashboard
- Click **"Bash console"** (under "Consoles")
- A terminal window will open

### Step 2: Copy and Run These Commands

**Command Block 1: Clone Repository**
```bash
cd /home/saisahasra
git clone https://github.com/siri085/clean-coin.git
cd clean-coin
```

**Command Block 2: Create Virtual Environment**
```bash
mkvirtualenv --python=/usr/bin/python3.10 clean-coin-env
```

**Command Block 3: Install Dependencies**
```bash
source /home/saisahasra/.virtualenvs/clean-coin-env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 3: Verify Installation ✔️
```bash
python -c "import flask; import flask_mysqldb; print('✅ All packages installed!')"
```

---

## ✅ PART 3: Create MySQL Database Tables (WEB INTERFACE)

### Step 1: Open Database Interface
1. Click **"Databases"** tab
2. Click on your database name: `saisahasra$clean_coin`
3. Click **"Web interface"** (opens phpMyAdmin)

### Step 2: Create Tables
1. Click **"SQL"** tab at top
2. Copy the entire content from `database_setup.sql` file in your project
3. Paste it into the SQL editor
4. Click **"Go"** button

You should see:
```
✅ Database setup complete!
```

---

## ✅ PART 4: Configure Flask Web App (WEB INTERFACE)

### Step 1: Create Web App
1. Click **"Web"** tab
2. Click **"Add a new web app"** button
3. Choose domain: `saisahasra.pythonanywhere.com` (or your domain)
4. Click **"Next"**
5. Choose **"Flask"** framework
6. Choose **"Python 3.10"**
7. Click **"Next"**

### Step 2: Confirm Web App Creation
- You should see success message
- Stay on this page for next step

---

## ✅ PART 5: Configure WSGI File (WEB INTERFACE)

### Step 1: Edit WSGI Configuration
1. You should be in **"Web"** tab
2. Find section: **"Code"** → **"WSGI configuration file"**
3. Click the link (something like `/var/www/saisahasra_pythonanywhere_com_wsgi.py`)

### Step 2: Replace Web App WSGI
1. The file will open in editor
2. **Delete everything** (Ctrl+A → Delete)
3. Copy this entire code:

```python
"""
WSGI configuration for PythonAnywhere deployment
"""

import sys
import os

# Add your project directory to the Python path
project_home = '/home/saisahasra/clean-coin'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variables - REPLACE THE PASSWORD!
os.environ['MYSQL_HOST'] = 'saisahasra.mysql.pythonanywhere-services.com'
os.environ['MYSQL_USER'] = 'saisahasra'
os.environ['MYSQL_PASSWORD'] = 'YOUR_DATABASE_PASSWORD_HERE'  # <-- REPLACE WITH YOUR PASSWORD!
os.environ['MYSQL_DB'] = 'saisahasra$clean_coin'
os.environ['SECRET_KEY'] = 'clean-coin-secure-secret-key-2026'
os.environ['FLASK_ENV'] = 'production'

# Load environment variables
from pathlib import Path
env_file = Path(project_home) / '.env'
if env_file.exists():
    from dotenv import load_dotenv
    load_dotenv(env_file)

# Import Flask app
from app import app as application
```

4. **IMPORTANT**: Replace `YOUR_DATABASE_PASSWORD_HERE` with the MySQL password you created!
5. Click **"Save"**

---

## ✅ PART 6: Configure Virtual Environment (WEB INTERFACE)

### Step 1: Set Virtual Environment Path
1. Go to **"Web"** tab
2. Find section: **"Virtualenv"**
3. Click the input field
4. Enter: `/home/saisahasra/.virtualenvs/clean-coin-env`
5. Click **"Enter"** or **"Save"**

---

## ✅ PART 7: Add Static Files Mapping (WEB INTERFACE)

### Step 1: Map Static Files
1. Go to **"Web"** tab
2. Scroll to **"Static files:"** section
3. Click **"Add a new static files entry"**
4. Fill in:
   - **URL**: `/static/`
   - **Directory**: `/home/saisahasra/clean-coin/static`
5. Click the checkmark or **"Save"**

---

## ✅ PART 8: Reload Web App (WEB INTERFACE)

### Step 1: Reload Application
1. Go to **"Web"** tab
2. Click the green **"Reload"** button at the top
3. Wait 5-10 seconds for app to start

### Step 2: Check Status
- Wait for page to update
- You should see green status: **"Web app is running"**

---

## ✅ PART 9: Test Your Deployment

### Step 1: Visit Your App
1. Open browser
2. Go to: **https://saisahasra.pythonanywhere.com**
3. You should see the Clean Coin login/register page

### Step 2: Test Features
- [ ] Register a new account
- [ ] Login with OTP (should send to email)
- [ ] Dispose waste
- [ ] View dashboard
- [ ] Redeem rewards
- [ ] Check admin panel

### Step 3: Check Logs if Issues
1. Go to **"Web"** tab
2. Scroll to **"Log files"**
3. Click **"Error log"** or **"Server log"**
4. Look for error messages

---

## 🐛 Common Issues & Fixes

### Issue: "Connection refused" or "Database error"
**Fix**: 
1. Check MySQL password in wsgi.py is correct
2. Verify database name is: `saisahasra$clean_coin`
3. Go back to Databases tab and verify credentials

### Issue: "Static files not loading" (CSS/JS missing)
**Fix**:
1. Go to Web tab → Static files
2. Make sure you have entry: `/static/` → `/home/saisahasra/clean-coin/static`
3. Click Reload

### Issue: "Flask not found" or "ImportError"
**Fix**:
1. Open Bash console
2. Run: `source /home/saisahasra/.virtualenvs/clean-coin-env/bin/activate`
3. Run: `pip install flask flask-mysqldb mysqlclient python-dotenv`
4. Go back to Web tab and click Reload

### Issue: "ModuleNotFoundError: No module named 'flask_mysqldb'"
**Fix**:
1. Open Bash console
2. Run: `source /home/saisahasra/.virtualenvs/clean-coin-env/bin/activate`
3. Run: `pip install Flask-MySQLdb==1.0.1`
4. Click Reload in Web tab

### Issue: "Stale .pyc files" (weird errors after code update)
**Fix**:
1. Open Bash console
2. Run: `find /home/saisahasra/clean-coin -name "*.pyc" -delete`
3. Run: `find /home/saisahasra/clean-coin -name "__pycache__" -type d -delete`
4. Click Reload in Web tab

---

## 📝 Updating Your Code

### After Making Changes Locally:

1. Push to GitHub:
```bash
git add .
git commit -m "Update changes"
git push origin main
```

2. In PythonAnywhere Bash console:
```bash
cd /home/saisahasra/clean-coin
git pull origin main
```

3. Click **Reload** in Web tab

---

## 💾 Backup Your Database

### To backup:
```bash
mysqldump -h saisahasra.mysql.pythonanywhere-services.com \
          -u saisahasra \
          -p saisahasra$clean_coin > clean_coin_backup.sql

# It will ask for password - enter your MySQL password
```

### To restore:
```bash
mysql -h saisahasra.mysql.pythonanywhere-services.com \
      -u saisahasra \
      -p saisahasra$clean_coin < clean_coin_backup.sql
```

---

## 📞 Quick Links
- **PythonAnywhere Help**: https://help.pythonanywhere.com/
- **Your Web App**: https://saisahasra.pythonanywhere.com
- **Error Logs**: Web tab → Log files
- **Database Console**: Databases tab → Web interface

---

## ✨ You're All Set!

Your Clean Coin app is now LIVE at: **https://saisahasra.pythonanywhere.com** 🎉

---

**Questions or issues?** Check the error logs or open a Bash console to debug!
