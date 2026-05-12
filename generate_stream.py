import numpy as np
import time

def sensor_stream():
    temp = 25
    
    while True:
        temp += np.random.normal(0, 0.5)

        # Inject fault pattern occasionally
        if np.random.rand() < 0.05:
            temp += np.random.uniform(5, 10)

        yield round(temp, 2)
        time.sleep(1)   # 1 second interval