#!/bin/bash
# Installation script for NeoPixel dependencies

echo "🔧 Installing NeoPixel dependencies for SensorShare..."

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    echo "📦 Activating virtual environment..."
    source venv/bin/activate
elif [ -d "venv_onnx" ]; then
    echo "📦 Activating virtual environment..."
    source venv_onnx/bin/activate
fi

# Install CircuitPython dependencies
echo "📦 Installing CircuitPython dependencies..."
pip install adafruit-circuitpython-neopixel

# Install other requirements
echo "📦 Installing other requirements..."
pip install -r requirements.txt

echo "✅ NeoPixel dependencies installed!"
echo ""
echo "🧪 To test NeoPixel functionality, run:"
echo "   python test_neopixel.py"
echo ""
echo "🚀 To run the main program, run:"
echo "   python SensorShareButton.py"
