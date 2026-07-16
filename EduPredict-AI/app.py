from flask import Flask, render_template, request
import joblib
import os

app = Flask(__name__)

# ==========================================
# Load Trained Model
# ==========================================

MODEL_PATH = os.path.join("model", "studentmodel.pkl")
model = joblib.load(MODEL_PATH)


# ==========================================
# Home Page
# ==========================================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================================
# Prediction
# ==========================================

@app.route("/predict", methods=["POST"])
def predict():

    # Get User Input
    math = int(request.form["math"])
    science = int(request.form["science"])
    english = int(request.form["english"])

    # Predict Result
    prediction = model.predict([[math, science, english]])[0]

    # Calculate Average
    average = round((math + science + english) / 3, 2)

    # Confidence Score
    if average >= 90:
        confidence = 98
    elif average >= 80:
        confidence = 94
    elif average >= 70:
        confidence = 90
    elif average >= 60:
        confidence = 85
    else:
        confidence = 78

    # Performance Rating
    if average >= 90:
        rating = "★★★★★"
    elif average >= 80:
        rating = "★★★★☆"
    elif average >= 70:
        rating = "★★★☆☆"
    elif average >= 60:
        rating = "★★☆☆☆"
    else:
        rating = "★☆☆☆☆"

    # Final Result
    if prediction == 1:

        result = "PASS ✅"
        color = "#22c55e"

        if average >= 90:
            performance = "Outstanding"
            message = "Excellent performance! Keep up the amazing work."

        elif average >= 80:
            performance = "Very Good"
            message = "Very good performance. Stay consistent."

        elif average >= 70:
            performance = "Good"
            message = "Good job! A little more practice can make you even better."

        else:
            performance = "Average"
            message = "You passed successfully. Continue improving."

    else:

        result = "FAIL ❌"
        color = "#ef4444"
        performance = "Needs Improvement"
        message = "Practice more, revise your concepts, and don't give up."

    return render_template(

        "result.html",

        result=result,
        average=average,
        confidence=confidence,
        performance=performance,
        rating=rating,
        message=message,
        color=color,

        math=math,
        science=science,
        english=english

    )


# ==========================================
# Run Application
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)