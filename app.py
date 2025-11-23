from flask import Flask, request, send_from_directory
import subprocess
import os

# هذا يجعل Flask يبحث عن ملف index.html في نفس المجلد
app = Flask(__name__, static_folder='.')

# Keyboard Endpoint
@app.route('/key/<code>')
def send_key(code):
    press = f"echo -ne '\\\\x00\\\\x00\\\\x{code}\\\\x00\\\\x00\\\\x00\\\\x00\\\\x00' | sudo tee /dev/hidg0"
    release = "echo -ne '\\\\x00\\\\x00\\\\x00\\\\x00\\\\x00\\\\x00\\\\x00\\\\x00' | sudo tee /dev/hidg0"
    subprocess.run(press, shell=True)
    subprocess.run(release, shell=True)
    return "Key sent!"

# Mouse Endpoint
@app.route('/mouse/<dx>/<dy>')
def send_mouse(dx, dy):
    try:
        dx_int = int(dx)
        dy_int = int(dy)
    except ValueError:
        return "Invalid dx or dy value. Must be integers.", 400

    cmd = f"echo -ne '\\\\x00\\\\x{dx_int&0xFF:02x}\\\\x{dy_int&0xFF:02x}\\\\x00\\\\x00\\\\x00\\\\x00\\\\x00' | sudo tee /dev/hidg1"
    subprocess.run(cmd, shell=True)
    return "Mouse moved!"

# Serve the HTML Control Interface (index.html) when accessing the root URL
@app.route('/')
def serve_control_panel():
    # يبحث عن index.html في نفس مجلد app.py
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
