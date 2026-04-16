# 📧 Clean Coin - Email OTP Setup Guide

## ✅ What Changed

OTP delivery has been updated from **Terminal/Console** to **Email**:

- ❌ Old: OTP printed to terminal (`[DEMO OTP] Code: 123456`)
- ✅ New: OTP sent to user's registered email address

---

## 🚀 How to Configure Email (Gmail)

### Step 1: Create/Use Your Gmail Account

You need a Gmail account to send emails. If you don't have one:
- Go to https://accounts.google.com/signup
- Create a new account

### Step 2: Enable 2-Step Verification (Required)

1. Go to https://myaccount.google.com/
2. Click **Security** in the left menu
3. Scroll to **How you sign in to Google**
4. Enable **2-Step Verification**
5. Follow the prompts

### Step 3: Create App Password

1. Go to https://myaccount.google.com/
2. Click **Security** in the left menu
3. Scroll to **App passwords** (only visible if 2FA is enabled)
4. Select: **App**: Mail, **Device**: Windows Computer
5. Google will generate a 16-character password
6. **Copy this password** (you'll need it)

### Step 4: Update app.py and app_new.py

Open `app.py` and find this section (around line 62-65):

```python
def send_otp(contact):
    """Generate and send OTP via email"""
    # ...
    sender_email = "cleancoin2024@gmail.com"  # ← CHANGE THIS
    sender_password = "your_app_password_here"  # ← CHANGE THIS
```

Replace with your actual credentials:

```python
def send_otp(contact):
    """Generate and send OTP via email"""
    # ...
    sender_email = "your_email@gmail.com"  # Your Gmail address
    sender_password = "xxxx xxxx xxxx xxxx"  # Your 16-char App Password
```

**Do the same for app_new.py (around line 62-65)**

### Example:

```python
sender_email = "alice@gmail.com"
sender_password = "abcd efgh ijkl mnop"  # 16 characters with spaces
```

---

## 🧪 Testing Email Configuration

### Method 1: Run the App and Test

1. Start the app:
   ```powershell
   python app.py
   ```

2. Go to http://localhost:5000

3. Register a new account with your real email

4. Click "Generate OTP"

5. Check your email inbox (and spam folder)

If you see the OTP email → ✅ **Email is working!**

If you don't see it → Check the Terminal/Console for error messages

### Method 2: Test Email Directly (Python)

Create a file called `test_email.py`:

```python
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

sender_email = "your_email@gmail.com"
sender_password = "xxxx xxxx xxxx xxxx"
receiver_email = "test@gmail.com"

try:
    server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
    server.login(sender_email, sender_password)
    
    message = MIMEMultipart()
    message["Subject"] = "Test Email"
    message["From"] = sender_email
    message["To"] = receiver_email
    message.attach(MIMEText("Hello! This is a test email.", "plain"))
    
    server.sendmail(sender_email, receiver_email, message.as_string())
    server.quit()
    
    print("✅ Email sent successfully!")

except Exception as e:
    print(f"❌ Error: {e}")
```

Run it:
```powershell
python test_email.py
```

---

## 🔧 Troubleshooting Email Issues

### Error: "Authentication failed"
- **Cause**: Wrong email or password
- **Fix**: Double-check your Gmail address and 16-character App Password in app.py
- **Note**: Use App Password, NOT your regular Gmail password

### Error: "SMTP connection refused"
- **Cause**: Gmail SMTP settings wrong
- **Fix**: Make sure you're using:
  - Host: `smtp.gmail.com`
  - Port: `465` (SSL)
  - Protocol: SMTP_SSL (not regular SMTP)

### Error: "Less secure app access"
- **Cause**: Your Gmail account blocks "less secure" apps
- **Fix**: Use App Passwords instead (see Step 3 above)
- Don't disable 2FA security, just use App Passwords

### Email Not Arriving

1. Check **Spam/Junk folder** in your email
2. Check that you're using the correct email address in login
3. Check the console/terminal for error messages:
   ```
   ⚠️ Email sending failed: (error message)
   ```

---

## 💡 Using Different Email Providers

### Microsoft Outlook

```python
sender_email = "your_email@outlook.com"
sender_password = "your_password"  # Your actual Outlook password

server = smtplib.SMTP('smtp-mail.outlook.com', 587)
server.starttls()  # Use TLS instead of SSL
```

### Yahoo Mail

```python
sender_email = "your_email@yahoo.com"
sender_password = "your_app_password"  # Use App-specific password

server = smtplib.SMTP('smtp.mail.yahoo.com', 465)
```

---

## 📋 Email Template

The OTP email sent to users looks like:

```
🌱 Clean Coin
═══════════════════════════════════════

Hello,
Your OTP code for Clean Coin login is:

┌─────────────┐
│   123456    │  ← 6-digit OTP
└─────────────┘

⏰ This OTP is valid for 10 minutes only.
🔐 Do not share this code with anyone.

If you didn't request this OTP, please ignore this email.

───────────────────────────────────────
Clean Coin - Incentivised Waste Disposal System
Making the world greener, one disposal at a time 🌍
```

---

## 🛡️ Security Notes

1. **Never commit credentials to GitHub** - Keep your password in app.py locally only
2. **Use App Passwords** - Better than regular passwords for security
3. **Enable 2FA** - Protects your Gmail account
4. **OTP expires in 10 minutes** - Prevents brute force attacks
5. **Limited attempts** - Only 3 OTP tries allowed

---

## ✨ After Configuration

Once email is set up:

1. ✅ Users register with their email
2. ✅ Users request OTP → Email is sent
3. ✅ Users check email for OTP code
4. ✅ Users enter OTP to login
5. ✅ Full authentication flow works!

---

## 📝 Quick Checklist

- [ ] Gmail account created
- [ ] 2-Step Verification enabled
- [ ] App Password generated (16 characters)
- [ ] `sender_email` updated in app.py
- [ ] `sender_password` updated in app.py
- [ ] `sender_email` updated in app_new.py
- [ ] `sender_password` updated in app_new.py
- [ ] Test email sent successfully
- [ ] OTP received in email


## 🚀 Ready!

Once you've set up Gmail credentials, run:

```powershell
python app.py
```

And test the complete flow! 🎉

---

## 🆘 Still Having Issues?

Check the terminal/console output when you:
1. Click "Generate OTP"
2. Look for messages like:
   - ✅ `OTP sent to email: user@gmail.com`
   - ⚠️ `Email sending failed: (error)`
   - 📌 `[DEBUG] OTP Code: 123456`

The debug message shows the OTP code temporarily while you're setting up. Once everything works, the OTP will only be in the user's email!
