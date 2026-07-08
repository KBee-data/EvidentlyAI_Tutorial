import os
import numpy as np
import pandas as pd

# Set random seed for reproducibility
np.random.seed(42)

# Generate timestamps
ref_timestamps = pd.date_range(start="2026-01-01", periods=1000, freq="h")
cur_timestamps = pd.date_range(start="2026-02-12", periods=1000, freq="h")

# Helper to generate wind farm data
def generate_wind_farm_data(timestamps, drift=False, quality_issues=False):
    n = len(timestamps)
    
    # 1. Wind speed (main driver of active power)
    if drift:
        # Shifted wind speed: higher variance and slightly lower mean (seasonal change or weather front)
        wind_speed = np.random.normal(loc=6.5, scale=4.5, size=n)
    else:
        # Reference wind speed: typical distribution
        wind_speed = np.random.normal(loc=8.0, scale=3.0, size=n)
    
    # Wind speed must be positive
    wind_speed = np.clip(wind_speed, 0.1, 25.0)
    
    # 2. Ambient temperature (seasonal drift)
    if drift:
        # Significantly warmer in the current period
        temperature = np.random.normal(loc=18.0, scale=5.0, size=n)
    else:
        temperature = np.random.normal(loc=5.0, scale=4.0, size=n)
        
    # 3. Rotor speed (highly correlated with wind speed)
    rotor_speed = wind_speed * 1.5 + np.random.normal(loc=0, scale=0.5, size=n)
    rotor_speed = np.clip(rotor_speed, 0, 30.0)
    
    # 4. Grid voltage (normally very stable around 400V)
    grid_voltage = np.random.normal(loc=400.0, scale=2.0, size=n)
    
    # 5. Active Power (target variable in kW, non-linear power curve relation to wind speed)
    # P = 0.5 * rho * A * v^3 * Cp (simplified power curve: active power is 0 below 3m/s, cubic up to 12m/s, then flat rated power)
    active_power = np.zeros(n)
    for i in range(n):
        v = wind_speed[i]
        if v < 3.0:
            active_power[i] = 0.0
        elif v <= 12.0:
            # cubic growth
            active_power[i] = 2000.0 * ((v - 3.0) / 9.0) ** 3
        else:
            # rated power (2000 kW) with some noise
            active_power[i] = 2000.0 + np.random.normal(0, 20.0)
    active_power = np.clip(active_power, 0, 2100.0)
    
    df = pd.DataFrame({
        "timestamp": timestamps,
        "wind_speed": wind_speed,
        "wind_direction": np.random.uniform(0, 360, size=n),
        "temperature": temperature,
        "rotor_speed": rotor_speed,
        "grid_voltage": grid_voltage,
        "active_power": active_power
    })
    
    # Inject quality issues in Current dataset if requested
    if quality_issues:
        # A. Missing values in temperature (sensor dropout) - 8% missing
        temp_missing_idx = np.random.choice(n, size=80, replace=False)
        df.loc[temp_missing_idx, "temperature"] = np.nan
        
        # B. Out-of-range anomalies in grid voltage (voltage spikes/drops due to grid instability)
        voltage_anomaly_idx = np.random.choice(n, size=5, replace=False)
        df.loc[voltage_anomaly_idx, "grid_voltage"] = [999.0, -10.0, 0.0, 850.0, np.nan]
        
        # C. Infinite value/extreme outlier in rotor_speed (sensor glitch)
        df.loc[12, "rotor_speed"] = 999.9
        
    return df

# Create data directories
os.makedirs("data", exist_ok=True)

# Generate and save Reference (training baseline)
ref_df = generate_wind_farm_data(ref_timestamps, drift=False, quality_issues=False)
ref_df.to_csv("data/wind_farm_reference.csv", index=False)
print("Reference data generated: data/wind_farm_reference.csv")

# Generate and save Current (production monitoring)
cur_df = generate_wind_farm_data(cur_timestamps, drift=True, quality_issues=True)
cur_df.to_csv("data/wind_farm_current.csv", index=False)
print("Current data generated: data/wind_farm_current.csv")
