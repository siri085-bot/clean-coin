-- Clean Coin Database Setup Script
-- Run this in PythonAnywhere MySQL Web Interface
-- After creating database: saisahasra$clean_coin

-- Create users table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    mobile VARCHAR(10) UNIQUE NOT NULL,
    otp_code VARCHAR(6),
    is_verified BOOLEAN DEFAULT FALSE,
    total_credits INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Create waste_records table
CREATE TABLE IF NOT EXISTS waste_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    waste_type ENUM('plastic', 'metal', 'paper', 'organic') NOT NULL,
    weight_kg DECIMAL(10, 2) NOT NULL,
    credits_earned INT NOT NULL,
    disposed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Create rewards table
CREATE TABLE IF NOT EXISTS rewards (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    reward_name VARCHAR(100) NOT NULL,
    credits_used INT NOT NULL,
    coupon_code VARCHAR(50),
    redeemed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Create daily_rewards table
CREATE TABLE IF NOT EXISTS daily_rewards (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    reward_points INT DEFAULT 0,
    reward_date DATE NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Create bin_actions table
CREATE TABLE IF NOT EXISTS bin_actions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    bin_id INT NOT NULL,
    action VARCHAR(50) NOT NULL,
    action_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Create admin table
CREATE TABLE IF NOT EXISTS admin (
    id INT PRIMARY KEY,
    total_users INT DEFAULT 0,
    total_waste DECIMAL(10, 2) DEFAULT 0,
    total_credits_distributed INT DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Insert default admin record
INSERT IGNORE INTO admin (id, total_users, total_waste, total_credits_distributed)
VALUES (1, 0, 0, 0);

-- Create indexes for better performance
CREATE INDEX idx_user_email ON users(email);
CREATE INDEX idx_user_mobile ON users(mobile);
CREATE INDEX idx_waste_user ON waste_records(user_id);
CREATE INDEX idx_waste_type ON waste_records(waste_type);
CREATE INDEX idx_rewards_user ON rewards(user_id);
CREATE INDEX idx_daily_rewards_user ON daily_rewards(user_id);

-- Verify all tables created
SHOW TABLES;

-- Check users table structure
DESCRIBE users;

-- Success message
SELECT 'Database setup complete!' as status;
