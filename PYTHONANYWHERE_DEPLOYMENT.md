# 🚀 Clean Coin - Deployment Guide to PythonAnywhere

PythonAnywhere is a Python-specific hosting platform that's perfect for Flask applications. No need for GitHub or complex setup!

---

## **Step 1: Create PythonAnywhere Account**

1. Go to https://www.pythonanywhere.com
2. Click **"Sign up"**
3. Choose the **Free Tier** (suitable for testing)
   - 1 web app powered by Flask
   - MySQL database
   - 100MB storage
4. Verify your email

---

## **Step 2: Create MySQL Database**

In PythonAnywhere Dashboard:

1. Go to **"Databases"** tab
2. Click **"Create a database"**
3. Database name: `clean_coin`
4. Choose MySQL
5. Set password (remember this!)
6. Note down:
   - **Host**: `yourname.mysql.pythonanywhere-services.com`
   - **Username**: `yourname`
   - **Password**: (what you set)
   - **Database**: `yourname$clean_coin`

---

## **Step 3: Upload Your Code**

### Option A: Using Web Upload (EASIEST)

1. Go to **"Files"** tab in dashboard
2. Navigate to `/home/yourname/`
3. Click **"Upload a file"**
4. Upload these files:
   - `app.py`
   - `requirements.txt`
   - `Procfile` (optional on PythonAnywhere)
   - All template files (in `/templates/` folder)
   - Static files (CSS, JS in `/static/` folder)

### Option B: Using Git Bash (RECOMMENDED)

1. Open a **"Bash console"** in PythonAnywhere
2. Run these commands:

```bash
cd /home/yourname
git clone https://github.com/YOUR_USERNAME/clean-coin.git
cd clean-coin
```

---

## **Step 4: Create Virtual Environment**

In the **Bash console**:

```bash
cd /home/yourname/clean-coin
mkvirtualenv --python=/usr/bin/python3.10 clean-coin-env
pip install -r requirements.txt
```

---

## **Step 5: Create Flask Web App**

1. Go to **"Web"** tab in dashboard
2. Click **"Add a new web app"**
3. Choose:
   - Domain: `yourname.pythonanywhere.com` (free) or custom domain
   - Python version: `3.10`
4. Click **"Next"**
5. Choose **"Flask"**
6. Source code location: `/home/yourname/clean-coin`
7. WSGI file location: `/home/yourname/clean-coin/wsgi.py`

---

## **Step 6: Configure WSGI File**

PythonAnywhere will create a `wsgi.py` file. Edit it to:

```python
import sys
import os

# Add your project directory to the path
project_home = '/home/yourname/clean-coin'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Load environment variables
os.environ['MYSQL_HOST'] = 'yourname.mysql.pythonanywhere-services.com'
os.environ['MYSQL_USER'] = 'yourname'
os.environ['MYSQL_PASSWORD'] = 'your_db_password'
os.environ['MYSQL_DB'] = 'yourname$clean_coin'
os.environ['SECRET_KEY'] = 'your-secret-key-here'
os.environ['FLASK_ENV'] = 'production'

# Import the Flask app
from app import app as application
```

---

## **Step 7: Configure Virtual Environment**

1. Go to **"Web"** tab
2. Find your web app
3. Scroll to **"Virtualenv"**
4. Enter: `/home/yourname/.virtualenvs/clean-coin-env`
5. Click save

---

## **Step 8: Set Environment Variables (IMPORTANT)**

1. Create a `.env` file in your project:

```bash
# In Bash console:
cd /home/yourname/clean-coin
nano .env
```

Add:
```
MYSQL_HOST=yourname.mysql.pythonanywhere-services.com
MYSQL_USER=yourname
MYSQL_PASSWORD=your_db_password
MYSQL_DB=yourname$clean_coin
SECRET_KEY=generate_random_string_here
FLASK_ENV=production
```

Save: `Ctrl+X` → `Y` → `Enter`

---

## **Step 9: Initialize Database**

### Option A: Using Bash Console

```bash
cd /home/yourname/clean-coin
source /home/yourname/.virtualenvs/clean-coin-env/bin/activate
python3 << 'EOF'
from app import app, mysql
with app.app_context():
    cursor = mysql.connection.cursor()
    # Run your database setup SQL here
    cursor.close()
    mysql.connection.commit()
EOF
```

### Option B: Manual SQL via Web Interface

1. Go to **"Databases"** → Click on `clean_coin`
2. Click **"Web interface"**
3. Execute SQL to create tables:

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    mobile VARCHAR(10) UNIQUE NOT NULL,
    otp_code VARCHAR(6),
    is_verified BOOLEAN DEFAULT FALSE,
    total_credits INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE waste_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    waste_type ENUM('plastic', 'metal', 'paper', 'organic') NOT NULL,
    weight_kg DECIMAL(10, 2) NOT NULL,
    credits_earned INT NOT NULL,
    disposed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE rewards (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    reward_name VARCHAR(100) NOT NULL,
    credits_used INT NOT NULL,
    coupon_code VARCHAR(50),
    redeemed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE daily_rewards (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    reward_points INT DEFAULT 0,
    reward_date DATE NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE bin_actions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    bin_id INT NOT NULL,
    action VARCHAR(50) NOT NULL,
    action_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE admin (
    id INT PRIMARY KEY,
    total_users INT DEFAULT 0,
    total_waste DECIMAL(10, 2) DEFAULT 0,
    total_credits_distributed INT DEFAULT 0
);
```

---

## **Step 10: Reload Web App**

1. Go to **"Web"** tab
2. Click the green **"Reload"** button
3. Wait 5-10 seconds for the app to start

---

## **Step 11: Test Your Deployment**

Visit: `https://yourname.pythonanywhere.com`

Test these flows:
- ✅ Register new account
- ✅ Login with OTP
- ✅ Dispose waste
- ✅ View dashboard
- ✅ Redeem rewards

---

## **Accessing Logs**

1. Go to **"Web"** tab
2. Scroll down to **"Log files"**
3. View:
   - **Error log**: App errors
   - **Server log**: Request logs
   - **Access log**: All requests

---

## **Updating Your Code**

### If using Git:
```bash
cd /home/yourname/clean-coin
git pull origin main
# Then reload in Web tab
```

### If uploading manually:
1. Upload new files via **"Files"** tab
2. Click **"Reload"** in **"Web"** tab

---

## **Common Issues & Solutions**

### Issue 1: "ImportError: No module named 'flask'"
**Solution**: Make sure virtual environment is set correctly in Web tab

### Issue 2: "Connection refused" for database
**Solution**: Check database host, username, password in wsgi.py and .env

### Issue 3: Static files not loading (CSS/JS not showing)
**Solution**:
1. Go to **"Web"** tab
2. Add a static files mapping:
   - URL: `/static/`
   - Directory: `/home/yourname/clean-coin/static`

### Issue 4: "ModuleNotFoundError: No module named 'dotenv'"
**Solution**: Install python-dotenv in virtual environment:
```bash
source /home/yourname/.virtualenvs/clean-coin-env/bin/activate
pip install python-dotenv
```

---

## **Upgrade to Paid (Optional)**

- **Beginner**: $5/month (better resources)
- **Professional**: $20/month (more web apps, disk space)
- More details at: https://www.pythonanywhere.com/pricing/

---

## **Custom Domain Setup**

1. Go to **"Web"** tab
2. Click on your web app
3. Find **"Domain name"**
4. Choose custom domain
5. Update your domain's DNS to point to PythonAnywhere IPs

---

## **Backup & Recovery**

### Backup your database:
```bash
# In Bash console
mysqldump -h yourname.mysql.pythonanywhere-services.com \
          -u yourname \
          -p yourname$clean_coin > clean_coin_backup.sql
```

### Restore from backup:
```bash
mysql -h yourname.mysql.pythonanywhere-services.com \
      -u yourname \
      -p yourname$clean_coin < clean_coin_backup.sql
```

---

## **Performance Tips**

1. **Enable Static File Caching**: Check "Add caching headers" in Web tab
2. **Use Bash Console for Testing**: Don't restart web app frequently
3. **Monitor Error Logs**: Check for repeated errors
4. **Optimize Database Queries**: Add indexes on frequently queried columns
5. **Use CDN for Static Files**: (Premium feature)

---

## **Summary: PythonAnywhere vs Render vs DigitalOcean**

| Feature | PythonAnywhere | Render | DigitalOcean |
|---------|---|---|---|
| **Ease** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| **Cost** | Free | Free | $5/month |
| **Python-Focused** | Yes | Yes | No |
| **MySQL** | Included | External | External |
| **Database Backup** | Built-in | Manual | Manual |
| **Best for** | Python Beginners | Modern Apps | Full Control |

---

**Your Clean Coin App is now LIVE on PythonAnywhere! 🎉**

For support: https://help.pythonanywhere.com/
