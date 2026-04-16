#!/usr/bin/env python
"""
Test Email OTP Sending - Clean Coin
Simple script to test if OTP emails are being sent correctly
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random

# Email Configuration (Same as app.py)
sender_email = "bodlasaisahasra@gmail.com"
sender_password = "Sahasra#123"

def generate_otp():
    """Generate a 6-digit OTP"""
    return str(random.randint(100000, 999999))

def test_email_connection():
    """Test if Gmail connection works"""
    print("\n" + "="*70)
    print("🧪 Testing Email Connection to Gmail")
    print("="*70)
    
    print(f"\n📧 Sender Email: {sender_email}")
    print(f"🔑 Password: {'*' * len(sender_password)}")  # Hide password
    
    try:
        print("\n📌 Connecting to Gmail SMTP server...")
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        print("   ✅ Connected to smtp.gmail.com:465")
        
        print("\n📌 Attempting login...")
        server.login(sender_email, sender_password)
        print("   ✅ Login successful!")
        
        server.quit()
        print("\n✅ Gmail connection is working!")
        return True
        
    except smtplib.SMTPAuthenticationError:
        print("\n❌ Authentication failed!")
        print("   → Wrong email or password")
        print("   → Check credentials in app.py line 77-78")
        return False
        
    except smtplib.SMTPException as e:
        print(f"\n❌ SMTP error: {e}")
        return False
        
    except Exception as e:
        print(f"\n❌ Connection error: {e}")
        return False

def test_send_otp_email(recipient_email):
    """Test sending OTP email to a recipient"""
    print("\n" + "="*70)
    print(f"📧 Testing OTP Email Sending to: {recipient_email}")
    print("="*70)
    
    otp = generate_otp()
    print(f"\n🔐 Generated OTP: {otp}")
    
    try:
        print(f"\n📌 Connecting to Gmail SMTP server...")
        server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
        print("   ✅ Connected")
        
        print(f"\n📌 Logging in as {sender_email}...")
        server.login(sender_email, sender_password)
        print("   ✅ Logged in")
        
        print(f"\n📌 Creating email message...")
        # Create email message
        message = MIMEMultipart("alternative")
        message["Subject"] = "🌱 Clean Coin - Your OTP Code [TEST]"
        message["From"] = sender_email
        message["To"] = recipient_email
        
        # Email body
        html = f"""
        <html>
            <body style="font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px;">
                <div style="background-color: white; padding: 30px; border-radius: 10px; max-width: 600px; margin: 0 auto;">
                    <h2 style="color: #27ae60; text-align: center;">🌱 Clean Coin</h2>
                    <p style="font-size: 16px;">Hello,</p>
                    <p style="font-size: 16px;">Your OTP code for Clean Coin login is:</p>
                    
                    <div style="background-color: #27ae60; color: white; padding: 20px; text-align: center; border-radius: 10px; margin: 20px 0;">
                        <h1 style="margin: 0; font-size: 48px; letter-spacing: 5px;">{otp}</h1>
                    </div>
                    
                    <p style="font-size: 14px; color: #666;">
                        ⏰ This OTP is valid for <strong>10 minutes</strong> only.<br>
                        🔐 Do not share this code with anyone.
                    </p>
                    
                    <p style="font-size: 14px; color: #666;">
                        If you didn't request this OTP, please ignore this email.
                    </p>
                    
                    <p style="font-size: 12px; color: #27ae60;">
                        [TEST EMAIL - This is a test of the OTP sending system]
                    </p>
                    
                    <hr style="border: none; border-top: 1px solid #ddd; margin: 30px 0;">
                    
                    <p style="font-size: 12px; color: #999; text-align: center;">
                        Clean Coin - Incentivised Waste Disposal System<br>
                        Making the world greener, one disposal at a time 🌍
                    </p>
                </div>
            </body>
        </html>
        """
        
        message.attach(MIMEText(html, "html"))
        print("   ✅ Email message created")
        
        print(f"\n📌 Sending email to {recipient_email}...")
        server.sendmail(sender_email, recipient_email, message.as_string())
        print("   ✅ Email sent successfully!")
        
        server.quit()
        
        print("\n" + "="*70)
        print("✅ SUCCESS! OTP email was sent!")
        print("="*70)
        print(f"\n📧 Check {recipient_email} for the email")
        print(f"   OTP Code: {otp}")
        print(f"\n💡 Note: Email might take 1-2 minutes to arrive")
        print("   Check spam/junk folder if not in inbox")
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"\n❌ Authentication Error: {e}")
        print("   → Email or password is incorrect")
        print("   → Check: app.py lines 77-78")
        return False
        
    except smtplib.SMTPException as e:
        print(f"\n❌ SMTP Error: {e}")
        return False
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main test function"""
    print("\n" + "="*70)
    print("🌱 Clean Coin - OTP Email Test Script")
    print("="*70)
    
    # Step 1: Test connection
    if not test_email_connection():
        print("\n⚠️  Cannot connect to Gmail. Check your internet and credentials.")
        return
    
    # Step 2: Ask for recipient email
    print("\n" + "="*70)
    recipient = input("\n📧 Enter recipient email address to send test OTP: ").strip()
    
    if not recipient or '@' not in recipient:
        print("\n❌ Invalid email address!")
        return
    
    # Step 3: Send test email
    if test_send_otp_email(recipient):
        print("\n✅ Test completed!")
        print(f"\n📌 Next: Check {recipient} for the OTP email")
    else:
        print("\n❌ Test failed!")
        print("   Check error messages above")

if __name__ == '__main__':
    main()
