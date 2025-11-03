from smbus2 import SMBus, i2c_msg
import time

adress_sensor_out = 0x23  # BH1750 outside dome
adress_sensor_in = 0x5C   # BH1750 inside dome

veml6075_addr = 0x10

# VEML6075 registers
REG_CONF = 0x00
REG_UVA = 0x07
REG_UVB = 0x09
REG_UVCOMP1 = 0x0A
REG_UVCOMP2 = 0x0B

# VEML6075 configuration values
# Integration time: 100ms, UV_AF: 2.0, HD: 0, UV_TRIG: 0, FORCE: 0, SD: 0
VEML6075_CONF_100MS = 0x00
# Integration time: 200ms, UV_AF: 2.0, HD: 0, UV_TRIG: 0, FORCE: 0, SD: 0  
VEML6075_CONF_200MS = 0x10
# Integration time: 400ms, UV_AF: 2.0, HD: 0, UV_TRIG: 0, FORCE: 0, SD: 0
VEML6075_CONF_400MS = 0x20
# Integration time: 800ms, UV_AF: 2.0, HD: 0, UV_TRIG: 0, FORCE: 0, SD: 0
VEML6075_CONF_800MS = 0x30

bus1 = SMBus(1)
bus3 = SMBus(3)

# Track sensor status
uvb_out_working = False
uvb_in_working = False

def test_i2c_device(bus, address):
    """Test if an I2C device is responding"""
    try:
        bus.write_quick(address)
        return True
    except IOError:
        return False

def init_veml6075(bus, sensor_name):
    """Initialize VEML6075 sensor with retry logic"""
    global uvb_out_working, uvb_in_working
    
    # Test if device is present
    if not test_i2c_device(bus, veml6075_addr):
        print(f"VEML6075 {sensor_name}: Device not responding on I2C bus")
        return False
    
    # Try different integration times
    configs = [
        (VEML6075_CONF_100MS, "100ms"),
        (VEML6075_CONF_200MS, "200ms"), 
        (VEML6075_CONF_400MS, "400ms"),
        (VEML6075_CONF_800MS, "800ms")
    ]
    
    for config_val, config_name in configs:
        for attempt in range(2):
            try:
                # Set configuration
                bus.write_word_data(veml6075_addr, REG_CONF, config_val)
                time.sleep(0.3)  # Allow sensor to stabilize
                
                # Verify configuration by reading it back
                conf = bus.read_word_data(veml6075_addr, REG_CONF)
                if conf == config_val:
                    print(f"VEML6075 {sensor_name}: Initialized successfully with {config_name} integration")
                    if sensor_name == "outside dome":
                        uvb_out_working = True
                    else:
                        uvb_in_working = True
                    return True
                else:
                    print(f"VEML6075 {sensor_name}: Configuration verification failed for {config_name}")
                    
            except IOError as e:
                print(f"VEML6075 {sensor_name}: {config_name} attempt {attempt + 1} failed: {e}")
                time.sleep(0.5)
    
    print(f"VEML6075 {sensor_name}: Failed to initialize with any configuration")
    return False

def read_light_level_SensorOut():
    try:
        # Start measurement in continuous high-res mode
        bus1.write_byte(adress_sensor_out, 0x10)
        time.sleep(0.2)  # Wait 180ms+ for measurement

        data = bus1.read_i2c_block_data(adress_sensor_out, 0x00, 2)
        result = (data[0] << 8) | (data[1])
        lux = result / 1.2  # BH1750 datasheet formula
        return lux
    except IOError as e:
        print(f"IOError reading light outside: {e}")
        return None

def read_light_level_SensorIn():
    try:
        # Start measurement in continuous high-res mode
        bus1.write_byte(adress_sensor_in, 0x10)
        time.sleep(0.2)  # Wait 180ms+ for measurement

        data = bus1.read_i2c_block_data(adress_sensor_in, 0x00, 2)
        result = (data[0] << 8) | (data[1])
        lux = result / 1.2  # BH1750 datasheet formula
        return lux
    except IOError as e:
        print(f"IOError reading light inside: {e}")
        return None

def read_uvb_out():
    if not uvb_out_working:
        return None
    
    try:
        # Read UVB data (16-bit)
        val = bus1.read_word_data(veml6075_addr, REG_UVB)
        # Swap bytes (little endian to big endian)
        uvb = ((val & 0xFF) << 8) | (val >> 8)
        return uvb
    except IOError as e:
        print(f"Error reading UVB outside: {e}")
        return None

def read_uvb_in():
    if not uvb_in_working:
        return None
    
    try:
        # Read UVB data (16-bit)
        val = bus3.read_word_data(veml6075_addr, REG_UVB)
        # Swap bytes (little endian to big endian)
        uvb = ((val & 0xFF) << 8) | (val >> 8)
        return uvb
    except IOError as e:
        print(f"Error reading UVB inside: {e}")
        return None

# Initialize VEML6075 sensors
print("=== Sensor Initialization ===")
print("Testing I2C devices...")

# Test light sensors
if test_i2c_device(bus1, adress_sensor_out):
    print("BH1750 outside dome: OK")
else:
    print("BH1750 outside dome: Not responding")

if test_i2c_device(bus1, adress_sensor_in):
    print("BH1750 inside dome: OK")
else:
    print("BH1750 inside dome: Not responding")

print("\nInitializing VEML6075 sensors...")
init_success_out = init_veml6075(bus1, "outside dome")
init_success_in = init_veml6075(bus3, "inside dome")

print(f"\n=== Sensor Status ===")
print(f"Light sensors: Working")
print(f"UVB outside dome: {'Working' if uvb_out_working else 'Failed'}")
print(f"UVB inside dome: {'Working' if uvb_in_working else 'Failed'}")
print("=" * 30)

try:
    while True:
        light_level_out = read_light_level_SensorOut()
        light_level_in = read_light_level_SensorIn()
        uvb_out = read_uvb_out()
        uvb_in = read_uvb_in()

        if light_level_out is not None:
            print(f"Light Outside Dome: {light_level_out:.2f} lux")
        else:
            print("Failed to read light outside dome.")

        time.sleep(1)
        if light_level_in is not None:
            print(f"Light Inside Dome:  {light_level_in:.2f} lux")
        else:
            print("Failed to read light inside dome.")

        time.sleep(1)

        if uvb_out is not None:
            print(f"UVB Outside Dome:           {uvb_out}")
        else:
            print("UVB Outside Dome:           Not available")

        if uvb_in is not None:
            print(f"UVB Inside Dome:           {uvb_in}")
        else:
            print("UVB Inside Dome:           Not available")

        time.sleep(1)

except KeyboardInterrupt:
    print("\nExiting program.")
finally:
    bus1.close()
    bus3.close()