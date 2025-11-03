#!/usr/bin/env python3
import subprocess
import os
import sys
import time

def activate_light():
    """
    Navigate to test_light directory, activate virtual environment, and run main.py
    """
    try:
        # Get the current working directory
        current_dir = os.getcwd()
        print(f"Current directory: {current_dir}")
        
        # Navigate to test_light directory
        # First go up one level (cd ..)
        parent_dir = os.path.dirname(current_dir)
        print(f"Navigating to parent directory: {parent_dir}")
        
        # Then go to test_light directory
        test_light_dir = os.path.join(parent_dir, "test_light")
        print(f"Navigating to test_light directory: {test_light_dir}")
        
        # Check if test_light directory exists
        if not os.path.exists(test_light_dir):
            print(f"Error: test_light directory not found at {test_light_dir}")
            return False
        
        # Change to test_light directory
        os.chdir(test_light_dir)
        print(f"Changed to directory: {os.getcwd()}")
        
        # Check if main.py exists
        main_py_path = os.path.join(test_light_dir, "main.py")
        if not os.path.exists(main_py_path):
            print(f"Error: main.py not found at {main_py_path}")
            return False
        
        # Check if venv directory exists
        venv_path = os.path.join(test_light_dir, "venv")
        if not os.path.exists(venv_path):
            print(f"Error: venv directory not found at {venv_path}")
            return False
        
        # Activate virtual environment and run main.py
        # We'll use the virtual environment's Python interpreter directly
        venv_python = os.path.join(venv_path, "bin", "python")
        if not os.path.exists(venv_python):
            # Try Windows-style path
            venv_python = os.path.join(venv_path, "Scripts", "python.exe")
            if not os.path.exists(venv_python):
                print(f"Error: Python interpreter not found in virtual environment")
                return False
        
        print(f"Using Python interpreter: {venv_python}")
        print("Running main.py...")
        
        # Run main.py using the virtual environment's Python
        result = subprocess.run([venv_python, "main.py"], 
                              cwd=test_light_dir,
                              capture_output=False,
                              text=True)
        
        print(f"main.py completed with return code: {result.returncode}")
        return result.returncode == 0
        
    except Exception as e:
        print(f"Error: {e}")
        return False

def deactivate_light():
    """
    Navigate to test_light directory, activate virtual environment, and run deactivate.py
    """
    try:
        # Get the current working directory
        current_dir = os.getcwd()
        print(f"Current directory: {current_dir}")
        
        # Navigate to test_light directory
        # First go up one level (cd ..)
        parent_dir = os.path.dirname(current_dir)
        print(f"Navigating to parent directory: {parent_dir}")
        
        # Then go to test_light directory
        test_light_dir = os.path.join(parent_dir, "test_light")
        print(f"Navigating to test_light directory: {test_light_dir}")
        
        # Check if test_light directory exists
        if not os.path.exists(test_light_dir):
            print(f"Error: test_light directory not found at {test_light_dir}")
            return False
        
        # Change to test_light directory
        os.chdir(test_light_dir)
        print(f"Changed to directory: {os.getcwd()}")
        
        # Check if main.py exists
        main_py_path = os.path.join(test_light_dir, "deactivate.py")
        if not os.path.exists(main_py_path):
            print(f"Error: deactivate.py not found at {main_py_path}")
            return False
        
        # Check if venv directory exists
        venv_path = os.path.join(test_light_dir, "venv")
        if not os.path.exists(venv_path):
            print(f"Error: venv directory not found at {venv_path}")
            return False
        
        # Activate virtual environment and run main.py
        # We'll use the virtual environment's Python interpreter directly
        venv_python = os.path.join(venv_path, "bin", "python")
        if not os.path.exists(venv_python):
            # Try Windows-style path
            venv_python = os.path.join(venv_path, "Scripts", "python.exe")
            if not os.path.exists(venv_python):
                print(f"Error: Python interpreter not found in virtual environment")
                return False
        
        print(f"Using Python interpreter: {venv_python}")
        print("Running main.py...")
        
        # Run main.py using the virtual environment's Python
        result = subprocess.run([venv_python, "deactivate.py"], 
                              cwd=test_light_dir,
                              capture_output=False,
                              text=True)
        
        print(f"main.py completed with return code: {result.returncode}")
        return result.returncode == 0
        
    except Exception as e:
        print(f"Error: {e}")
        return False



if __name__ == "__main__":
    a = time.time()
    activate_light()
    b = time.time()
    deactivate_light()
    c = time.time()

    print(f"Activate time spent: {((b-a)*1000):.4f}")
    print(f"Deactivate time spent: {((c-b)*1000):.4f}")
