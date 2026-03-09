#!/usr/bin/env python3
"""
Movie Magic - Quick Start Script
Run this script to start the Movie Magic application
"""

import subprocess
import sys
import os

from botocore.exceptions import NoCredentialsError

from dynamodb_utils import get_dynamodb_client, missing_credentials_message

def check_requirements():
    """Check if all required packages are installed"""
    print("🔍 Checking requirements...")
    required_packages = [
        'flask',
        'flask_mail',
        'boto3',
        'werkzeug',
        'qrcode',
        'PIL',
        'requests',
        'reportlab'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            if package == 'PIL':
                __import__('PIL')
            else:
                __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {', '.join(missing_packages)}")
        print("\n📦 Installing missing packages...")
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
    else:
        print("✅ All requirements satisfied!")

def check_dynamodb():
    """Check if DynamoDB is accessible and required tables exist."""
    print("\n🔍 Checking DynamoDB connection...")
    try:
        import config

        client = get_dynamodb_client()
        existing_tables = set(client.list_tables().get("TableNames", []))
        required_tables = [
            config.DYNAMODB_USERS_TABLE,
            config.DYNAMODB_BOOKINGS_TABLE,
            config.DYNAMODB_REVIEWS_TABLE,
            config.DYNAMODB_PAYMENTS_TABLE,
            config.DYNAMODB_MOVIES_TABLE,
        ]

        missing_tables = [table for table in required_tables if table not in existing_tables]

        if missing_tables:
            print("⚠️ DynamoDB is reachable, but these tables are missing:")
            print(f"   {', '.join(missing_tables)}")
            return False

        print("✅ DynamoDB is reachable and required tables are available!")
        return True
    except NoCredentialsError:
        print("❌ DynamoDB credential configuration failed")
        print(f"\n⚠️  {missing_credentials_message()}")
        return False
    except Exception as e:
        print(f"❌ DynamoDB connection failed: {e}")
        print("\n⚠️  Please verify AWS credentials, region, and DynamoDB table names in config.py")
        return False

def display_info():
    """Display application information"""
    print("\n" + "="*60)
    print("🎬 Movie Magic - Movie Booking System")
    print("="*60)
    print("\n📋 Features:")
    print("  ✅ User authentication")
    print("  ✅ Movie browsing and booking")
    print("  ✅ UPI payment integration with QR codes")
    print("  ✅ Payment history tracking")
    print("  ✅ Email notifications")
    print("  ✅ User profile dashboard")
    print("  ✅ Dark/Light theme toggle")
    print("\n🌐 Access the application at:")
    print("  👉 http://localhost:5000")
    print("\n💡 Quick Tips:")
    print("  • Create an account to start booking")
    print("  • Configure your UPI ID in app.py (line 280)")
    print("  • Check config.py for email settings")
    print("\n" + "="*60 + "\n")

def start_app():
    """Start the Flask application"""
    print("🚀 Starting Movie Magic...")
    print("   Press Ctrl+C to stop the server\n")
    
    try:
        # Set Flask environment variables
        os.environ['FLASK_APP'] = 'app.py'
        os.environ['FLASK_ENV'] = 'development'
        
        # Run the Flask app
        subprocess.run([sys.executable, 'app.py'])
    except KeyboardInterrupt:
        print("\n\n👋 Movie Magic stopped. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        sys.exit(1)

def main():
    """Main entry point"""
    try:
        # Check requirements
        check_requirements()
        
        # Check DynamoDB
        if not check_dynamodb():
            response = input("\nContinue anyway? (y/n): ")
            if response.lower() != 'y':
                print("👋 Exiting...")
                sys.exit(0)
        
        # Display info
        display_info()
        
        # Wait for user
        input("Press Enter to start the application...")
        
        # Start app
        start_app()
        
    except KeyboardInterrupt:
        print("\n\n👋 Setup cancelled. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
