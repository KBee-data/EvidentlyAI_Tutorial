# Exercise 1: Identifying Data Drift and Quality Issues in Wind Power Forecasting

## 🎯 Learning Objectives
By the of this exercise, you will be able to:
1. Load and format datasets for comparison using Evidently AI.
2. Generate an Evidently **Report** combining data drift and data quality analyses.
3. Export interactive HTML dashboards to share with business stakeholders.
4. Analyze drift and quality metrics to diagnose real-world ML model degradation.

---

## 📖 Scenario: GreenGrid Analytics
You are an AI Engineer at **GreenGrid Analytics**. One of your clients owns several wind farms across Europe. Every morning, your predictive model estimates the energy production (Active Power in kW) for the next 24 hours. These forecasts are used for:
*   Estimating expected grid revenue (Finance department).
*   Planning electricity distribution (Grid operators).

Recently, grid operators have complained that the forecasts are less reliable. Before retraining the model, you must determine:
1. Has the incoming operational data changed compared to the historical data the model was trained on? (**Data Drift**)
2. Are there glitches or failures in the telemetry sensors? (**Data Quality**)

---

## 📁 Datasets
You have two datasets in the `data/` directory:
1.  **`data/wind_farm_reference.csv`**: Historical baseline data (training data).
2.  **`data/wind_farm_current.csv`**: Live operational data from the last few weeks (production monitoring).

Both datasets contain the following columns:
*   `timestamp`: Hourly timestamp.
*   `wind_speed`: Measured wind speed (m/s) — the primary driver of active power.
*   `wind_direction`: Wind direction (degrees).
*   `temperature`: Ambient temperature (°C).
*   `rotor_speed`: Rotation speed of the wind turbine blades (rpm).
*   `grid_voltage`: Voltage of the grid connection point (normally stable around 400V).
*   `active_power`: Generated power (kW) — this is the target variable.

---

## 🚀 Tasks

### Step 1: Setup and Loading Data
Create a Python script named `monitor_wind_farm.py`. Write code to:
1. Import `pandas` and the core components of `evidently`.
2. Load the two CSV datasets into Pandas DataFrames.
3. Verify that the columns match.

> 🔍 **Hint**: Since Evidently compares two distributions, you need a **Reference** dataset (historical baseline) and a **Current** dataset (new production data).

### Step 2: Designing the Evidently Report
You need to generate an interactive HTML report containing two main views:
1. **Data Drift**: To see if the statistical distribution of features (like wind speed) has changed.
2. **Data Quality**: To check for missing values, out-of-bounds metrics, or sensor malfunctions.

Use the Evidently documentation or autocomplete to find the presets:
*   `DataDriftPreset`
*   `DataSummaryPreset`

Combine these two presets into a single Evidently `Report`.

> 💡 **Tip**: To create a report in Evidently, you instantiate the `Report` class and pass a list of metrics/presets:
> ```python
> from evidently import Report
> from evidently.presets import DataDriftPreset, DataSummaryPreset
> 
> report = Report(metrics=[
>     # Add your presets here
> ])
> ```


### Step 3: Run and Export
1. Run the report on your reference and current dataframes using the `.run()` method.
2. Save the resulting output as an interactive HTML file named `wind_farm_drift_report.html` using `.save_html()`.
3. (Optional) Print the results in JSON format in your terminal using `.json()` to see how it can be parsed programmatically.

### Step 4: Diagnostic & Business Impact Report (Deliverable)
Open `wind_farm_drift_report.html` in your web browser. Analyze the charts, stats, and tables, then write a short diagnostic memo (approx. 200-300 words) addressing the following points:

1.  **Technical Diagnosis (What the report means)**:
    *   **Data Quality**: Identify columns with missing values (`NaN`) or infinite values. Explain which sensors appear to be malfunctioning (e.g., in `temperature` or `grid_voltage`) and what physical telemetry issues they represent (e.g., sensor dropout, power spikes).
    *   **Data Drift**: Specify which features have drifted. By looking at the distribution graphs for `wind_speed` and `temperature`, explain how the weather patterns changed from the training period (Reference) to the operational period (Current). What statistical test did Evidently use by default here?
2.  **Business & Operational Impact (What is at stake for the company)**:
    *   **Grid Stability**: Wind power forecasts are critical for grid balance. If our model over-forecasts generation, what are the consequences for grid operators? What if we under-forecast?
    *   **Financial Impact**: GreenGrid's client uses these forecasts to sell energy on the day-ahead market. If the forecasts are inaccurate due to drift or bad sensor data, how does this affect client revenue (e.g., market penalties, missed trading opportunities)?
3.  **Action Plan**:
    *   Based on your findings, what are the next steps? Should the team immediately retrain the ML model? Why or why not? (Hint: Can a model learn from corrupted/missing sensor inputs?)

