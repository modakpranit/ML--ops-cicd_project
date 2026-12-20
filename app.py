from flask import Flask, request, jsonify
import joblib
import pandas as pd

# CREATE FLASK APLLICATION
app = Flask(__name__)

model = joblib.load("model.pkl")

# DEFINE THE URL OF OUR HOME PAGE

@app.route("/")
def home():
    return "ML Predcition API is Running!"

# @app.rout("/predcit") create a prediction endpoint
# method = ["post"] means this route accepts post request

@app.route("/predict",methods = ["POST"])
def predict():

    data = request.get_json()
    hours = data[ 'hours' ]

    input_data = pd.DataFrame({
        "hours":[hours]
    })

def predict():
    data = request.get_json()
    hours = data[ 'hours ' ]
    input_data = pd.DataFrame({
        "hours" :[hours]
    })
    prediction = model.predict(input_data)
    return jsonify({
        "predicted_marks":float(prediction[0])

})

# ENTRY POINT
if __name__=="__main__" :
    app.run(debug = True)