from flask import Flask, render_template, request, url_for
import pickle
import numpy as np
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# Load trained model
model = pickle.load(open("SLR_Model.pkl", "rb"))

# Sample training data for plotting (replace with your dataset if available)
X_train = np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])
y_train = np.array([45000,50000,60000,65000,70000,75000,80000,85000,90000,95000])

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        exp = float(request.form["experience"])
        pred = model.predict(np.array([[exp]]))
        output = round(pred[0], 2)

        # Ensure 'static' folder exists
        os.makedirs("static", exist_ok=True)

        # Generate regression graph dynamically
        plt.figure()
        plt.scatter(X_train, y_train, color="blue", label="Training Data")
        plt.plot(X_train, model.predict(X_train), color="red", label="Regression Line")
        plt.scatter(exp, output, color="green", s=100, label=f"Predicted ({exp}, {output})")
        plt.xlabel("Years of Experience")
        plt.ylabel("Salary")
        plt.title("Salary vs Experience")
        plt.legend()

        graph_path = os.path.join("static", "regression.png")
        plt.savefig(graph_path)
        plt.close()

        return render_template("index.html", prediction=output, graph_url=url_for("static", filename="regression.png"))

    except Exception as e:
        return render_template("index.html", prediction="Error: " + str(e))

if __name__ == "__main__":
    app.run(debug=True)
