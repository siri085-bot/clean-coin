# 🚀 Clean Coin - Deployment Guide to Render

## Step-by-Step Deployment Instructions

### Prerequisites
- GitHub account (for code hosting)
- Render account (free)
- MySQL database (options below)

---

## **Option 1: Deploy with Free MySQL on Render (RECOMMENDED)**

### Step 1: Initialize Git Repository

```powershell
cd "c:\Users\siris\OneDrive\Desktop\clean coin"
git init
git add .
git commit -m "Initial commit for Clean Coin deployment"
```

### Step 2: Push to GitHub

1. Go to https://github.com/new
2. Create a new repository named `clean-coin`
3. Don't initialize with README (we already have content)
4. Copy the commands and run in PowerShell:

```powershell
cd "c:\Users\siris\OneDrive\Desktop\clean coin"
git remote add origin https://github.com/YOUR_USERNAME/clean-coin.git
git branch -M main
git push -u origin main
```

### Step 3: Set Up MySQL Database

**Option A: Using JawsDB MySQL (Free on Render)**

1. Go to https://www.jawsdb.com
2. Sign up with GitHub
3. Create a free MySQL instance
4. Get your connection string (looks like: `mysql://user:pass@host/db`)
5. Extract credentials from the URL

**Option B: Using Railway MySQL (More Reliable)**

1. Go to https://railway.app
2. Sign up with GitHub
3. Create a new project
4. Add MySQL plugin
5. Get the connection details

### Step 4: Create Render Service

1. Go to https://render.com
2. Sign up with GitHub
3. Click **"New +"** → **"Web Service"**
4. Select your GitHub repository (`clean-coin`)
5. Configure the service:
   - **Name**: `clean-coin`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt && python setup_clean_coin_db.py`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: Free

### Step 5: Add Environment Variables

In the Render dashboard:
1. Go to your service → **Environment**
2. Add these variables:

```
MYSQL_HOST=your_jawsdb_host
MYSQL_USER=your_jawsdb_user
MYSQL_PASSWORD=your_jawsdb_password
MYSQL_DB=your_jawsdb_database
SECRET_KEY=generate_a_random_string_here
```

### Step 6: Deploy

1. Click **Deploy**
2. Wait for the build to complete (3-5 minutes)
3. Your app will be live at: `https://clean-coin.onrender.com`

---

## **Option 2: Using DigitalOcean ($5/month - MOST RELIABLE)**

### Step 1: Create DigitalOcean Droplet

1. Go to https://www.digitalocean.com
2. Create account → Add payment method
3. Click **"Create"** → **"Droplets"**
4. Choose:
   - Image: Ubuntu 22.04
   - Size: Basic ($5/month)
   - Region: Closest to you
   - Click **Create**

### Step 2: SSH into Droplet

```powershell
# Copy the droplet IP from dashboard
ssh root@YOUR_DROPLET_IP
```

### Step 3: Set Up Server

```bash
# Update system
apt update && apt upgrade -y

# Install Python and MySQL
apt install python3-pip python3-venv mysql-server -y

# Clone your repository
cd /home
git clone https://github.com/YOUR_USERNAME/clean-coin.git
cd clean-coin

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn

# Set up database
mysql -u root < setup_clean_coin_db.py
```

### Step 4: Create .env File

```bash
nano /home/clean-coin/.env
```

Add:
```
MYSQL_HOST=localhost
MYSQL_USER=your_db_user
MYSQL_PASSWORD=your_db_password
MYSQL_DB=clean_coin
SECRET_KEY=your_secret_key
```

### Step 5: Start Application

```bash
gunicorn app:app --bind 0.0.0.0:5000
```

---

## **Common Issues & Solutions**

### Issue 1: Database Connection Error
**Solution**: Check MySQL host is correct and firewall allows connections

### Issue 2: Static Files Not Loading
**Solution**: Flask automatically serves static files. Check path in HTML

### Issue 3: Email Not Sending
**Solution**: Update Gmail credentials in .env file. Use App Password (16 chars)

### Issue 4: Build Fails on Render
**Solution**: Check Procfile and runtime.txt exist, check requirements.txt syntax

---

## **Testing Your Deployment**

1. Visit your deployed URL
2. Test these flows:
   - Register new account
   - Login with OTP
   - Dispose waste
   - View dashboard
   - Redeem rewards

---

## **Custom Domain Setup**

### For Render:
1. Go to service settings → **Custom Domain**
2. Add your domain
3. Update DNS at your domain registrar

### For DigitalOcean:
1. Point domain DNS to droplet IP
2. Set up SSL with Let's Encrypt

---

## **Monitoring & Logs**

**On Render**:
- Dashboard → Logs tab shows real-time logs

**On DigitalOcean**:
```bash
tail -f /home/clean-coin/nohup.out
journalctl -u clean-coin -f
```

---

## **Performance Tips**

1. Enable caching in Render dashboard
2.  Use CDN for static files
3. Optimize database queries
4. Monitor error rates

---

## **Next Steps**

✅ Push code to GitHub
✅ Set up MySQL database
✅ Create Render/DigitalOcean account
✅ Deploy application
✅ Test all features
✅ Set up custom domain (optional)

---

**Your Clean Coin App is now LIVE! 🎉**
