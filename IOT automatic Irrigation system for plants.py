import time

try:
    import RPi.GPIO as GPIO
    HARDWARE_AVAILABLE = True
except ImportError:
    print("Running in simulation mode (RPi.GPIO not found).")
    HARDWARE_AVAILABLE = False

# GPIO Pins
MOISTURE_SENSOR_PIN = 17  # Input from sensor
PUMP_RELAY_PIN = 27       # Output to relay

# Setup GPIO
if HARDWARE_AVAILABLE:
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(MOISTURE_SENSOR_PIN, GPIO.IN)
    GPIO.setup(PUMP_RELAY_PIN, GPIO.OUT)
    GPIO.output(PUMP_RELAY_PIN, GPIO.HIGH)  # Start with pump OFF

def read_moisture():
    """
    Simulate or read soil moisture.
    Returns True if soil is dry, False if moist.
    """
    if HARDWARE_AVAILABLE:
        return GPIO.input(MOISTURE_SENSOR_PIN) == GPIO.LOW  # LOW = Dry
    else:
        # Simulate alternating moisture (dry every 10s)
        return int(time.time()) % 20 < 10

def turn_pump(on):
    if HARDWARE_AVAILABLE:
        GPIO.output(PUMP_RELAY_PIN, GPIO.LOW if on else GPIO.HIGH)
    print(f"Pump turned {'ON' if on else 'OFF'}")

def run_irrigation_system():
    print(" Automatic Irrigation System Started.")
    try:
        while True:
            soil_is_dry = read_moisture()
            if soil_is_dry:
                print("Soil is dry. Turning pump ON.")
                turn_pump(True)
            else:
                print("Soil is moist. Turning pump OFF.")
                turn_pump(False)

            time.sleep(5)  # Check every 5 seconds
    except KeyboardInterrupt:
        print("Shutting down irrigation system...")
    finally:
        if HARDWARE_AVAILABLE:
            GPIO.cleanup()

if __name__ == "__main__":
    run_irrigation_system()
