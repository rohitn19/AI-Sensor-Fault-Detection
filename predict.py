import numpy as np
import joblib
from tensorflow.keras.models import load_model

# Load model
model = load_model("model/lstm_model.keras")

# Load scaler
scaler = joblib.load("model/scaler.pkl")


def predict_fault(sequence):
    # 🔹 Convert input to array
    sequence = np.array(sequence).reshape(-1, 1)

    # 🔥 Add dummy Fault column (same structure as training)
    dummy_fault = np.zeros((len(sequence), 1))

    # Combine Temperature + Fault
    combined = np.hstack((sequence, dummy_fault))

    # 🔹 Scale
    scaled = scaler.transform(combined)

    # 🔹 Take only Temperature column
    scaled_temp = scaled[:, 0]

    # 🔹 Reshape for LSTM
    scaled_temp = scaled_temp.reshape(1, len(scaled_temp), 1)

    # 🔹 Predict
    pred = model.predict(scaled_temp)

    return int(pred[0][0] > 0.5)