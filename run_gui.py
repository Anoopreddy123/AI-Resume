#!/usr/bin/env python3
"""
Launcher script for Resume Builder GUI
"""

import subprocess
import sys
import os
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import streamlit
        import google.generativeai
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        return False

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True)
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def check_latex():
    """Check if LaTeX is installed"""
    try:
        result = subprocess.run(['pdflatex', '--version'], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print("✅ LaTeX is installed - PDF preview will be available")
            return True
        else:
            print("⚠️  LaTeX not found - PDF preview will not be available")
            return False
    except:
        print("⚠️  LaTeX not found - PDF preview will not be available")
        return False

def launch_gui():
    """Launch the Streamlit GUI"""
    print("🚀 Launching Resume Builder GUI...")
    print("=" * 50)
    print("The app will open in your browser automatically")
    print("If it doesn't open, go to: http://localhost:8501")
    print("=" * 50)
    
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "resume_gui.py",
            "--server.port", "8501",
            "--server.address", "localhost"
        ])
    except KeyboardInterrupt:
        print("\n👋 GUI closed by user")
    except Exception as e:
        print(f"❌ Error launching GUI: {e}")

def main():
    """Main function"""
    print("🤖 Resume Builder GUI Launcher")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not Path("resume_gui.py").exists():
        print("❌ resume_gui.py not found. Please run this from the ResumeAI directory.")
        return
    
    # Check dependencies
    if not check_dependencies():
        print("\n📦 Installing missing dependencies...")
        if not install_dependencies():
            print("❌ Failed to install dependencies. Please install manually:")
            print("pip install -r requirements.txt")
            return
    
    # Check LaTeX
    check_latex()
    
    print("\n🎯 Ready to launch!")
    print("Press Ctrl+C to stop the application")
    print()
    
    # Launch GUI
    launch_gui()

if __name__ == "__main__":
    main()
