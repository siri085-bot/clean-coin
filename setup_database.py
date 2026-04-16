#!/usr/bin/env python
"""
Database Setup Script for Clean Coin
This script helps create the MySQL database and tables
"""

import MySQLdb
import sys

# Database Configuration
DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = 'root'
DB_NAME = 'clean_coin'

def create_database():
    """Create the clean_coin database"""
    try:
        print("\n" + "="*70)
        print("🔧 Database Setup for Clean Coin")
        print("="*70)
        
        # Connect without specifying a database
        print(f"\n📌 Connecting to MySQL at {DB_HOST}...")
        conn = MySQLdb.connect(
            host=DB_HOST,
            user=DB_USER,
            passwd=DB_PASSWORD
        )
        cursor = conn.cursor()
        
        # Check if database exists
        print(f"📌 Checking if database '{DB_NAME}' exists...")
        cursor.execute(f"SHOW DATABASES LIKE '{DB_NAME}'")
        if cursor.fetchone():
            print(f"✅ Database '{DB_NAME}' already exists!")
        else:
            print(f"📌 Creating database '{DB_NAME}'...")
            cursor.execute(f"CREATE DATABASE {DB_NAME}")
            conn.commit()
            print(f"✅ Database '{DB_NAME}' created successfully!")
        
        cursor.close()
        conn.close()
        
        # Now connect to the database and create tables
        print(f"\n📌 Connecting to database '{DB_NAME}'...")
        conn = MySQLdb.connect(
            host=DB_HOST,
            user=DB_USER,
            passwd=DB_PASSWORD,
            db=DB_NAME
        )
        cursor = conn.cursor()
        
        # Create tables
        print(f"\n📌 Creating tables...")
        
        # Users table
        print("   - Creating users table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                mobile VARCHAR(10) UNIQUE NOT NULL,
                credits INT DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Waste records table
        print("   - Creating waste_records table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS waste_records (
                id INT PRIMARY KEY AUTO_INCREMENT,
                user_id INT NOT NULL,
                waste_type VARCHAR(50) NOT NULL,
                weight DECIMAL(8, 2) NOT NULL,
                points INT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
        
        # Redemptions table
        print("   - Creating redemptions table...")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS redemptions (
                id INT PRIMARY KEY AUTO_INCREMENT,
                user_id INT NOT NULL,
                reward_type VARCHAR(50) NOT NULL,
                points_used INT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print(f"\n{'='*70}")
        print(f"✅ Database setup completed successfully!")
        print(f"{'='*70}")
        print(f"\n✅ You can now run: python app_new.py")
        print(f"\n")
        
        return True
        
    except MySQLdb.Error as e:
        print(f"\n❌ MySQL Error: {e.args[1]}")
        if e.args[0] == 1045:
            print(f"   → Wrong username or password")
        elif e.args[0] == 2003:
            print(f"   → Cannot connect to MySQL server. Is MySQL running?")
        return False
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False

if __name__ == '__main__':
    success = create_database()
    sys.exit(0 if success else 1)
