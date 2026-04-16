# 🌱 Clean Coin - Database Schema Update Guide

## What Changed?

Your Python code has been updated to match your new SQL schema with these column names:

### Old Column Names → New Column Names
- `name` → `full_name`
- `credits` → `total_credits`
- `weight` → `weight_kg`
- `points` → `credits_earned`
- `redemptions` table → `rewards` table
- `reward_type` → `reward_name`
- `points_used` → `credits_used`
- `created_at` → `disposed_at` (in waste_records)
- `created_at` → `redeemed_at` (in rewards)

### New Tables Added
- `daily_rewards` - for tracking daily reward points
- `bin_actions` - for tracking bin/container interactions
- `admin` - for storing admin credentials

### Waste Type Changes
Old:
```python
'wet_waste', 'dry_waste', 'glass_plastic', 'e_waste'
```

New (ENUM):
```
'Wet Waste', 'Dry Waste', 'Glass and Plastic Waste', 'E-Waste'
```

---

## 🚀 Step-by-Step Setup Instructions

### Step 1: Set Up the Database

```powershell
cd "c:\Users\siris\OneDrive\Desktop\clean coin"
python setup_clean_coin_db.py
```

**Expected Output:**
```
======================================================================
🔧 Setting up Clean Coin Database with Complete Schema
======================================================================

📌 Connecting to MySQL at localhost...
📌 Creating database 'clean_coin'...
✅ Database 'clean_coin' created

📌 Creating tables...
   - users table...
      ✅ users
   - waste_records table...
      ✅ waste_records
   - rewards table...
      ✅ rewards
   - daily_rewards table...
      ✅ daily_rewards
   - bin_actions table...
      ✅ bin_actions
   - admin table...
      ✅ admin

📌 Created tables:
      • users
      • waste_records
      • rewards
      • daily_rewards
      • bin_actions
      • admin

======================================================================
✅ Database setup completed successfully!
======================================================================

✅ You can now run: python app.py
```

---

### Step 2: Run the Application

```powershell
python app.py
```

**Expected Output:**
```
======================================================================
🌱 Clean Coin - Waste Disposal System
======================================================================
📋 Checking Database Connection...
======================================================================
🔧 Initializing Database...
======================================================================
Creating users table...
✅ Users table ready
Creating waste_records table...
✅ Waste records table ready
Creating rewards table...
✅ Rewards table ready
Creating daily_rewards table...
✅ Daily rewards table ready
Creating bin_actions table...
✅ Bin actions table ready
Creating admin table...
✅ Admin table ready

======================================================================
✅ Database tables initialized successfully!
======================================================================

🚀 Starting Flask Application...
======================================================================
📍 Access: http://localhost:5000
🔑 Admin: admin123
🌐 Debug Mode: ON
======================================================================
```

---

### Step 3: Open in Browser

Go to: **http://localhost:5000**

---

## 📝 How to Use the Updated System

### 1. Register
- Enter: **Full Name**, **Email**, **Mobile** (10 digits)
- System creates user with `total_credits = 0` and `is_verified = FALSE`

### 2. Login
- Enter email or mobile
- Receive OTP (check terminal)
- Enter OTP to login
- User status becomes `is_verified = TRUE`

### 3. Dispose Waste
- Select from: **Wet Waste** | **Dry Waste** | **Glass and Plastic Waste** | **E-Waste**
- Enter weight in kg
- System calculates `credits_earned`:
  - Wet Waste: 5 credits/kg
  - Dry Waste: 8 credits/kg
  - Glass and Plastic: 10 credits/kg
  - E-Waste: 15 credits/kg
- Record inserted in `waste_records` table with `disposed_at` timestamp

### 4. Check Dashboard
- View total `total_credits`
- See disposal history from `waste_records`
- View leaderboard (top users by `total_credits`)

### 5. Redeem Rewards
- Choose reward tier:
  - 🥉 **Bronze**: 100 credits → $5 Discount
  - 🥈 **Silver**: 250 credits → $15 Gift Card
  - 🥇 **Gold**: 500 credits → $50 Premium Gift Card
- System creates reward record in `rewards` table
- `total_credits` deducted immediately
- Coupon code can be stored in `coupon_code` field

### 6. Admin Panel
- Password: `admin123`
- View statistics (total users, disposals, weight, credits)
- See all `waste_records` with user details

---

## 📊 Database Schema Summary

### users
| Column | Type | Description |
|--------|------|-------------|
| id | INT PK | User ID |
| full_name | VARCHAR(100) | User's full name |
| email | VARCHAR(100) | User email (unique) |
| mobile | VARCHAR(15) | User mobile (unique) |
| otp_code | VARCHAR(10) | Current OTP (if generating) |
| is_verified | BOOLEAN | Account verified? |
| total_credits | INT | Accumulated credits |
| created_at | TIMESTAMP | Registration date |

### waste_records
| Column | Type | Description |
|--------|------|-------------|
| id | INT PK | Record ID |
| user_id | INT FK | Who disposed |
| waste_type | ENUM | Type of waste |
| weight_kg | DECIMAL | Weight in kg |
| credits_earned | INT | Credits earned |
| disposed_at | TIMESTAMP | When disposed |

### rewards
| Column | Type | Description |
|--------|------|-------------|
| id | INT PK | Reward ID |
| user_id | INT FK | Who redeemed |
| reward_name | VARCHAR(100) | Reward description |
| credits_used | INT | Credits spent |
| coupon_code | VARCHAR(50) | Coupon code |
| redeemed_at | TIMESTAMP | When redeemed |

### daily_rewards
| Column | Type | Description |
|--------|------|-------------|
| id | INT PK | Daily reward ID |
| user_id | INT FK | User getting reward |
| reward_points | INT | Points (default 10) |
| reward_date | DATE | Date of reward |

### bin_actions
| Column | Type | Description |
|--------|------|-------------|
| id | INT PK | Action ID |
| user_id | INT FK | Who interacted |
| waste_type | VARCHAR(50) | Type of waste |
| lid_status | VARCHAR(20) | Lid status |
| box_number | INT | Bin box number |
| action_time | TIMESTAMP | When action occurred |

### admin
| Column | Type | Description |
|--------|------|-------------|
| id | INT PK | Admin ID |
| username | VARCHAR(50) | Username |
| password | VARCHAR(100) | Password |

**Default Admin:**
- Username: `admin`
- Password: `admin123`

---

## 🔍 Troubleshooting

### Error: "Unknown column 'full_name'"
→ Database still has old schema. Run:
```powershell
python setup_clean_coin_db.py
```

### Error: "ENUM value out of range"
→ Waste type must be exactly:
- `Wet Waste` (not `wet_waste`)
- `Dry Waste` (not `dry_waste`)
- `Glass and Plastic Waste` (not `glass_plastic`)
- `E-Waste` (not `e_waste`)

### Error: "Table rewards doesn't exist"
→ Database needs to be recreated:
```powershell
python setup_clean_coin_db.py
```

### MySQL Connection Error
1. Make sure MySQL is running
2. Check username/password in app.py (lines 22-25)
3. Verify database exists: `mysql -u root -p`
   ```sql
   SHOW DATABASES;
   ```

---

## ✨ Files Updated

- ✅ `app.py` - Updated with new column names
- ✅ `app_new.py` - Updated with new column names
- ✨ `setup_clean_coin_db.py` - Creates complete new schema
- 📋 `README_UPDATES.md` - This file

---

## 🎯 Next Steps

1. Run `python setup_clean_coin_db.py` to create the database
2. Run `python app.py` to start the application
3. Test the complete flow: Register → Login → Dispose → Redeem
4. Check admin panel with password `admin123`

**Everything is ready!** 🚀
