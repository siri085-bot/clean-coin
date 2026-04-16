#!/usr/bin/env python
"""
Database Setup Script for Clean Coin - Complete Schema
Creates all tables according to the new schema
"""

import MySQLdb
import sys

# Database Configuration
DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = 'root'
DB_NAME = 'clean_coin'

def setup_database():
    """Create the clean_coin database with complete schema"""
    try:
        print("\n" + "="*70)
        print("🔧 Setting up Clean Coin Database with Complete Schema")
        print("="*70)
        
        # Connect without specifying database
        print(f"\n📌 Connecting to MySQL at {DB_HOST}...")
        conn = MySQLdb.connect(
            host=DB_HOST,
            user=DB_USER,
            passwd=DB_PASSWORD
        )
        cursor = conn.cursor()
        
        # Create database
        print(f"📌 Creating database '{DB_NAME}'...")
        cursor.execute(f"DROP DATABASE IF EXISTS {DB_NAME}")
        cursor.execute(f"CREATE DATABASE {DB_NAME}")
        cursor.execute(f"USE {DB_NAME}")
        conn.commit()
        print(f"✅ Database '{DB_NAME}' created")
        
        # Create users table
        print(f"\n📌 Creating tables...")
        print("   - users table...")
        cursor.execute("""
            CREATE TABLE users (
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
        print("      ✅ users")
        
        # Create waste_records table
        print("   - waste_records table...")
        cursor.execute("""
            CREATE TABLE waste_records (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                waste_type ENUM(
                    'Wet Waste',
                    'Dry Waste',
                    'Glass and Plastic Waste',
                    'E-Waste'
                ) NOT NULL,
                weight_kg DECIMAL(10,2) NOT NULL,
                credits_earned INT NOT NULL,
                disposed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        print("      ✅ waste_records")
        
        # Create rewards table
        print("   - rewards table...")
        cursor.execute("""
            CREATE TABLE rewards (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                reward_name VARCHAR(100) NOT NULL,
                credits_used INT NOT NULL,
                coupon_code VARCHAR(50),
                redeemed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        print("      ✅ rewards")
        
        # Create daily_rewards table
        print("   - daily_rewards table...")
        cursor.execute("""
            CREATE TABLE daily_rewards (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                reward_points INT DEFAULT 10,
                reward_date DATE NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        print("      ✅ daily_rewards")
        
        # Create bin_actions table
        print("   - bin_actions table...")
        cursor.execute("""
            CREATE TABLE bin_actions (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                waste_type VARCHAR(50) NOT NULL,
                lid_status VARCHAR(20) DEFAULT 'Opened',
                box_number INT NOT NULL,
                action_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        """)
        print("      ✅ bin_actions")
        
        # Create admin table
        print("   - admin table...")
        cursor.execute("""
            CREATE TABLE admin (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                password VARCHAR(100) NOT NULL
            )
        """)
        cursor.execute("INSERT INTO admin (username, password) VALUES ('admin', 'admin123')")
        print("      ✅ admin")
        
        conn.commit()
        
        # Show tables
        print(f"\n📌 Created tables:")
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        for table in tables:
            print(f"      • {table[0]}")
        
        cursor.close()
        conn.close()
        
        print(f"\n{'='*70}")
        print(f"✅ Database setup completed successfully!")
        print(f"{'='*70}")
        print(f"\n✅ You can now run: python app.py")
        print(f"\n")
        
        return True
        
    except MySQLdb.Error as e:
        print(f"\n❌ MySQL Error: {e}")
        if e.args[0] == 1045:
            print(f"   → Wrong username or password")
        elif e.args[0] == 2003:
            print(f"   → Cannot connect to MySQL. Is MySQL running?")
        return False
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = setup_database()
    sys.exit(0 if success else 1)
