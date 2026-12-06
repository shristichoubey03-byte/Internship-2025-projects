from flask import Flask, render_template_string, redirect
import threading
import time

# Try to import RPi.GPIO; if unavailable, we’ll simulate
try:
    import RPi.GPIO as GPIO
    HARDWARE = True
except ImportError:
    HARDWARE = False

app = Flask(__name__)

# --- Hardware setup ---
# Map 16 lights to GPIO pins (BCM numbering)
GPIO_PINS = [2, 3, 4, 17, 27, 22, 10, 9,
             11, 5, 6, 13, 19, 26, 14, 15]

if HARDWARE:
    GPIO.setmode(GPIO.BCM)
    for pin in GPIO_PINS:
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, GPIO.LOW)

# --- State storage ---
# False = OFF, True = ON
lights = [False] * 16

# --- HTML template ---
HTML = """
<!DOCTYPE html>
<html>
<head>
  <title>16-Street-Light Control</title>
  <style>
    body { font-family: sans-serif; text-align: center; padding: 20px; }
    .grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; 
            max-width: 600px; margin: auto;}
    .light {
      padding: 20px; border-radius: 8px; 
      background: #ddd; font-size: 18px;
    }
    .on  { background: #ffeb3b; }  /* yellow */
    .off { background: #555; color: #fff; }
    button { margin-top: 10px; padding: 8px 12px; }
    .controls { margin: 20px; }
  </style>
</head>
<body>
  <h1>16-Street-Light Control</h1>
  <div class="controls">
    <a href="/all/on"><button>Turn All ON</button></a>
    <a href="/all/off"><button>Turn All OFF</button></a>
  </div>
  <div class="grid">
  {% for i, state in enumerate(lights) %}
    <div class="light {{ 'on' if state else 'off' }}">
      Light {{ i+1 }}<br>
      State: {{ 'ON' if state else 'OFF' }}<br>
      <a href="/toggle/{{ i }}"><button>
        Turn {{ 'OFF' if state else 'ON' }}
      </button></a>
    </div>
  {% endfor %}
  </div>
</body>
</html>
"""

# --- Helper to set hardware pin ---
def set_hardware(pin_idx, state):
    if not HARDWARE:
        return
    GPIO.output(GPIO_PINS[pin_idx], GPIO.HIGH if state else GPIO.LOW)

# --- Flask routes ---
@app.route("/")
def index():
    return render_template_string(HTML, lights=lights)

@app.route("/toggle/<int:i>")
def toggle(i):
    if 0 <= i < 16:
        lights[i] = not lights[i]
        set_hardware(i, lights[i])
    return redirect("/")

@app.route("/all/<action>")
def all_control(action):
    new_state = True if action == "on" else False
    for i in range(16):
        lights[i] = new_state
        set_hardware(i, new_state)
    return redirect("/")

# --- Graceful cleanup on exit (hardware mode) ---
def cleanup():
    if HARDWARE:
        GPIO.cleanup()

import atexit
atexit.register(cleanup)

# --- Main ---
if __name__ == "__main__":
    # In hardware mode you’d run on 0.0.0.0; simulation on localhost is fine
    host = "0.0.0.0" if HARDWARE else "127.0.0.1"
    app.run(debug=True, host=host, port=5000)
