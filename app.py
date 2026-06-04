from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# =========================
# DỮ LIỆU XE BUÝT
# =========================

buses = {
    "01": {
        "lat": 20.939622396821658,
        "lng": 105.7574814494347,
        "speed": 25
    },
    "02": {
        "lat": 20.964634572218007,
        "lng": 105.74912460949783,
        "speed": 18
    },
    "03": {
        "lat": 20.972393663998343,
        "lng": 105.77449332545993,
        "speed": 22
    }
}

# =========================
# WEB
# =========================

@app.route('/')
def home():
    return render_template("index.html")

# =========================
# LẤY DANH SÁCH XE
# =========================

@app.route('/get_buses')
def get_buses():
    return jsonify(buses)

# =========================
# ESP32 GỬI DỮ LIỆU
# =========================

@app.route('/update_bus', methods=['POST'])
def update_bus():

    data = request.get_json()

    bus_id = data['id']

    buses[bus_id] = {
        "lat": data['lat'],
        "lng": data['lng'],
        "speed": data['speed']
    }

    return jsonify({
        "status": "success",
        "message": "Bus updated"
    })

# =========================
# CHẠY SERVER
# =========================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )