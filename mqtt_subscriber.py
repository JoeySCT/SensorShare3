#!/usr/bin/env python3
"""
MQTT Subscriber - Receives all messages published from Raspberry Pi
Subscribes to all topics and logs received messages
"""

import paho.mqtt.client as mqtt
import json
import base64
import time
from datetime import datetime
import os

# MQTT Configuration
MQTT_BROKER = "localhost"  # Local MQTT broker
MQTT_PORT = 1883
CLIENT_ID = f"subscriber_{int(time.time())}"  # Unique client ID

# Logging configuration
LOG_DIR = "mqtt_logs"
os.makedirs(LOG_DIR, exist_ok=True)

def setup_logging():
    """Setup logging to file"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(LOG_DIR, f"mqtt_subscriber_{timestamp}.log")
    return log_file

def log_message(log_file, message):
    """Log message to file"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"[{timestamp}] {message}\n")

def on_connect(client, userdata, flags, rc):
    """Callback when connected to MQTT broker"""
    if rc == 0:
        print(f"✅ Connected to MQTT broker at {MQTT_BROKER}:{MQTT_PORT}")
        print(f"🆔 Client ID: {CLIENT_ID}")
        
        # Subscribe to all topics using wildcard
        client.subscribe("#")
        print("📡 Subscribed to ALL topics (#)")
        
        # Also subscribe to specific known topics
        client.subscribe("encoded_data/#")
        client.subscribe("sensor/#")
        client.subscribe("status/#")
        client.subscribe("data/#")
        print("📡 Subscribed to specific topic patterns")
        
    else:
        print(f"❌ Failed to connect, return code: {rc}")

def on_message(client, userdata, msg):
    """Handle incoming MQTT messages"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_file = userdata.get('log_file', 'mqtt_subscriber.log')
    
    print(f"\n{'='*60}")
    print(f"📨 [{timestamp}] Received message")
    print(f"📡 Topic: {msg.topic}")
    print(f"📏 Payload size: {len(msg.payload)} bytes")
    print(f"🔢 QoS: {msg.qos}")
    print(f"🔄 Retain: {msg.retain}")
    
    # Try to decode payload
    try:
        payload_str = msg.payload.decode('utf-8')
        print(f"📄 Payload (first 200 chars): {payload_str[:200]}...")
        
        # Try to parse as JSON
        try:
            data = json.loads(payload_str)
            print("✅ Payload is valid JSON")
            print(f"📋 JSON keys: {list(data.keys())}")
            
            # Handle encoded data specifically
            if 'encoded_data' in data:
                encoded_string = data['encoded_data']
                try:
                    decoded_bytes = base64.b64decode(encoded_string)
                    print(f"🔓 Decoded base64: {len(decoded_bytes)} bytes")
                    
                    # Try to decode as text
                    try:
                        decoded_text = decoded_bytes.decode('utf-8')
                        print(f"📝 Decoded text (first 100 chars): {decoded_text[:100]}...")
                    except UnicodeDecodeError:
                        print("📄 Decoded data is binary (not text)")
                        
                except Exception as e:
                    print(f"❌ Base64 decode error: {e}")
            
            # Log the JSON data
            log_message(log_file, f"JSON message on {msg.topic}: {json.dumps(data, indent=2)}")
            
        except json.JSONDecodeError:
            print("📄 Payload is not JSON (plain text)")
            log_message(log_file, f"Text message on {msg.topic}: {payload_str}")
            
    except UnicodeDecodeError:
        print("📄 Payload is binary data")
        log_message(log_file, f"Binary message on {msg.topic}: {len(msg.payload)} bytes")
    
    print(f"{'='*60}")

def on_disconnect(client, userdata, rc):
    """Callback when disconnected from MQTT broker"""
    if rc != 0:
        print(f"❌ Unexpected disconnection (rc={rc})")
    else:
        print("👋 Disconnected from MQTT broker")

def on_subscribe(client, userdata, mid, granted_qos):
    """Callback when subscription is successful"""
    print(f"✅ Subscription successful (MID: {mid}, QoS: {granted_qos})")

def main():
    print("🚀 Starting MQTT Subscriber...")
    print(f"📁 Log directory: {LOG_DIR}")
    
    # Setup logging
    log_file = setup_logging()
    print(f"📝 Log file: {log_file}")
    
    # Create MQTT client
    client = mqtt.Client(client_id=CLIENT_ID)
    client.user_data_set({'log_file': log_file})
    
    # Set callbacks
    client.on_connect = on_connect
    client.on_message = on_message
    client.on_disconnect = on_disconnect
    client.on_subscribe = on_subscribe
    
    # Connect to broker
    try:
        print(f"🔗 Connecting to {MQTT_BROKER}:{MQTT_PORT}...")
        client.connect(MQTT_BROKER, MQTT_PORT, 60)
        
        print("📡 Waiting for messages...")
        print("Press Ctrl+C to stop")
        print(f"{'='*60}")
        
        # Start the loop
        client.loop_forever()
        
    except KeyboardInterrupt:
        print("\n🛑 Stopping subscriber...")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        client.disconnect()
        print("👋 Subscriber stopped!")

if __name__ == "__main__":
    main() 