#!/usr/bin/env python
"""
Fix Database Schema for Clean Coin
Drops old tables and recreates them with correct schema
"""

import MySQLdb
import sys

# Database Configuration
DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = 'root'
DB_NAME = 'clean_coin'

def fix_database():
    """Drop and recreate tables with correct schema"""
    try:
        print("\n" + "="*70)
        print("🔧 Fixing Database Schema for Clean Coin")
        print("="*70)
        
        # Connect to database
        print(f"\n📌 Connecting to database '{DB_NAME}'...")
        conn = MySQLdb.connect(
            host=DB_HOST,
            user=DB_USER,
            passwd=DB_PASSWORD,
            db=DB_NAME
        )
        cursor = conn.cursor()
        
        # Drop existing tables
        print("\n📌 Dropping old tables (if they exist)...")
        
        try:
            cursor.execute("DROP TABLE IF EXISTS redemptions")
            print("   ✅ Dropped redemptions table")
        except:
            pass
        
        try:
            cursor.execute("DROP TABLE IF EXISTS waste_records")
            print("   ✅ Dropped waste_records table")
        except:
            pass
        
        try:
            cursor.execute("DROP TABLE IF EXISTS users")
            print("   ✅ Dropped users table")
        except:
            pass
        
        conn.commit()
        
        # Create new tables with correct schema
        print("\n📌 Creating tables with correct schema...")
        
        # Users table
        print("   - Creating users table...")
        cursor.execute("""
            CREATE TABLE users (
                id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                mobile VARCHAR(10) UNIQUE NOT NULL,
                credits INT DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        print("      ✅ users (id, name, email, mobile, credits, created_at)")
        
        # Waste records table
        print("   - Creating waste_records table...")
        cursor.execute("""
            CREATE TABLE waste_records (
                id INT PRIMARY KEY AUTO_INCREMENT,
                user_id INT NOT NULL,
                waste_type VARCHAR(50) NOT NULL,
                weight DECIMAL(8, 2) NOT NULL,
                points INT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
        print("      ✅ waste_records (id, user_id, waste_type, weight, points, created_at)")
        
        # Redemptions table
        print("   - Creating redemptions table...")
        cursor.execute("""
            CREATE TABLE redemptions (
                id INT PRIMARY KEY AUTO_INCREMENT,
                user_id INT NOT NULL,
                reward_type VARCHAR(50) NOT NULL,
                points_used INT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
        print("      ✅ redemptions (id, user_id, reward_type, points_used, created_at)")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print(f"\n{'='*70}")
        print("✅ Database schema fixed successfully!")
        print("="*70)
        print("\n✅ You can now run: python app.py")
        print("\n")
        
        return True
        
    except MySQLdb.Error as e:
        print(f"\n❌ MySQL Error: {e}")
        if "Unknown database" in str(e):
            print(f"   → Database '{DB_NAME}' doesn't exist")
            print(f"   → Create it with: python setup_database.py")
        return False
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = fix_database()
    sys.exit(0 if success else 1)
