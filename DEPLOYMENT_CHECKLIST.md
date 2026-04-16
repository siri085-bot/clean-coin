# 🎯 Clean Coin Deployment Checklist (saisahasra)

**Start Time**: ___________  
**Completion Time**: ___________

---

## PART 1️⃣: MySQL Database Setup (5 minutes)

- [ ] Logged into PythonAnywhere
- [ ] Clicked "Databases" tab
- [ ] Created new MySQL database with name: `clean_coin`
- [ ] Set MySQL password: ___________________
- [ ] Copied MySQL Host: `saisahasra.mysql.pythonanywhere-services.com`
- [ ] Copied MySQL Database: `saisahasra$clean_coin`

✅ **Part 1 Complete!**

---

## PART 2️⃣: Clone & Install (10 minutes)

### In Bash Console:

- [ ] Ran: `cd /home/saisahasra && git clone https://github.com/siri085/clean-coin.git`
- [ ] Ran: `cd clean-coin`
- [ ] Ran: `mkvirtualenv --python=/usr/bin/python3.10 clean-coin-env`
- [ ] Ran: `source /home/saisahasra/.virtualenvs/clean-coin-env/bin/activate`
- [ ] Ran: `pip install --upgrade pip`
- [ ] Ran: `pip install -r requirements.txt`
- [ ] Verified installation with: `python -c "import flask; print('✅ OK')"`

✅ **Part 2 Complete!**

---

## PART 3️⃣: Create Database Tables (5 minutes)

### In PythonAnywhere:

- [ ] Clicked "Databases" tab
- [ ] Clicked database: `saisahasra$clean_coin`
- [ ] Clicked "Web interface" (phpMyAdmin)
- [ ] Clicked "SQL" tab
- [ ] Copied content from `database_setup.sql`
- [ ] Pasted into SQL editor
- [ ] Clicked "Go" button
- [ ] Saw message: "Database setup complete!"

✅ **Part 3 Complete!**

---

## PART 4️⃣: Create Flask Web App (5 minutes)

### In PythonAnywhere Web Tab:

- [ ] Clicked "Web" tab
- [ ] Clicked "Add a new web app"
- [ ] Domain: `saisahasra.pythonanywhere.com`
- [ ] Framework: Flask
- [ ] Python: 3.10
- [ ] Web app created successfully

✅ **Part 4 Complete!**

---

## PART 5️⃣: Configure WSGI File (5 minutes)

### In WSGI Editor:

- [ ] Clicked "WSGI configuration file" link
- [ ] Deleted all existing content
- [ ] Pasted new WSGI code
- [ ] **Replaced password**: `YOUR_DATABASE_PASSWORD_HERE` → [Your actual MySQL password]
- [ ] Clicked "Save"

```
Expected line should look like:
os.environ['MYSQL_PASSWORD'] = 'your_actual_password_here'
```

✅ **Part 5 Complete!**

---

## PART 6️⃣: Set Virtual Environment (2 minutes)

### In Web Tab:

- [ ] Found "Virtualenv" section
- [ ] Entered: `/home/saisahasra/.virtualenvs/clean-coin-env`
- [ ] Pressed Enter/Save

✅ **Part 6 Complete!**

---

## PART 7️⃣: Add Static Files (2 minutes)

### In Web Tab:

- [ ] Scrolled to "Static files"
- [ ] Clicked "Add new static files entry"
- [ ] URL: `/static/`
- [ ] Directory: `/home/saisahasra/clean-coin/static`
- [ ] Saved

✅ **Part 7 Complete!**

---

## PART 8️⃣: Reload Web App (1 minute)

### In Web Tab:

- [ ] Clicked green "Reload" button
- [ ] Waited 5-10 seconds
- [ ] Saw status: "Web app is running" (green)

✅ **Part 8 Complete!**

---

## PART 9️⃣: Test Your App (5 minutes)

### Testing:

- [ ] Opened browser
- [ ] Visited: https://saisahasra.pythonanywhere.com
- [ ] Saw login/register page ✅
- [ ] Registered a test account
- [ ] Verified email OTP sent ✅
- [ ] Logged in successfully ✅
- [ ] Disposed waste (got credits) ✅
- [ ] Viewed dashboard ✅
- [ ] Tried redeeming rewards ✅

✅ **Part 9 Complete!**

---

## 🎉 DEPLOYMENT SUCCESSFUL!

**Total Time**: ____________ minutes  
**Live URL**: https://saisahasra.pythonanywhere.com  
**Database**: saisahasra$clean_coin  
**Status**: ✅ LIVE AND RUNNING

---

## 📋 Important Information (Save This!)

```
PythonAnywhere Username: saisahasra
GitHub Repository: https://github.com/siri085/clean-coin
Web App URL: https://saisahasra.pythonanywhere.com

MySQL Details:
  Host: saisahasra.mysql.pythonanywhere-services.com
  Username: saisahasra
  Password: [SAVED SECURELY]
  Database: saisahasra$clean_coin

Virtual Environment: /home/saisahasra/.virtualenvs/clean-coin-env
Project Directory: /home/saisahasra/clean-coin
```

---

## 🆘 If You Get Stuck

**Issue**: Database connection error
→ Check password in wsgi.py matches MySQL password

**Issue**: Static files not loading
→ Verify static files mapping in Web tab

**Issue**: Flask not found
→ Activate venv and reinstall: `pip install flask flask-mysqldb`

**Issue**: Weird errors after code update
→ Run: `find /home/saisahasra/clean-coin -name "*.pyc" -delete`

---

## 🔄 Future Updates

When you make code changes:
```bash
cd /home/saisahasra/clean-coin
git add .
git commit -m "Your message"
git push origin main

# Then in PythonAnywhere Bash:
git pull origin main

# Then in Web tab: Click Reload
```

---

**🚀 Your Clean Coin app is now LIVE!**

Share your URL: `https://saisahasra.pythonanywhere.com`
