# 🔧 Setup Guide - Clean Coin in VS Code

Complete step-by-step guide to get Clean Coin running in Visual Studio Code.

---

## 📋 Prerequisites Check

Before starting, ensure you have:
- [ ] Visual Studio Code installed
- [ ] Python 3.8+ installed (`python --version`)
- [ ] MySQL Server installed & running
- [ ] Git (optional, for version control)

---

## ⚙️ Step-by-Step Setup

### Step 1: Open Project in VS Code

1. Open Visual Studio Code
2. Go to **File → Open Folder**
3. Navigate to your project folder: `clean coin`
4. Click **Select Folder**

You should see the project structure in the Explorer panel on the left.

### Step 2: Open Terminal in VS Code

**Option A: Using Keyboard Shortcut**
- Press **Ctrl + `** (backtick) to open integrated terminal

**Option B: Using Menu**
1. Click **Terminal** in top menu
2. Select **New Terminal**

You should now see a terminal at the bottom of VS Code.

### Step 3: Verify Python Installation

In the terminal, run:
```bash
python --version
```

Expected output:
```
Python 3.x.x
```

If not recognized, add Python to PATH or use `python3` instead.

### Step 4: Install Python Packages

Run this command in the terminal:

```bash
pip install -r requirements.txt
```

**What it does:**
- Installs Flask framework
- Installs MySQL connector
- Installs Flask-Session
- All dependencies listed in `requirements.txt`

**Expected output:**
```
Successfully installed Flask-2.3.2 Flask-MySQLdb-1.0.1 ...
```

### Step 5: Configure MySQL

#### A. Start MySQL Server

**On Windows:**
- Open Services app → Find "MySQL80" → Right-click → Start
- Or use: `net start MySQL80`

**On macOS:**
```bash
brew services start mysql
```

**On Linux:**
```bash
sudo service mysql start
```

#### B. Create Database

1. Open MySQL Command Line Client or MySQL Workbench
2. Run this command:
```sql
CREATE DATABASE clean_coin;
```

#### C. Update Database Credentials (app.py)

1. In VS Code, open `app.py`
2. Find lines 30-34:
```python
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''  # Add your MySQL password here
app.config['MYSQL_DB'] = 'clean_coin'
```

3. Update the password if your MySQL has one:
```python
app.config['MYSQL_PASSWORD'] = 'your_mysql_password'
```

4. **Save the file** (Ctrl + S)

### Step 6: Run the Application

In the VS Code terminal, type:

```bash
python app.py
```

**You should see:**
```
============================================================
🌱 Clean Coin Website is starting...
============================================================
📍 Open your browser and go to: http://localhost:5000
🔑 Admin Password: admin123
============================================================
```

### Step 7: Open in Browser

1. **Auto-open (if enabled):** Browser opens automatically
2. **Manual:** Open browser and go to: **http://localhost:5000**

✅ **You're done!** The website is now running.

---

## 🧪 Testing the Application

### Test 1: Registration

1. Click "Register here"
2. Fill in:
   - Name: `John Doe`
   - Email: `john@example.com`
   - Mobile: `9876543210`
3. Click "Create Account"
4. You should see: "Registration successful!"

### Test 2: Login

1. Enter your email or mobile
2. Click "Generate OTP"
3. **Check VS Code terminal** for OTP (e.g., `123456`)
4. Enter OTP and click "Verify & Login"
5. You're logged in! ✅

### Test 3: Dispose Waste

1. Click "Dispose Waste" in navigation
2. Select "E-Waste" (15 points/kg)
3. Enter weight: 5
4. You should earn: **75 credits**
5. Click "Submit & Earn Credits"

### Test 4: Dashboard

1. Click "Dashboard"
2. See your stats:
   - Total disposals: 1
   - Total weight: 5 kg
   - Credits: 75

### Test 5: Admin Panel

1. Go to: **http://localhost:5000/admin**
2. Password: `admin123`
3. See all statistics and download CSV

---

## 🎯 Common VS Code Tips

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| **Ctrl + `** | Open/Close Terminal |
| **Ctrl + S** | Save File |
| **Ctrl + Z** | Undo |
| **Ctrl + Shift + P** | Command Palette |
| **Ctrl + F** | Find Text |
| **Ctrl + H** | Find & Replace |
| **Ctrl + /** | Comment Code |

### Useful VS Code Extensions

Install these extensions for better experience:

1. **Python** (Microsoft)
   - Auto-completion, debugging, linting

2. **Flask** (Don Jayamanne)
   - Flask snippets

3. **Thunder Client** or **REST Client**
   - Test API endpoints

4. **MySQL** (Jun Han)
   - MySQL database explorer

5. **Prettier**
   - Code formatter

### Install Extensions:

1. Click **Extensions** icon in left sidebar
2. Search extension name
3. Click **Install**

---

## 🔍 Debugging in VS Code

### Enable Debug Mode in Flask

1. Open `app.py`
2. Change last line:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```

3. **Reload changes automatically** (no need to restart)

### Set Breakpoints

1. Click line number on left (red dot appears)
2. Flask will pause at that line
3. Inspect variables in debug panel

### View Console Output

Terminal shows all Flask logs:
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
 * Restarting with stat reloader
 * Debugger active!
```

---

## 🛑 Stop the Application

**In VS Code terminal:**
- Press **Ctrl + C** to stop the server

The terminal will show:
```
KeyboardInterrupt
(venv)
```

---

## ⚡ Performance Tips

### 1. Use Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### 2. Optimize Imports

Remove unused imports in Python files to improve startup time.

### 3. Database Indexing

Add indexes to frequently queried columns:
```sql
ALTER TABLE users ADD INDEX idx_email (email);
ALTER TABLE waste_records ADD INDEX idx_user_id (user_id);
```

---

## 📚 File Navigation

Quick file access in VS Code:

**Press Ctrl + P** and type:
- `app.py` - Main application
- `login.html` - Login page
- `dispose.html` - Waste disposal page
- `style.css` - Stylesheet

---

## 🚀 Deployment from VS Code

### Generate Requirements File

```bash
pip freeze > requirements.txt
```

### Create .gitignore

Create new file named `.gitignore`:
```
__pycache__/
*.pyc
.env
venv/
.DS_Store
```

### Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/yourusername/clean-coin.git
git push -u origin main
```

---

## 🐛 Troubleshooting

### Issue: "python: command not found"

**Solution:**
```bash
# Use python3 instead
python3 app.py

# Or add Python to PATH
# Windows: Search "Environment Variables" → Add Python path
```

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```bash
# Ensure virtual environment is activated
# Then reinstall:
pip install -r requirements.txt
```

### Issue: "Can't connect to MySQL server"

**Solution:**
1. Start MySQL: `net start MySQL80` (Windows)
2. Verify credentials in `app.py`
3. Check if database exists: `CREATE DATABASE clean_coin;`

### Issue: "Port 5000 already in use"

**Solution:**
```bash
# Kill process using port 5000
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:5000 | xargs kill -9
```

### Issue: "Template not found"

**Solution:**
- Ensure `templates/` folder exists at root level
- Don't rename or move templates folder
- Check folder spelling (case-sensitive on Linux)

---

## 📖 Useful Commands Reference

```bash
# Virtual Environment
python -m venv venv          # Create
source venv/bin/activate     # Activate (Mac/Linux)
venv\Scripts\activate        # Activate (Windows)
deactivate                   # Deactivate

# Package Management
pip install -r requirements.txt   # Install all
pip list                          # List installed
pip freeze > requirements.txt     # Save packages
pip uninstall package_name       # Remove package

# Flask Commands
python app.py                # Run app
python -m flask run          # Alternative run
flask --version              # Check version

# MySQL Commands (in MySQL CLI)
CREATE DATABASE clean_coin;
USE clean_coin;
SHOW TABLES;
SELECT * FROM users;
```

---

## 💡 Pro Tips

1. **Use Source Control:** Git integration in VS Code for version history
2. **Split Terminal:** Open multiple terminals side-by-side
3. **Workspace:** Save workspace for quick project loading
4. **Settings Sync:** Sync VS Code settings across devices
5. **Live Share:** Collaborate with team members in real-time

---

## 📞 Getting Help

- **VS Code Docs:** https://code.visualstudio.com/docs
- **Flask Docs:** https://flask.palletsprojects.com
- **MySQL Docs:** https://dev.mysql.com/doc
- **Python Docs:** https://docs.python.org/3

---

## ✅ Checklist Before Production

- [ ] Change admin password
- [ ] Update MySQL credentials
- [ ] Set strong Flask SECRET_KEY
- [ ] Enable HTTPS
- [ ] Add input validation
- [ ] Test all features
- [ ] Backup database
- [ ] Set debug=False
- [ ] Add logging
- [ ] Monitor errors

---

**Happy Coding! 🚀**

For issues, refer to README.md or contact support.

