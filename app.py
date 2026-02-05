from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load your trained model
model = pickle.load(open("model.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        data = [
            int(request.form["sleep"]),
            int(request.form["stress"]),
            int(request.form["family"]),
            int(request.form["support"]),
            int(request.form["history"])
        ]
        prediction = model.predict([data])[0]

        if prediction == 0:
            result = "Healthy 😊"
        elif prediction == 1:
            result = "Stressed 😐"
        else:
            result = "At Risk 😟"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
