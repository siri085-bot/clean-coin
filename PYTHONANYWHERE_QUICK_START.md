# PythonAnywhere Quick Start Checklist

## ✅ Pre-Deployment Checklist

- [ ] PythonAnywhere account created
- [ ] MySQL database created (note the details)
- [ ] Code uploaded to PythonAnywhere
- [ ] Virtual environment created
- [ ] Requirements.txt dependencies installed
- [ ] WSGI file configured with your credentials
- [ ] Static files mapping added
- [ ] Database tables created
- [ ] Web app reloaded

---

## 🔑 Your PythonAnywhere Credentials (SAVE THESE!)

```
PythonAnywhere Username: _____________
PythonAnywhere Password: Keep in password manager

MySQL Host: ________________.mysql.pythonanywhere-services.com
MySQL Username: _____________
MySQL Password: _____________
MySQL Database: _____________$clean_coin

Your Web App URL: https://_____________.pythonanywhere.com
WSGI File Location: /home/____________/clean-coin/wsgi.py
Virtual Env Path: /home/____________/.virtualenvs/clean-coin-env
```

---

## 📋 Step-by-Step Quick Reference

### 1. Create MySQL Database
- **Location**: Databases tab
- **Name**: clean_coin
- **Type**: MySQL
- **Action**: Click "Create database"

### 2. Upload Code
- **Location**: Files tab
- **Method**: Git clone OR manual upload
- **Files needed**: app.py, requirements.txt, templates/, static/

### 3. Create Virtual Environment
```bash
mkvirtualenv --python=/usr/bin/python3.10 clean-coin-env
pip install -r requirements.txt
```

### 4. Create Flask Web App
- **Location**: Web tab → "Add a new web app"
- **Framework**: Flask
- **Python Version**: 3.10
- **Source Code**: /home/yourname/clean-coin

### 5. Configure WSGI File
- **Location**: Web tab → Click your app name → WSGI configuration
- **Edit**: Update host, user, password with your DB credentials
- **Save**: Click "Save"

### 6. Set Virtual Environment
- **Location**: Web tab → Virtual environment
- **Path**: /home/yourname/.virtualenvs/clean-coin-env

### 7. Add Static Files Mapping
- **Location**: Web tab → "Static files"
- **URL**: /static/
- **Directory**: /home/yourname/clean-coin/static

### 8. Reload & Test
- **Location**: Web tab → "Reload" button (green)
- **Test**: Visit https://yourname.pythonanywhere.com
- **Expected**: Login/Register page appears

---

## 🐛 Troubleshooting

### Error: "ImportError: No module named 'Flask'"
```bash
# Make sure you're in the right virtual environment
source /home/yourname/.virtualenvs/clean-coin-env/bin/activate
pip install -r requirements.txt
```

### Error: "Connection refused" (Database)
```
Check in wsgi.py:
- MYSQL_HOST matches DB host from Databases tab
- MYSQL_USER matches DB username
- MYSQL_PASSWORD is correct
- MYSQL_DB has correct format: username$clean_coin
```

### Error: "Static files not found" (CSS/JS not loading)
```
In Web tab → Static files → Add mapping:
URL: /static/
Directory: /home/yourname/clean-coin/static
```

### Error: "ModuleNotFoundError: No module named 'mysqlclient'"
```bash
# In Bash console
source /home/yourname/.virtualenvs/clean-coin-env/bin/activate
pip install mysqlclient
```

---

## 📝 Database Schema Quick Reference

**Table: users**
```sql
id, full_name, email, mobile, otp_code, is_verified, total_credits, created_at
```

**Table: waste_records**
```sql
id, user_id, waste_type, weight_kg, credits_earned, disposed_at
```

**Table: rewards**
```sql
id, user_id, reward_name, credits_used, coupon_code, redeemed_at
```

---

## 🔄 Updating Your App

### After Making Code Changes:

1. Upload new files / Git pull
2. Go to **Web** tab
3. Click **"Reload"** (green button)
4. Wait 5-10 seconds
5. Visit your URL to test

---

## 📞 Support Links

- **PythonAnywhere Help**: https://help.pythonanywhere.com/
- **Flask Documentation**: https://flask.palletsprojects.com/
- **MySQL Documentation**: https://dev.mysql.com/

---

## 💡 Pro Tips

1. **Check Error Logs Regularly**
   - Web tab → Log files → Error log

2. **Use Bash Console for Testing**
   - Doesn't require web app restart

3. **Keep Backups**
   ```bash
   mysqldump -h host -u user -p clean_coin > backup.sql
   ```

4. **Monitor Free Resources**
   - Check "Web" dashboard for CPU/memory usage

5. **Upgrade When Needed**
   - Free tier → Beginner ($5/month) for more resources

---

**Let me know if you get stuck on any step!** 🚀
