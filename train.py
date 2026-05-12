import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

from preprocess import create_sequences

# 🔹 Load data
df = pd.read_csv("data/sensor_data.csv")

# 🔹 Select features
data = df[['Temperature', 'Fault']]

# 🔹 Scale data
scaler = MinMaxScaler()
scaled_data = scaler.fit_transform(data)

# 🔥 Save scaler (VERY IMPORTANT)
joblib.dump(scaler, "model/scaler.pkl")

# 🔹 Create sequences
X, y = create_sequences(scaled_data, time_steps=10)

# 🔹 Reshape for LSTM
X = X.reshape((X.shape[0], X.shape[1], 1))

# 🔹 Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

# 🔹 Build model
model = Sequential([
    LSTM(50, return_sequences=True, input_shape=(X.shape[1], 1)),
    LSTM(25),
    Dense(1, activation='sigmoid')
])

model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# 🔹 Train model
model.fit(
    X_train,
    y_train,
    epochs=25,
    batch_size=32,
    class_weight={0:1, 1:1}   # 🔥 increase importance of fault class
)

# 🔹 Save model
model.save("model/lstm_model.keras")

print("✅ Model and scaler saved successfully!")