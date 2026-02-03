import joblib

model = joblib.load("model.pkl")

def check_activity(attempts, interval):
    prediction = model.predict([[attempts, interval]])

    if prediction[0] == 0:
        print("⚠ Potential SSH Attack Detected!")
    else:
        print("✅ Normal Activity")

check_activity(30, 40)
check_activity(2, 400)
