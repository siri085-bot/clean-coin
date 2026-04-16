#!/bin/bash
# Clean Coin - PythonAnywhere Automated Deployment Script
# Run this in PythonAnywhere Bash Console
# Copy and paste each section one by one

echo "=== Clean Coin Deployment to PythonAnywhere ==="
echo "Starting deployment with username: saisahasra"
echo ""

# STEP 1: Clone your GitHub repository
echo "STEP 1: Cloning your GitHub repository..."
cd /home/saisahasra
git clone https://github.com/siri085/clean-coin.git
cd clean-coin

echo "✅ Repository cloned successfully"
echo ""

# STEP 2: Create Python virtual environment
echo "STEP 2: Creating virtual environment..."
mkvirtualenv --python=/usr/bin/python3.10 clean-coin-env

echo "✅ Virtual environment created"
echo ""

# STEP 3: Activate and install dependencies
echo "STEP 3: Installing dependencies..."
source /home/saisahasra/.virtualenvs/clean-coin-env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pip install gunicorn

echo "✅ All dependencies installed"
echo ""

# STEP 4: Verify installation
echo "STEP 4: Verifying installation..."
python -c "import flask; import flask_mysqldb; print('✅ Flask and Flask-MySQLdb installed correctly')"

echo ""
echo "======================================"
echo "✅ SETUP COMPLETE!"
echo "======================================"
echo ""
echo "NEXT STEPS (do these in PythonAnywhere Web Interface):"
echo "1. Go to Web tab → Add a new web app"
echo "2. Choose Flask, Python 3.10"
echo "3. Source code: /home/saisahasra/clean-coin"
echo "4. WSGI file: Edit and configure with your MySQL details"
echo "5. Virtual env: /home/saisahasra/.virtualenvs/clean-coin-env"
echo "6. Add static files mapping: /static/ → /home/saisahasra/clean-coin/static"
echo "7. Click Reload"
echo ""
