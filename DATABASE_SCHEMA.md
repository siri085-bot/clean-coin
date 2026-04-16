# 📋 Complete Database Schema Reference

## Your New Database Structure

### 1. USERS Table
```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    mobile VARCHAR(15) UNIQUE,
    otp_code VARCHAR(10),
    is_verified BOOLEAN DEFAULT FALSE,
    total_credits INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Purpose**: Store user account information
**Key Columns**:
- `full_name` - User's full name (from registration form)
- `email` - Email address (used for login)
- `mobile` - Phone number (used for login, OTP delivery)
- `otp_code` - Current OTP being used (if generating)
- `is_verified` - Has OTP been verified? TRUE = logged in at least once
- `total_credits` - Accumulation of all credits earned from waste disposal

---

### 2. WASTE_RECORDS Table
```sql
CREATE TABLE waste_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    waste_type ENUM('Wet Waste', 'Dry Waste', 'Glass and Plastic Waste', 'E-Waste') NOT NULL,
    weight_kg DECIMAL(10,2) NOT NULL,
    credits_earned INT NOT NULL,
    disposed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

**Purpose**: Track every waste disposal by each user
**Key Columns**:
- `user_id` - Which user disposed the waste
- `waste_type` - Type of waste (ENUM forces correct values)
- `weight_kg` - How many kg this user disposed
- `credits_earned` - Points earned from this disposal
  - Wet: 5 × kg
  - Dry: 8 × kg
  - Glass/Plastic: 10 × kg
  - E-Waste: 15 × kg
- `disposed_at` - Timestamp of disposal

**Example Data:**
```
user_id=1, waste_type='Wet Waste', weight_kg=5.50, credits_earned=27
user_id=1, waste_type='E-Waste', weight_kg=2.00, credits_earned=30
```

---

### 3. REWARDS Table (Redemptions)
```sql
CREATE TABLE rewards (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    reward_name VARCHAR(100) NOT NULL,
    credits_used INT NOT NULL,
    coupon_code VARCHAR(50),
    redeemed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

**Purpose**: Track all reward redemptions
**Key Columns**:
- `user_id` - Which user redeemed
- `reward_name` - What reward they got:
  - "Discount Coupon (10% OFF)" (100 credits)
  - "Gift Card" (250 credits)
  - "Premium Reward" (500 credits)
- `credits_used` - How many credits they spent
- `coupon_code` - Generated coupon/voucher code
- `redeemed_at` - When they redeemed

**Example Data:**
```
user_id=1, reward_name='Discount Coupon (10% OFF)', credits_used=100, coupon_code='CC-2024-001'
```

---

### 4. DAILY_REWARDS Table
```sql
CREATE TABLE daily_rewards (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    reward_points INT DEFAULT 10,
    reward_date DATE NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

**Purpose**: Track daily bonus points (for future feature)
**Usage**: Give users 10 points per day they log in/participate

---

### 5. BIN_ACTIONS Table
```sql
CREATE TABLE bin_actions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    waste_type VARCHAR(50) NOT NULL,
    lid_status VARCHAR(20) DEFAULT 'Opened',
    box_number INT NOT NULL,
    action_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

**Purpose**: Track physical bin/container interactions (IoT integration ready)
**Usage**: Log when user opens/closes bins, what type of waste, which box

---

### 6. ADMIN Table
```sql
CREATE TABLE admin (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL
);
```

**Default Record:**
```
username: admin
password: admin123
```

**Purpose**: Store admin login credentials

---

## 📊 Data Flow Diagram

### User Journey:
```
Registration Form
       ↓
   INSERT INTO users (full_name, email, mobile, total_credits=0, is_verified=FALSE)
       ↓
Login with OTP
       ↓
   UPDATE users SET is_verified=TRUE
       ↓
Dispose Waste
       ↓
   INSERT INTO waste_records (user_id, waste_type, weight_kg, credits_earned)
   UPDATE users SET total_credits = total_credits + credits_earned
       ↓
Dashboard (View Stats)
       ↓
   SELECT SUM(credits_earned) FROM waste_records WHERE user_id = X
   SELECT COUNT(*) FROM waste_records WHERE user_id = X
       ↓
Redeem Reward
       ↓
   INSERT INTO rewards (user_id, reward_name, credits_used, coupon_code)
   UPDATE users SET total_credits = total_credits - credits_used
```

---

## 🔑 Key Point: Why Column Names Matter

**Old Schema** → **New Schema** (Your Choice!)
```
users.name         → users.full_name
users.credits      → users.total_credits
waste_records.weight → waste_records.weight_kg
waste_records.points → waste_records.credits_earned
redemptions        → rewards
```

The **Python code has been rewritten** to use your new schema names in ALL queries.

---

## 🎯 Python Code Examples

### Register User (INSERT)
```python
cursor.execute("""
    INSERT INTO users (full_name, email, mobile, total_credits, is_verified, created_at)
    VALUES (%s, %s, %s, 0, FALSE, NOW())
""", (name, email, mobile))
```

### Dispose Waste (INSERT + UPDATE)
```python
# Insert waste record
cursor.execute("""
    INSERT INTO waste_records (user_id, waste_type, weight_kg, credits_earned, disposed_at)
    VALUES (%s, %s, %s, %s, NOW())
""", (user_id, waste_type, weight, points))

# Update user credits
cursor.execute("""
    UPDATE users SET total_credits = total_credits + %s WHERE id = %s
""", (points, user_id))
```

### Dashboard Stats (SELECT)
```python
cursor.execute("""
    SELECT 
        COUNT(*) as disposal_count,
        SUM(weight_kg) as total_weight,
        SUM(credits_earned) as total_points
    FROM waste_records
    WHERE user_id = %s
""", (user_id,))
```

### Redeem Reward (INSERT + UPDATE)
```python
cursor.execute("""
    INSERT INTO rewards (user_id, reward_name, credits_used, redeemed_at)
    VALUES (%s, %s, %s, NOW())
""", (user_id, reward_name, credits_used))

cursor.execute("""
    UPDATE users SET total_credits = total_credits - %s WHERE id = %s
""", (credits_used, user_id))
```

---

## ✨ Everything Maps Perfectly!

| Form Field | Table | Column |
|-----------|-------|--------|
| Full Name | users | full_name |
| Email | users | email |
| Mobile | users | mobile |
| Waste Type | waste_records | waste_type |
| Weight (kg) | waste_records | weight_kg |
| Reward Type | rewards | reward_name |

---

## 🚀 Ready to Deploy!

All your Python code is synced with this schema. Just:

```powershell
python setup_clean_coin_db.py
python app.py
```

Done! 🎉
