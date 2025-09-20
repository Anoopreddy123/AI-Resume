#!/usr/bin/env python3
"""
Setup script for Resume Builder
"""

import os
from pathlib import Path

def create_directories():
    """Create necessary directories"""
    directories = ['output']
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")

def check_api_config():
    """Check if API configuration is set up"""
    try:
        from api_config import GEMINI_API_KEY
        if GEMINI_API_KEY == "your_gemini_api_key_here":
            print("⚠️  API key not configured in api_config.py")
            print("   Please edit api_config.py and add your Gemini API key")
            return False
        else:
            print("✅ API key configured in api_config.py")
            return True
    except ImportError:
        print("❌ api_config.py not found")
        return False

def check_resume_template():
    """Check if resume template exists"""
    if Path("resume_template.tex").exists():
        print("✅ Resume template found")
        return True
    else:
        print("❌ resume_template.tex not found")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import google.generativeai
        print("✅ google-generativeai package installed")
        return True
    except ImportError:
        print("❌ google-generativeai package not installed")
        print("   Run: pip install -r requirements.txt")
        return False

def main():
    """Main setup function"""
    print("🚀 Resume Builder Setup")
    print("=" * 30)
    
    # Create directories
    create_directories()
    print()
    
    # Check dependencies
    deps_ok = check_dependencies()
    print()
    
    # Check resume template
    template_ok = check_resume_template()
    print()
    
    # Check API configuration
    api_ok = check_api_config()
    print()
    
    # Summary
    print("📋 Setup Summary:")
    print("-" * 20)
    
    if deps_ok and template_ok and api_ok:
        print("🎉 Setup complete! You're ready to use the Resume Builder")
        print("\nNext steps:")
        print("1. Run: python resume_builder.py")
        print("2. Or run: python example_usage.py")
    else:
        print("⚠️  Setup incomplete. Please address the issues above.")
        
        if not deps_ok:
            print("\nTo install dependencies:")
            print("pip install -r requirements.txt")
            
        if not api_ok:
            print("\nTo configure API key:")
            print("1. Edit api_config.py")
            print("2. Replace 'your_gemini_api_key_here' with your actual API key")
            print("3. Get your API key from: https://makersuite.google.com/app/apikey")

if __name__ == "__main__":
    main()
