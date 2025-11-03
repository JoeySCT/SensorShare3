#!/usr/bin/env python3
"""
Test script for NeoPixel functionality
This script tests the basic NeoPixel operations that will be used in SensorShareButton.py
"""

import time
import board
import neopixel
import math

# NeoPixel Configuration (same as in SensorShareButton.py)
LED_PIN = board.D18          # GPIO18 (pin 12)
NUM_LEDS = 120               # Number of LEDs in your strip
LED_ORDER = neopixel.GRB     # most WS2812B are GRB
LED_BRIGHTNESS = 0.20        # keep modest while testing

def wheel(pos):
    """Generate rainbow colors across 0-255 positions."""
    if pos < 85:
        return (255 - pos * 3, pos * 3, 0)
    elif pos < 170:
        pos -= 85
        return (0, 255 - pos * 3, pos * 3)
    else:
        pos -= 170
        return (pos * 3, 0, 255 - pos * 3)

def rainbow_cycle(pixels, wait=0.05):
    """Draw rainbow that uniformly distributes itself across all pixels."""
    for j in range(255):
        for i in range(NUM_LEDS):
            pixel_index = (i * 256 // NUM_LEDS) + j
            pixels[i] = wheel(pixel_index & 255)
        pixels.show()
        time.sleep(wait)

def rainbow_chase(pixels, wait=0.05):
    """Rainbow effect that chases around the strip."""
    for j in range(255):
        for i in range(NUM_LEDS):
            pixel_index = (i + j) & 255
            pixels[i] = wheel(pixel_index)
        pixels.show()
        time.sleep(wait)

def test_neopixel():
    """Test basic NeoPixel functionality"""
    print("🧪 Testing NeoPixel functionality...")
    
    try:
        # Initialize NeoPixels
        pixels = neopixel.NeoPixel(
            LED_PIN,
            NUM_LEDS,
            brightness=LED_BRIGHTNESS,
            auto_write=False,
            pixel_order=LED_ORDER,
        )
        
        print(f"✅ NeoPixels initialized on {LED_PIN} with {NUM_LEDS} LEDs")
        
        # Test 1: Turn off all LEDs
        print("Test 1: Turning off all LEDs...")
        pixels.fill((0, 0, 0))
        pixels.show()
        time.sleep(1)
        
        # Test 2: Fade to white
        print("Test 2: Fading to white...")
        for step in range(51):
            brightness = step / 50
            white_color = (int(255 * brightness), int(255 * brightness), int(255 * brightness))
            pixels.fill(white_color)
            pixels.show()
            time.sleep(0.02)
        
        time.sleep(1)
        
        # Test 3: Fade to off
        print("Test 3: Fading to off...")
        for step in range(50, -1, -1):
            brightness = step / 50
            white_color = (int(255 * brightness), int(255 * brightness), int(255 * brightness))
            pixels.fill(white_color)
            pixels.show()
            time.sleep(0.02)
        
        # Test 4: Rainbow cycle effect
        print("Test 4: Rainbow cycle effect...")
        rainbow_cycle(pixels, wait=0.02)
        
        time.sleep(1)
        
        # Test 5: Rainbow chase effect
        print("Test 5: Rainbow chase effect...")
        rainbow_chase(pixels, wait=0.02)
        
        # Turn off all LEDs
        pixels.fill((0, 0, 0))
        pixels.show()
        
        print("✅ All NeoPixel tests completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ NeoPixel test failed: {e}")
        return False

def run_rainbow_forever():
    """Run rainbow effects continuously until interrupted."""
    print("🌈 Starting continuous rainbow effects...")
    print("Press Ctrl+C to stop")
    
    try:
        # Initialize NeoPixels
        pixels = neopixel.NeoPixel(
            LED_PIN,
            NUM_LEDS,
            brightness=LED_BRIGHTNESS,
            auto_write=False,
            pixel_order=LED_ORDER,
        )
        
        while True:
            # Rainbow cycle
            print("Rainbow cycle...")
            rainbow_cycle(pixels, wait=0.01)
            
            # Rainbow chase
            print("Rainbow chase...")
            rainbow_chase(pixels, wait=0.01)
            
    except KeyboardInterrupt:
        print("\n🛑 Stopping rainbow effects...")
        pixels.fill((0, 0, 0))
        pixels.show()
        print("✅ Rainbow effects stopped!")
    except Exception as e:
        print(f"❌ Rainbow effect failed: {e}")

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "rainbow":
        run_rainbow_forever()
    else:
        test_neopixel()
