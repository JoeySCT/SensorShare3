#!/bin/bash

# LED Control Project Installation Script
# This script installs everything needed to run the LED control project on Raspberry Pi

set -e  # Exit on any error

echo "🚀 Starting LED Control Project Installation..."

# Check if running on Raspberry Pi
if ! grep -q "Raspberry Pi" /proc/cpuinfo 2>/dev/null; then
    echo "⚠️  Warning: This script is designed for Raspberry Pi. Some features may not work on other systems."
fi

# Update system packages
echo "📦 Updating system packages..."
sudo apt update
sudo apt upgrade -y

# Install Python and pip if not already installed
echo "🐍 Installing Python and pip..."
sudo apt install -y python3 python3-pip python3-venv

# Install system dependencies for GPIO and LED control
echo "🔧 Installing system dependencies..."
sudo apt install -y python3-dev python3-pip python3-venv
sudo apt install -y git

# Install CircuitPython dependencies
echo "⚡ Installing CircuitPython dependencies..."
sudo apt install -y python3-pip python3-dev python3-venv
sudo apt install -y libopenjp2-7-dev libtiff5-dev
sudo apt install -y libatlas-base-dev
sudo apt install -y libhdf5-dev libhdf5-serial-dev
sudo apt install -y libqtgui4 libqtwebkit4 libqt4-test python3-pyqt5

# Create virtual environment
echo "🔧 Setting up Python virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip install adafruit-circuitpython-neopixel
pip install adafruit-blinka
pip install board
pip install RPi.GPIO

# Create requirements.txt for future reference
echo "📝 Creating requirements.txt..."
cat > requirements.txt << EOF
adafruit-circuitpython-neopixel
adafruit-blinka
board
RPi.GPIO
EOF

# Set up GPIO permissions
echo "🔐 Setting up GPIO permissions..."
sudo usermod -a -G gpio $USER
sudo usermod -a -G spi $USER
sudo usermod -a -G i2c $USER

# Create a script to activate the environment
echo "📝 Creating environment activation script..."
cat > activate_env.sh << 'EOF'
#!/bin/bash
# Script to activate the LED control project environment
echo "🔧 Activating LED Control Project Environment..."
source venv/bin/activate
echo "✅ Environment activated! You can now run: python main.py"
EOF

chmod +x activate_env.sh

# Create a run script
echo "📝 Creating run script..."
cat > run.sh << 'EOF'
#!/bin/bash
# Script to run the LED control project
echo "🚀 Starting LED Control Project..."
source venv/bin/activate
python main.py
EOF

chmod +x run.sh

# Create a stop script
echo "📝 Creating stop script..."
cat > stop.sh << 'EOF'
#!/bin/bash
# Script to stop the LED control project
echo "🛑 Stopping LED Control Project..."
pkill -f "python main.py" || true
echo "✅ LED Control Project stopped."
EOF

chmod +x stop.sh

# Create setup script for environment initialization
echo "📝 Creating setup script..."
cat > setup_env.sh << 'EOF'
#!/bin/bash
# Script to initialize the Python virtual environment
echo "🔧 Initializing Python virtual environment..."
source venv/bin/activate
echo "✅ Virtual environment activated!"
echo "💡 You can now run the LED control project with: ./run.sh"
EOF

chmod +x setup_env.sh

# Test the installation
echo "🧪 Testing installation..."
source venv/bin/activate
python -c "import board; import neopixel; print('✅ CircuitPython libraries imported successfully!')" || {
    echo "❌ Error: Failed to import CircuitPython libraries"
    exit 1
}

echo ""
echo "🎉 Installation completed successfully!"
echo ""
echo "📋 Next steps:"
echo "1. Reboot your Raspberry Pi: sudo reboot"
echo "2. After reboot, activate the environment: source venv/bin/activate"
echo "3. Run the LED control project: python main.py"
echo ""
echo "💡 Useful commands:"
echo "   ./run.sh     - Run the LED control project"
echo "   ./stop.sh    - Stop the LED control project"
echo "   ./activate_env.sh - Activate the virtual environment"
echo ""
echo "⚠️  Important: Make sure your LED strip is properly connected to GPIO 18 (PIN = board.D18)"
echo "⚠️  You may need to run 'sudo reboot' for GPIO permissions to take effect"
