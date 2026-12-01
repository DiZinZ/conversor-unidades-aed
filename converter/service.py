from flask import Flask, request, jsonify

app = Flask(__name__)

FACTORS = {
    "length": {"m": 1, "km": 1000, "cm": 0.01, "mm": 0.001},
    "mass": {"kg": 1, "g": 0.001, "mg": 0.000001, "t": 1000},
}
TEMPERATURES = {"C", "F", "K"}

def convert_temperature(value, source, target):
    if source == target:
        return value
    # Normalize to Celsius, then convert from Celsius to target.
    if source == "C":
        celsius = value
    elif source == "F":
        celsius = (value - 32) * 5 / 9
    elif source == "K":
        celsius = value - 273.15
    else:
        raise ValueError("Invalid temperature unit")
    if target == "C":
        return celsius
    if target == "F":
        return celsius * 9 / 5 + 32
    if target == "K":
        return celsius + 273.15
    raise ValueError("Invalid temperature unit")

@app.post("/convert")
def convert():
    data = request.get_json(silent=True) or {}
    try:
        value = float(data["value"])
        category = data["category"]
        source = data["from_unit"]
        target = data["to_unit"]
        if category == "temperature":
            if source not in TEMPERATURES or target not in TEMPERATURES:
                raise ValueError("Invalid temperature unit")
            result = convert_temperature(value, source, target)
        elif category in FACTORS:
            units = FACTORS[category]
            if source not in units or target not in units:
                raise ValueError("Invalid unit")
            result = value * units[source] / units[target]
        else:
            raise ValueError("Invalid category")
        return jsonify(result=round(result, 8))
    except (KeyError, TypeError, ValueError):
        return jsonify(error="Dados de conversão inválidos"), 400

@app.get("/health")
def health():
    return jsonify(status="ok", service="converter")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
