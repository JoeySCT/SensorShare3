# main.py
import time
import board
import neopixel
import sys

# --- CONFIG ---
NUM_LEDS = 120           # <-- set this to your LED count
PIN = board.D18          # GPIO18 (pin 12) -> your level shifter -> 330–500Ω -> DIN
ORDER = neopixel.GRB     # most WS2812B are GRB, change to RGB if colors look off
BRIGHTNESS = 0.20        # keep modest while testing

pixels = neopixel.NeoPixel(
    PIN,
    NUM_LEDS,
    brightness=BRIGHTNESS,
    auto_write=False,
    pixel_order=ORDER,
)

def wheel(pos: int):
    # Input 0..255 -> (r,g,b)
    if pos < 85:
        return (pos * 3, 255 - pos * 3, 0)
    if pos < 170:
        pos -= 85
        return (255 - pos * 3, 0, pos * 3)
    pos -= 170
    return (0, pos * 3, 255 - pos * 3)

def fade_to_white(delay=0.01, steps=100):
    """Gradually fade from 0 to maximum brightness white across all LEDs"""
    for step in range(steps + 1):
        # Calculate brightness from 0 to 1
        brightness = step / steps
        
        # Set all LEDs to white with current brightness
        white_color = (int(255 * brightness), int(255 * brightness), int(255 * brightness))
        for i in range(NUM_LEDS):
            pixels[i] = white_color
        
        pixels.show()
        time.sleep(delay)

if __name__ == "__main__":
    # Gradually fade from 0 to max brightness white
    fade_to_white(delay=0.04, steps=100)
    sys.exit(0)