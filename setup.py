#!/usr/bin/env python3
"""
Setup script for Stock Investment Analyzer
"""

import subprocess
import sys
import os

def setup_virtual_environment():
    """Create and activate virtual environment"""
    venv_path = "venv"
    
    if not os.path.exists(venv_path):
        print("Creating virtual environment...")
        try:
            subprocess.check_call([sys.executable, "-m", "venv", venv_path])
            print("✅ Virtual environment created successfully!")
        except subprocess.CalledProcessError as e:
            print(f"❌ Error creating virtual environment: {e}")
            return False
    else:
        print("✅ Virtual environment already exists")
    
    return True

def install_requirements():
    """Install required packages in virtual environment"""
    print("Installing required packages in virtual environment...")
    venv_python = os.path.join("venv", "bin", "python")
    
    if os.name == 'nt':  # Windows
        venv_python = os.path.join("venv", "Scripts", "python.exe")
    
    try:
        subprocess.check_call([venv_python, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        print("\nTrying to install with --user flag...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "--user", "-r", "requirements.txt"])
            print("✅ Requirements installed with --user flag!")
            return True
        except subprocess.CalledProcessError as e2:
            print(f"❌ Error installing with --user: {e2}")
            return False

def make_executable():
    """Make the main script executable"""
    script_path = "stock_analyzer.py"
    if os.path.exists(script_path):
        os.chmod(script_path, 0o755)
        print(f"✅ Made {script_path} executable")

def run_demo():
    """Run a demo analysis"""
    print("\n" + "="*50)
    print("Running demo analysis with AAPL, GOOGL, MSFT...")
    print("="*50)
    
    try:
        subprocess.run([sys.executable, "stock_analyzer.py", "AAPL", "GOOGL", "MSFT"])
    except KeyboardInterrupt:
        print("\nDemo interrupted by user")
    except Exception as e:
        print(f"Error running demo: {e}")

def run_demo_with_venv():
    """Run a demo analysis using virtual environment"""
    print("\n" + "="*50)
    print("Running demo analysis with AAPL, GOOGL, MSFT...")
    print("="*50)
    
    venv_python = os.path.join("venv", "bin", "python")
    if os.name == 'nt':  # Windows
        venv_python = os.path.join("venv", "Scripts", "python.exe")
    
    try:
        subprocess.run([venv_python, "stock_analyzer.py", "AAPL", "GOOGL", "MSFT"])
    except KeyboardInterrupt:
        print("\nDemo interrupted by user")
    except Exception as e:
        print(f"Error running demo: {e}")

def main():
    """Main setup function"""
    print("🚀 Stock Investment Analyzer Setup")
    print("=" * 40)
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        sys.exit(1)
    
    print(f"✅ Python {sys.version.split()[0]} detected")
    
    # Set up virtual environment
    if not setup_virtual_environment():
        print("\n❌ Virtual environment setup failed.")
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\n❌ Setup failed. Please check the error messages above.")
        sys.exit(1)
    
    # Make script executable
    make_executable()
    
    print("\n✅ Setup completed successfully!")
    print("\nTo use the stock analyzer:")
    print("\n1. Activate the virtual environment:")
    if os.name == 'nt':  # Windows
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("\n2. Run the analyzer:")
    print("   python stock_analyzer.py AAPL GOOGL MSFT")
    print("   Or run interactively: python stock_analyzer.py")
    
    # Ask if user wants to run demo
    try:
        response = input("\nWould you like to run a demo analysis now? (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            run_demo_with_venv()
    except KeyboardInterrupt:
        print("\nSetup completed!")

if __name__ == "__main__":
    main()
