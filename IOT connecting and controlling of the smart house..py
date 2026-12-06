from flask import Flask, render_template_string, request

# Simulate device states
devices = {
    "Light": False,
    "Fan": False,
    "AC": False
}

# HTML template for web UI
HTML_TEMPLATE = """
<!doctype html>
<html>
<head>
    <title>Smart Home Controller</title>
    <style>
        body { font-family: Arial; padding: 20px; background: #f0f0f0; }
        .device { margin: 10px 0; padding: 10px; background: white; border-radius: 5px; }
        button { padding: 10px; font-size: 16px; margin: 5px; }
    </style>
</head>
<body>
    <h1>Smart Home Control Panel</h1>
    {% for name, state in devices.items() %}
        <div class="device">
            <h2>{{ name }}</h2>
            <p>Status: <strong>{{ 'ON' if state else 'OFF' }}</strong></p>
            <form method="POST" action="/toggle">
                <input type="hidden" name="device" value="{{ name }}">
                <button type="submit">{{ 'Turn OFF' if state else 'Turn ON' }}</button>
            </form>
        </div>
    {% endfor %}
</body>
</html>
"""

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template_string(HTML_TEMPLATE, devices=devices)

@app.route("/toggle", methods=["POST"])
def toggle_device():
    device = request.form["device"]
    if device in devices:
        devices[device] = not devices[device]
        print(f"{device} turned {'ON' if devices[device] else 'OFF'}")
    return render_template_string(HTML_TEMPLATE, devices=devices)

if __name__ == "__main__":
    print("Smart Home Server is running on http://127.0.0.1:5000")
    app.run(debug=True)

