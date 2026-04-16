"""
WSGI configuration for PythonAnywhere deployment
This file is required by PythonAnywhere to run your Flask application
"""

import sys
import os

# Add your project directory to the Python path
project_home = '/home/saisahasra/clean-coin'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variables for database connection
# IMPORTANT: Update MYSQL_PASSWORD with the password you set in PythonAnywhere Databases tab
os.environ['MYSQL_HOST'] = 'saisahasra.mysql.pythonanywhere-services.com'
os.environ['MYSQL_USER'] = 'saisahasra'
os.environ['MYSQL_PASSWORD'] = 'YOUR_DATABASE_PASSWORD_HERE'  # <-- REPLACE THIS!
os.environ['MYSQL_DB'] = 'saisahasra$clean_coin'
os.environ['SECRET_KEY'] = 'clean-coin-secure-secret-key-2026'
os.environ['FLASK_ENV'] = 'production'

# Load .env file if it exists
from pathlib import Path
env_file = Path(project_home) / '.env'
if env_file.exists():
    from dotenv import load_dotenv
    load_dotenv(env_file)

# Import the Flask application
from app import app as application
