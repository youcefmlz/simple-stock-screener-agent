#!/usr/bin/env python3
"""
Stock Screener Agent - Launch Script
Choose between CLI or Web interface
"""

import sys
import subprocess
import os

def main():
    print("🚀 AI Stock Screener Agent")
    print("=" * 40)
    print("1. 🌐 Web Interface (Streamlit)")
    print("2. 💻 CLI Interface")
    print("3. ❌ Exit")
    
    while True:
        choice = input("\nChoose an option (1-3): ").strip()
        
        if choice == "1":
            print("\n🌐 Starting Web Interface...")
            try:
                subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], check=True)
            except subprocess.CalledProcessError as e:
                print(f"Error starting Streamlit: {e}")
                print("Make sure Streamlit is installed: pip install streamlit")
            except KeyboardInterrupt:
                print("\n👋 Web interface stopped.")
            break
            
        elif choice == "2":
            print("\n💻 Starting CLI Interface...")
            try:
                subprocess.run([sys.executable, "main.py"], check=True)
            except subprocess.CalledProcessError as e:
                print(f"Error starting CLI: {e}")
            except KeyboardInterrupt:
                print("\n👋 CLI stopped.")
            break
            
        elif choice == "3":
            print("👋 Goodbye!")
            break
            
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
