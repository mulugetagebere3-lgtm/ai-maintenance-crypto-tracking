import pandas as pd
import joblib
import time
import os

# Load the trained predictive maintenance model
try:
    model = joblib.load('maintenance_model.pkl')
except:
    print("Warning: maintenance_model.pkl not found. Running in simulation mode.")
    model = None

def predict_status(air, proc, speed, torque, wear):
    if model is None:
        return "✅ NORMAL"
    data = pd.DataFrame([[air, proc, speed, torque, wear]],
                        columns=['Air temperature [K]', 'Process temperature [K]', 'Rotational speed [rpm]', 'Torque [Nm]', 'Tool wear [min]'])
    prediction = model.predict(data)
    return "⚠️ FAILURE" if prediction[0] == 1 else "✅ NORMAL"

# Simulation test scenarios for sensors
test_scenarios = [
    [298.1, 308.6, 1551, 42.8, 0],   # Normal case
    [302.5, 312.1, 1300, 65.0, 200], # High Torque & Wear case
    [295.0, 305.0, 2800, 10.0, 5]    # High Speed case
]

os.system('clear')
print("=== RASPBERRY PI 5: REAL-TIME MAINTENANCE MONITOR ===")
print("Status: Monitoring Machine Sensors...\n")

# Run through the simulation scenarios
for i, scenario in enumerate(test_scenarios):
    status = predict_status(*scenario)
    print(f"Scenario {i+1}: Temp: {scenario[0]}K | Speed: {scenario[2]}rpm | Torque: {scenario[3]}Nm -> Result: {status}")
    time.sleep(1)

