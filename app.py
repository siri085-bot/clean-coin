"""
Clean Coin - Incentivised Waste Disposal System
Full-Stack Web Application using Flask, MySQL, and Bootstrap
"""

from flask import Flask, render_template, request, session, redirect, url_for, jsonify
from flask_mysqldb import MySQL
from datetime import datetime, timedelta
import random
from functools import wraps
import traceback
import sys
import MySQLdb.cursors
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#email sending configaration
def send_email(recipient_email, subject, body):
    sender_email = "bodlasaisahasra@gmail.com"
    sender_password = "Zerbtrqjaucddcjz"
    try:
        print(f"\n📧 Sending email to {recipient_email} with subject '{subject}'")
        print(f"🔑 Using sender: {sender_email}")
        
        # Create the email
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))
        
        # Connect to Gmail SMTP server
        print("📌 Connecting to Gmail SMTP server...")
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        print("   ✅ Connected to smtp.gmail.com:465")
        
        # Login to the email account
        print("📌 Logging in to email account...")
        server.login(sender_email, sender_password)
        print("   ✅ Login successful!")
        
        # Send the email
        server.send_message(msg)
        print(f"✅ Email sent successfully to {recipient_email}")
        
        server.quit()   
        return True
    except smtplib.SMTPAuthenticationError:
        print("\n❌ Authentication failed! Check email and password.")
        return False    
    except Exception as e:
        print(f"\n❌ Failed to send email: {e}")
        return False  

def send_otp(contact):
    """Send OTP to email or mobile (email in this case)"""
    otp = generate_otp()
    otp_store[contact] = {
        'otp': otp,
        'created_at': datetime.now(),
        'attempts': 0
    }
    
    subject = "🌱 Clean Coin - Your OTP Code"
    body = f"Hello!\n\nYour OTP code for Clean Coin login is: {otp}\n\nThis code is valid for 10 minutes.\n\nThank you for using Clean Coin!"
    
    email_sent = send_email(contact, subject, body)
    
    if email_sent:
        print(f"OTP sent to {contact}: {otp}")
    else:
        print(f"Failed to send OTP to {contact}")
    
    return email_sent, otp  





# ============================================
# Flask App Initialization
# ============================================

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'clean-coin-secret-key-2026-secure')

# MySQL Configuration from environment variables
app.config['MYSQL_HOST'] = os.getenv('MYSQL_HOST', 'localhost')
app.config['MYSQL_USER'] = os.getenv('MYSQL_USER', 'root')
app.config['MYSQL_PASSWORD'] = os.getenv('MYSQL_PASSWORD', 'root')
app.config['MYSQL_DB'] = os.getenv('MYSQL_DB', 'clean_coin')
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

mysql = MySQL(app)

# Add enumerate to Jinja2 globals (for use in templates)
app.jinja_env.globals.update(enumerate=enumerate)

# Enable detailed logging
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

# ============================================
# Waste Points Configuration
# ============================================

WASTE_POINTS = {
    'Wet Waste': 5,
    'Dry Waste': 8,
    'Glass and Plastic Waste': 10,
    'E-Waste': 15
}

REWARD_TIERS = {
    'bronze': {'credits_earned': 100, 'name': 'Discount Coupon (10% OFF)', 'description': '$5 Discount'},
    'silver': {'credits_earned': 250, 'name': 'Gift Card', 'description': '$15 Gift Card'},
    'gold': {'credits_earned': 500, 'name': 'Premium Reward', 'description': '$50 Premium Gift Card'}
}

# OTP Storage
otp_store = {}

# ============================================
# Helper Functions
# ============================================

def generate_otp():
    """Generate a 6-digit OTP"""
    return str(random.randint(100000, 999999))

def send_otp(contact):
    """Send OTP to email or mobile (email in this case)"""
    otp = generate_otp()
    otp_store[contact] = {
        'otp': otp,
        'created_at': datetime.now(),
        'attempts': 0
    }
    
    subject = "🌱 Clean Coin - Your OTP Code"
    body = f"Hello!\n\nYour OTP code for Clean Coin login is: {otp}\n\nThis code is valid for 10 minutes.\n\nThank you for using Clean Coin!"
    
    email_sent = send_email(contact, subject, body)
    
    if email_sent:
        print(f"OTP sent to {contact}: {otp}")
    else:
        print(f"Failed to send OTP to {contact}")
    
    return email_sent, otp


def verify_otp(contact, entered_otp):
    """Verify the entered OTP"""
    if contact not in otp_store:
        return False, "OTP not found. Generate OTP first."
    
    otp_data = otp_store[contact]
    
    # Check if OTP has expired
    if datetime.now() - otp_data['created_at'] > timedelta(minutes=10):
        del otp_store[contact]
        return False, "OTP has expired. Please generate a new OTP."
    
    # Check attempts
    if otp_data['attempts'] >= 3:
        del otp_store[contact]
        return False, "Too many attempts. Please generate a new OTP."
    
    if otp_data['otp'] == entered_otp:
        del otp_store[contact]
        return True, "OTP verified successfully!"
    else:
        otp_data['attempts'] += 1
        remaining = 3 - otp_data['attempts']
        return False, f"Invalid OTP. {remaining} attempts remaining."

def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def get_user_info(user_id):
    """Get user information from database"""
    try:
        cursor = mysql.connection.cursor()
        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()
        cursor.close()
        return user
    except Exception as e:
        print(f"Error getting user info: {e}")
        return None

# ============================================
# Routes
# ============================================

# 1. HOME & LOGIN
# ============================================

@app.route('/')
def index():
    """Redirect to login"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page with OTP verification"""
    if request.method == 'GET':
        return render_template('login.html')
    
    try:
        # Get form data
        action = request.form.get('action', '').strip()
        contact = request.form.get('contact', '').strip()
        
        logger.info(f"[LOGIN POST] Action: {action} | Contact: {contact} | Form Data: {request.form}")
        print(f"\n{'='*70}")
        print(f"[LOGIN POST] Action: '{action}' | Contact: '{contact}'")
        print(f"[LOGIN POST] All form data: {dict(request.form)}")
        print(f"{'='*70}")
        
        # Validate contact
        if not contact:
            error_msg = 'Please enter email or mobile number.'
            logger.warning(f"[LOGIN] No contact provided")
            return render_template('login.html', error=error_msg), 400
        
        # GENERATE OTP
        if action == 'generate_otp':
            logger.info(f"[LOGIN] Generating OTP for contact: {contact}")
            print(f"[ACTION] GENERATE_OTP triggered for: {contact}")
            
            try:
                # Check MySQL connection
                cursor = mysql.connection.cursor()
                cursor.execute("SELECT id FROM users WHERE email = %s OR mobile = %s", (contact, contact))
                user = cursor.fetchone()
                cursor.close()
                
                if not user:
                    error_msg = 'User not found. Please register first.'
                    logger.warning(f"[LOGIN] User not found: {contact}")
                    print(f"⚠️ User not found: {contact}")
                    return render_template('login.html', error=error_msg, contact=contact), 404
                
                email_sent, otp = send_otp(contact)
                logger.info(f"[LOGIN] OTP generated for {contact}: {otp}")
                success_msg = f'✅ OTP sent to {contact}. Check your email for the code!'
                print(f"✅ OTP generated and sent to {contact}")
                
                return render_template('login.html', 
                                     contact=contact, 
                                     success=success_msg,
                                     show_otp_input=True), 200
            
            except MySQLdb.Error as e:
                error_msg = f'Database connection error: {str(e)}'
                logger.error(f"[LOGIN] MySQL Error: {e}")
                print(f"❌ MySQL Error: {e}")
                return render_template('login.html', error=error_msg), 500
            
            except Exception as e:
                error_msg = f'Server error during OTP generation: {str(e)}'
                logger.error(f"[LOGIN] Generate OTP Error: {e}\n{traceback.format_exc()}")
                print(f"❌ Generate OTP Error: {e}")
                return render_template('login.html', error=error_msg), 500
        
        # VERIFY OTP
        elif action == 'verify_otp':
            otp_entered = request.form.get('otp', '').strip()
            logger.info(f"[LOGIN] Verifying OTP for contact: {contact}, OTP: {otp_entered}")
            print(f"[ACTION] VERIFY_OTP triggered for: {contact}")
            
            if not otp_entered:
                error_msg = 'Please enter OTP.'
                logger.warning(f"[LOGIN] No OTP provided")
                return render_template('login.html', error=error_msg, contact=contact, show_otp_input=True), 400
            
            success, message = verify_otp(contact, otp_entered)
            logger.info(f"[LOGIN] OTP verification result: {success} - {message}")
            print(f"OTP Verification: {message}")
            
            if success:
                try:
                    cursor = mysql.connection.cursor()
                    cursor.execute("SELECT id, full_name FROM users WHERE email = %s OR mobile = %s", (contact, contact))
                    user = cursor.fetchone()
                    cursor.close()
                    
                    if user:
                        session['user_id'] = user['id'] if isinstance(user, dict) else user[0]
                        session['user_name'] = user['full_name'] if isinstance(user, dict) else user[1]
                        logger.info(f"[LOGIN] User logged in: {user}")
                        print(f"✅ User logged in successfully: {session['user_name']}")
                        return redirect(url_for('dashboard'))
                    else:
                        error_msg = 'User not found after OTP verification.'
                        logger.error(f"[LOGIN] User not found in database")
                        return render_template('login.html', error=error_msg, contact=contact, show_otp_input=True), 404
                
                except Exception as e:
                    error_msg = f'Database error during login: {str(e)}'
                    logger.error(f"[LOGIN] Verify OTP Database Error: {e}\n{traceback.format_exc()}")
                    print(f"❌ Verify OTP Error: {e}")
                    return render_template('login.html', error=error_msg, contact=contact, show_otp_input=True), 500
            else:
                logger.warning(f"[LOGIN] OTP verification failed: {message}")
                return render_template('login.html', error=message, contact=contact, show_otp_input=True), 401
        
        else:
            error_msg = f'Invalid action: "{action}". Expected "generate_otp" or "verify_otp".'
            logger.warning(f"[LOGIN] Invalid action: {action}")
            print(f"⚠️ Invalid action: {action}")
            return render_template('login.html', error=error_msg), 400
    
    except Exception as e:
        error_msg = f'Server error: {str(e)}'
        logger.error(f"[LOGIN] Main Error: {e}\n{traceback.format_exc()}")
        print(f"❌ Main Login Error: {e}")
        return render_template('login.html', error=error_msg), 500

# 2. REGISTRATION
# ============================================

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'GET':
        return render_template('register.html')
    
    try:
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        mobile = request.form.get('mobile', '').strip()
        
        # Validation
        if not all([name, email, mobile]):
            return render_template('register.html', error='All fields are required.'), 400
        
        if len(mobile) != 10 or not mobile.isdigit():
            return render_template('register.html', error='Mobile number must be 10 digits.'), 400
        
        if '@' not in email or '.' not in email:
            return render_template('register.html', error='Invalid email format.'), 400
        
        cursor = mysql.connection.cursor()
        
        # Check duplicate
        cursor.execute("SELECT id FROM users WHERE email = %s OR mobile = %s", (email, mobile))
        if cursor.fetchone():
            cursor.close()
            return render_template('register.html', error='Email or mobile already registered.'), 409
        
        # Insert new user
        cursor.execute("""
            INSERT INTO users (full_name, email, mobile, total_credits, is_verified, created_at)
            VALUES (%s, %s, %s, 0, FALSE, NOW())
        """, (name, email, mobile))
        
        mysql.connection.commit()
        cursor.close()
        
        print(f"New user registered: {name} ({email})")
        return render_template('register.html', success='Registration successful! You can now login.'), 201
    
    except Exception as e:
        print(f"Registration Error: {e}")
        return render_template('register.html', error=f'Error: {str(e)}'), 500

# 3. WASTE DISPOSAL
# ============================================

@app.route('/dispose', methods=['GET', 'POST'])
@login_required
def dispose_waste():
    """Waste disposal page"""
    user_id = session.get('user_id')
    user = get_user_info(user_id)
    
    if request.method == 'GET':
        return render_template('dispose.html', user=user, waste_points=WASTE_POINTS)
    
    try:
        weight = float(request.form.get('weight', 0))
        waste_type = request.form.get('waste_type', '').strip()
        
        # Validation
        if weight <= 0:
            return render_template('dispose.html', error='Weight must be greater than 0.', user=user, waste_points=WASTE_POINTS), 400
        
        if waste_type not in WASTE_POINTS:
            return render_template('dispose.html', error='Invalid waste type.', user=user, waste_points=WASTE_POINTS), 400
        
        # Calculate points
        points = int(weight * WASTE_POINTS[waste_type])
        
        cursor = mysql.connection.cursor()
        
        # Insert waste record
        cursor.execute("""
            INSERT INTO waste_records (user_id, waste_type, weight_kg, credits_earned, disposed_at)
            VALUES (%s, %s, %s, %s, NOW())
        """, (user_id, waste_type, weight, points))
        
        # Update user credits
        cursor.execute("UPDATE users SET total_credits = total_credits + %s WHERE id = %s", (points, user_id))
        
        mysql.connection.commit()
        cursor.close()
        
        # Refresh user data
        user = get_user_info(user_id)
        
        return render_template('dispose.html', 
                             success=f'Waste disposed successfully! You earned {points} credits!',
                             user=user,
                             waste_points=WASTE_POINTS), 200
    
    except Exception as e:
        print(f"Dispose Error: {e}")
        return render_template('dispose.html', error=f'Error: {str(e)}', user=user, waste_points=WASTE_POINTS), 500

# 4. DASHBOARD
# ============================================

@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    user_id = session.get('user_id')
    
    try:
        cursor = mysql.connection.cursor()
        
        # Get user
        cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        user = cursor.fetchone()
        
        # Get waste history
        cursor.execute("""
            SELECT * FROM waste_records 
            WHERE user_id = %s 
            ORDER BY disposed_at DESC 
            LIMIT 10
        """, (user_id,))
        waste_history = cursor.fetchall()
        
        # Get stats
        cursor.execute("""
            SELECT 
                COUNT(*) as disposal_count,
                SUM(weight_kg) as total_weight,
                SUM(credits_earned) as total_points
            FROM waste_records
            WHERE user_id = %s
        """, (user_id,))
        stats = cursor.fetchone()
        
        # Get redemptions
        cursor.execute("""
            SELECT * FROM rewards
            WHERE user_id = %s
            ORDER BY redeemed_at DESC
        """, (user_id,))
        redemptions = cursor.fetchall()
        
        # Get leaderboard
        cursor.execute("""
            SELECT id, full_name, total_credits, 
                   (SELECT COUNT(*) FROM waste_records WHERE user_id = users.id) as disposals,
                   (SELECT SUM(weight_kg) FROM waste_records WHERE user_id = users.id) as total_weight
            FROM users
            ORDER BY total_credits DESC
            LIMIT 10
        """)
        leaderboard = cursor.fetchall()
        
        cursor.close()
        
        dashboard_data = {
            'user': user,
            'stats': {
                'disposal_count': stats['disposal_count'] or 0,
                'total_weight': round(stats['total_weight'] or 0, 2),
                'total_points': stats['total_points'] or 0
            },
            'waste_history': waste_history,
            'redemptions': redemptions,
            'leaderboard': leaderboard,
            'reward_tiers': REWARD_TIERS
        }
        
        return render_template('dashboard.html', data=dashboard_data)
    
    except Exception as e:
        print(f"Dashboard Error: {e}")
        return render_template('dashboard.html', error=f'Error: {str(e)}'), 500

# 5. REDEEM REWARDS
# ============================================

@app.route('/redeem', methods=['GET', 'POST'])
@login_required
def redeem():
    """Redeem rewards"""
    user_id = session.get('user_id')
    user = get_user_info(user_id)
    
    if request.method == 'POST':
        try:
            reward_type = request.form.get('reward_type', '').strip()
            
            if reward_type not in REWARD_TIERS:
                return render_template('redeem.html', error='Invalid reward type.', user=user, reward_tiers=REWARD_TIERS), 400
            
            credits_needed = REWARD_TIERS[reward_type]['credits_earned']
            current_credits = user['total_credits'] if isinstance(user, dict) else user[6]
            
            if current_credits < credits_needed:
                return render_template('redeem.html',
                                     error=f'Insufficient credits. Need {credits_needed}, you have {current_credits}.',
                                     user=user,
                                     reward_tiers=REWARD_TIERS), 402
            
            cursor = mysql.connection.cursor()
            
            # Insert redemption
            cursor.execute("""
                INSERT INTO rewards (user_id, reward_name, credits_used, redeemed_at)
                VALUES (%s, %s, %s, NOW())
            """, (user_id, REWARD_TIERS[reward_type]['name'], credits_needed))
            
            # Deduct credits
            cursor.execute("UPDATE users SET total_credits = total_credits - %s WHERE id = %s", (credits_needed, user_id))
            
            mysql.connection.commit()
            cursor.close()
            
            # Refresh user
            user = get_user_info(user_id)
            
            return render_template('redeem.html',
                                 success=f'Reward redeemed successfully! Check your email for details.',
                                 user=user,
                                 reward_tiers=REWARD_TIERS), 200
        
        except Exception as e:
            print(f"Redeem Error: {e}")
            return render_template('redeem.html', error=f'Error: {str(e)}', user=user, reward_tiers=REWARD_TIERS), 500
    
    return render_template('redeem.html', user=user, reward_tiers=REWARD_TIERS)

# 6. ADMIN PANEL
# ============================================

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    """Admin panel"""
    if request.method == 'GET':
        return render_template('admin.html')
    
    password = request.form.get('password', '').strip()
    
    if password != 'admin123':
        return render_template('admin.html', error='Invalid admin password.'), 401
    
    try:
        cursor = mysql.connection.cursor()
        
        # Get stats
        cursor.execute("SELECT COUNT(*) FROM users")
        total_users = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM waste_records")
        total_disposals = cursor.fetchone()[0]
        
        cursor.execute("SELECT SUM(weight_kg) FROM waste_records")
        total_weight = cursor.fetchone()[0] or 0
        
        cursor.execute("SELECT SUM(total_credits) FROM users")
        total_credits = cursor.fetchone()[0] or 0
        
        # Get all records
        cursor.execute("""
            SELECT wr.*, u.full_name, u.email 
            FROM waste_records wr
            JOIN users u ON wr.user_id = u.id
            ORDER BY wr.disposed_at DESC
        """)
        all_records = cursor.fetchall()
        
        cursor.close()
        
        admin_data = {
            'total_users': total_users,
            'total_disposals': total_disposals,
            'total_weight': round(total_weight, 2),
            'total_credits': total_credits,
            'all_records': all_records
        }
        
        return render_template('admin.html', admin_data=admin_data, authenticated=True)
    
    except Exception as e:
        print(f"Admin Error: {e}")
        return render_template('admin.html', error=f'Error: {str(e)}'), 500

# 7. LOGOUT
# ============================================

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('login'))

# ============================================
# Error Handlers
# ============================================

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    return render_template('500.html'), 500

# ============================================
# Create Database Tables
# ============================================

def init_database():
    """Create tables if they don't exist"""
    try:
        print(f"\n{'='*70}")
        print("🔧 Initializing Database...")
        print(f"{'='*70}")
        
        cursor = mysql.connection.cursor()
        
        # Users table
        print("Creating users table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                full_name VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE,
                mobile VARCHAR(15) UNIQUE,
                otp_code VARCHAR(10),
                is_verified BOOLEAN DEFAULT FALSE,
                total_credits INT DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        print("✅ Users table ready")
        
        # Waste records table
        print("Creating waste_records table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS waste_records (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                waste_type ENUM('Wet Waste', 'Dry Waste', 'Glass and Plastic Waste', 'E-Waste') NOT NULL,
                weight_kg DECIMAL(10,2) NOT NULL,
                credits_earned INT NOT NULL,
                disposed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        print("✅ Waste records table ready")
        
        # Rewards table
        print("Creating rewards table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rewards (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                reward_name VARCHAR(100) NOT NULL,
                credits_used INT NOT NULL,
                coupon_code VARCHAR(50),
                redeemed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        print("✅ Rewards table ready")
        
        # Daily rewards table
        print("Creating daily_rewards table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS daily_rewards (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                reward_points INT DEFAULT 10,
                reward_date DATE NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        print("✅ Daily rewards table ready")
        
        # Bin actions table
        print("Creating bin_actions table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS bin_actions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                waste_type VARCHAR(50) NOT NULL,
                lid_status VARCHAR(20) DEFAULT 'Opened',
                box_number INT NOT NULL,
                action_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        print("✅ Bin actions table ready")
        
        # Admin table
        print("Creating admin table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS admin (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                password VARCHAR(100) NOT NULL
            )
        """)
        # Insert default admin if not exists
        cursor.execute("SELECT COUNT(*) FROM admin WHERE username = 'admin'")
        if cursor.fetchone()[0] == 0:
            cursor.execute("INSERT INTO admin (username, password) VALUES ('admin', 'admin123')")
        print("✅ Admin table ready")
        
        mysql.connection.commit()
        cursor.close()
        
        print(f"{'='*70}")
        print("✅ Database tables initialized successfully!")
        print(f"{'='*70}\n")
        return True
        
    except MySQLdb.Error as e:
        print(f"\n❌ MySQL Database Error: {e}")
        print(f"   Make sure MySQL is running and database 'clean_coin' exists")
        print(f"   Try running: mysql -u root -p")
        logger.error(f"Database init - MySQL Error: {e}")
        return False
        
    except Exception as e:
        print(f"\n❌ Database init error: {e}")
        logger.error(f"Database init error: {e}\n{traceback.format_exc()}")
        return False

# ============================================
# Run Application
# ============================================

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🌱 Clean Coin - Waste Disposal System")
    print("="*70)
    print("📋 Checking Database Connection...")
    print("="*70)
    
    # Try to connect and initialize
    try:
        with app.app_context():
            # Initialize DB
            init_database()
    except Exception as e:
        print(f"\n❌ ERROR: Cannot connect to database!")
        print(f"   Error: {e}")
        print(f"\n📌 TROUBLESHOOTING:")
        print(f"   1. Make sure MySQL is running")
        print(f"   2. Create database: mysql -u root -p")
        print(f"      > CREATE DATABASE clean_coin;")
        print(f"   3. Check credentials in app_new.py lines 22-25")
        print("="*70 + "\n")
        sys.exit(1)
    
    print("\n" + "="*70)
    print("🚀 Starting Flask Application...")
    print("="*70)
    print("📍 Access: http://localhost:5000")
    print("🔑 Admin: admin123")
    print("🌐 Debug Mode: ON")
    print("="*70 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=True)
