# 🚀 OTP Email Configuration - Quick Reference

## ✅ Status: OTP delivery changed from Terminal → Email

---

## 📝 What You Need To Do

### Step 1: Open app.py
```
File: C:\Users\siris\OneDrive\Desktop\clean coin\app.py
Line: ~63-64
```

Find this:
```python
sender_email = "cleancoin2024@gmail.com"
sender_password = "your_app_password_here"
```

Change to your Gmail:
```python
sender_email = "YOUR_EMAIL@gmail.com"
sender_password = "YOUR_16_CHAR_APP_PASSWORD"
```

### Step 2: Open app_new.py
```
File: C:\Users\siris\OneDrive\Desktop\clean coin\app_new.py
Line: ~63-64
```

Change the same lines to your Gmail credentials.

### Step 3: Get Gmail App Password

Go to: https://myaccount.google.com/
1. Click **Security**
2. Find **App passwords**
3. Copy the 16-character password
4. Paste into app.py and app_new.py

---

## 🎯 Example

**Before:**
```python
sender_email = "cleancoin2024@gmail.com"
sender_password = "your_app_password_here"
```

**After (Real Example):**
```python
sender_email = "alice.smith@gmail.com"
sender_password = "abcd efgh ijkl mnop"
```

---

## 🧪 Test It

```powershell
cd "C:\Users\siris\OneDrive\Desktop\clean coin"
python app.py
```

1. Go to http://localhost:5000
2. Register a new account
3. Click "Generate OTP"
4. **Check your email inbox for OTP**
5. Enter OTP to login

---

## ✨ What Happens

| Action | Before | After |
|--------|--------|-------|
| Click "Generate OTP" | OTP prints to terminal | Email sent to user |
| User sees message | "Check console" | "Check your email" |
| How user gets code | Watch terminal | Receives email |
| Security | Code visible in terminal | Code in email only |

---

## 🆘 Troubleshooting

### "Can't send email"
→ Check credentials are correct in app.py (sender_email & sender_password)

### "Authentication failed"
→ Use App Password (16 characters), not regular Gmail password

### "Email not arriving"
→ Check spam/junk folder in email

### Still want terminal OTP? (For Testing)
→ Don't change credentials, OTP will print to console as backup

---

## 📚 Full Guides

- **EMAIL_SETUP_GUIDE.md** - Complete Gmail setup with screenshots
- **OTP_EMAIL_UPDATE.md** - Detailed changes overview

---

## ✅ When Done

Your users will:
1. Register with email
2. Get OTP sent to their email
3. Check their inbox
4. Enter OTP to login
5. Access the system! 🎉

---

## 🎓 Remember

- Gmail requires **App Password** (not regular password)
- App Password is **16 characters** with spaces
- Need **2-Step Verification** enabled first
- **OTP expires in 10 minutes**
- Users get **3 attempts** to enter correct OTP

---

That's it! You're done with the setup! 🚀
