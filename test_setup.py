#!/usr/bin/env python
"""
Diagnostic Script for Clean Coin
Tests MySQL connection and database setup
"""

import sys
import os

print("\n" + "="*70)
print("🔍 Clean Coin - Diagnostic Test")
print("="*70)

# Test 1: Check Python packages
print("\n📦 Checking Python packages...")
required_packages = {
    'flask': 'Flask',
    'flask_mysqldb': 'Flask-MySQLdb',
    'MySQLdb': 'MySQLdb'
}

all_packages_ok = True
for package, display_name in required_packages.items():
    try:
        __import__(package)
        print(f"   ✅ {display_name}")
    except ImportError:
        print(f"   ❌ {display_name} - NOT INSTALLED")
        all_packages_ok = False

if not all_packages_ok:
    print("\n⚠️  Missing packages! Install with:")
    print("   pip install Flask Flask-MySQLdb")
    sys.exit(1)

# Test 2: Check MySQL connection
print("\n🗄️  Testing MySQL Connection...")
try:
    import MySQLdb
    conn = MySQLdb.connect(
        host='localhost',
        user='root',
        passwd='root'
    )
    print("   ✅ MySQL Connection OK")
    conn.close()
except MySQLdb.Error as e:
    print(f"   ❌ MySQL Connection Failed: {e}")
    print("\n💡 Make sure MySQL is running:")
    print("   - Windows: Start MySQL from Services")
    print("   - Check username/password in app_new.py (lines 22-25)")
    sys.exit(1)

# Test 3: Check database
print("\n💾 Checking Database...")
try:
    import MySQLdb
    conn = MySQLdb.connect(
        host='localhost',
        user='root',
        passwd='root',
        db='clean_coin'
    )
    cursor = conn.cursor()
    
    # Check tables
    cursor.execute("SHOW TABLES")
    tables = [t[0] for t in cursor.fetchall()]
    
    required_tables = ['users', 'waste_records', 'redemptions']
    for table in required_tables:
        if table in tables:
            print(f"   ✅ Table '{table}' exists")
        else:
            print(f"   ⚠️  Table '{table}' missing (will be created on app start)")
    
    cursor.close()
    conn.close()
    
except MySQLdb.Error as e:
    if "Unknown database" in str(e):
        print(f"   ⚠️  Database 'clean_coin' not found")
        print(f"\n💡 Create it with:")
        print(f"   python setup_database.py")
    else:
        print(f"   ❌ Error: {e}")
    sys.exit(1)

# Test 4: Check Flask templates
print("\n📄 Checking Templates...")
template_files = ['login.html', 'register.html', 'dashboard.html', 'dispose.html', 
                  'redeem.html', 'admin.html', 'base.html', '404.html', '500.html']

templates_path = 'templates'
all_templates_ok = True
for template in template_files:
    template_path = os.path.join(templates_path, template)
    if os.path.exists(template_path):
        print(f"   ✅ {template}")
    else:
        print(f"   ❌ {template} - NOT FOUND")
        all_templates_ok = False

if not all_templates_ok:
    print(f"\n⚠️  Some templates are missing!")

# Test 5: Check static files
print("\n🎨 Checking Static Files...")
static_files = [
    'css/style.css',
    'js/script.js'
]

for file in static_files:
    file_path = os.path.join('static', file)
    if os.path.exists(file_path):
        print(f"   ✅ {file}")
    else:
        print(f"   ⚠️  {file} - NOT FOUND")

# Test 6: Check app files
print("\n📝 Checking Application Files...")
app_files = ['app_new.py', 'setup_database.py']
for file in app_files:
    if os.path.exists(file):
        print(f"   ✅ {file}")
    else:
        print(f"   ❌ {file} - NOT FOUND")

print(f"\n{'='*70}")
print("✅ Diagnostic complete!")
print(f"{'='*70}")
print("\n🚀 Next steps:")
print("   1. Run: python setup_database.py")
print("   2. Then: python app_new.py")
print("   3. Open: http://localhost:5000")
print("\n")
