from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/diagnose", methods=["POST"])
def diagnose():
    vehicle = {
        "make": request.form.get("make"),
        "model": request.form.get("model"),
        "year": request.form.get("year"),
        "engine": request.form.get("engine"),
        "fault_code": request.form.get("fault_code"),
        "symptoms": request.form.get("symptoms"),
        "configuration": request.form.get("configuration")
    }

    return render_template("results.html", vehicle=vehicle)


if __name__ == "__main__":
    app.run(debug=True)
