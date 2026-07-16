import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import joblib
import os

# ----------------------------
# Sample Dataset
# ----------------------------

data = {
    "Math": [
        95, 88, 76, 65, 54, 45, 91, 82, 74, 60,
        35, 28, 50, 68, 72, 85, 92, 40, 55, 79
    ],

    "Science": [
        90, 84, 72, 60, 50, 42, 95, 80, 70, 58,
        30, 25, 48, 66, 75, 89, 94, 38, 52, 77
    ],

    "English": [
        92, 81, 74, 61, 55, 40, 93, 79, 71, 59,
        33, 27, 46, 69, 73, 87, 90, 35, 54, 76
    ],

    "Result": [
        1,1,1,1,0,0,1,1,1,1,
        0,0,0,1,1,1,1,0,0,1
    ]
}

df = pd.DataFrame(data)

# ----------------------------
# Features & Target
# ----------------------------

X = df[["Math","Science","English"]]
y = df["Result"]

# ----------------------------
# Train Model
# ----------------------------

model = DecisionTreeClassifier(random_state=42)

model.fit(X,y)

# ----------------------------
# Save Model
# ----------------------------

os.makedirs("model",exist_ok=True)

joblib.dump(model,"model/studentmodel.pkl")

print("="*50)
print("✅ Model Trained Successfully")
print("📁 Saved : model/studentmodel.pkl")
print("="*50)