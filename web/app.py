import os
import requests
from flask import Flask, render_template, request

app = Flask(__name__)
API_URL = os.environ.get("CONVERSION_API_URL", "http://localhost:5001")

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    value = ""
    category = "length"
    from_unit = "m"
    to_unit = "km"
    if request.method == "POST":
        value = request.form.get("value", "").strip()
        category = request.form.get("category", "length")
        from_unit = request.form.get("from_unit", "")
        to_unit = request.form.get("to_unit", "")
        try:
            response = requests.post(
                f"{API_URL}/convert",
                json={"value": value, "category": category, "from_unit": from_unit, "to_unit": to_unit},
                timeout=5
            )
            response.raise_for_status()
            result = response.json()["result"]
        except (requests.RequestException, ValueError, KeyError) as exc:
            error = "Não foi possível converter. Confira os valores e tente novamente."
    return render_template("index.html", result=result, error=error, value=value,
                         category=category, from_unit=from_unit, to_unit=to_unit)

@app.route("/health")
def health():
    return {"status": "ok", "service": "web"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
