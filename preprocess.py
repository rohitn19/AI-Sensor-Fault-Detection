import numpy as np
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()

def scale_data(data):
    return scaler.fit_transform(data)

def create_sequences(data, time_steps=10):
    X, y = [], []
    for i in range(len(data) - time_steps):
        X.append(data[i:i+time_steps, 0])
        y.append(data[i+time_steps, 1])
    return np.array(X), np.array(y)