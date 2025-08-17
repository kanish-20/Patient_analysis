from flask import Flask, request, render_template
import pickle
import numpy as np

app = Flask(__name__)

# Load models
pca = pickle.load(open("pca_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            # Get input values
            age = float(request.form["age"])
            bp = float(request.form["bp"])
            hr = float(request.form["hr"])

            input_data = np.array([[age, bp, hr]])
            input_scaled = scaler.transform(input_data)
            pca_result = pca.transform(input_scaled)

            pc1, pc2 = pca_result[0]
            return render_template("index.html", pc1=pc1, pc2=pc2)
        except:
            return render_template("index.html", pc1=None, pc2=None)
    return render_template("index.html", pc1=None, pc2=None)

if __name__ == "__main__":
    app.run(debug=True)
