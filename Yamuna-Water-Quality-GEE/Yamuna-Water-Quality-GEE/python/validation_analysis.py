import os
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Yamuna Water Quality Validation
# -------------------------------

# Create required folders
os.makedirs("outputs", exist_ok=True)
os.makedirs("screenshots", exist_ok=True)

# Load CPCB sample data
data_path = "data/cpcb_yamuna_mathura.csv"
df = pd.read_csv(data_path)

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

print("\nCPCB Water Quality Dataset")
print(df)

# -------------------------------
# Pollution Classification
# -------------------------------

def classify_bod(bod):
    if bod < 10:
        return "Low Pollution"
    elif bod < 25:
        return "Moderate Pollution"
    else:
        return "High Pollution"

df["Pollution_Level"] = df["BOD"].apply(classify_bod)

# Water Quality Score
# Higher BOD/COD/NDTI = poor quality
# Higher DO = better quality

df["Water_Quality_Risk_Score"] = (
    (df["BOD"] / df["BOD"].max()) * 0.35 +
    (df["COD"] / df["COD"].max()) * 0.25 +
    (df["NDTI"] / df["NDTI"].max()) * 0.25 +
    ((df["DO"].max() - df["DO"]) / df["DO"].max()) * 0.15
)

def classify_risk(score):
    if score < 0.45:
        return "Low Risk"
    elif score < 0.70:
        return "Medium Risk"
    else:
        return "High Risk"

df["Risk_Category"] = df["Water_Quality_Risk_Score"].apply(classify_risk)

print("\nPollution Classification")
print(df[["Date", "BOD", "COD", "DO", "NDTI", "Pollution_Level", "Risk_Category"]])

# -------------------------------
# Correlation Analysis
# -------------------------------

correlation = df[["BOD", "COD", "DO", "pH", "NDTI", "Water_Quality_Risk_Score"]].corr()

print("\nCorrelation Matrix")
print(correlation)

correlation.to_csv("outputs/correlation_matrix.csv")

# -------------------------------
# Save Final CSV
# -------------------------------

df.to_csv("outputs/validated_pollution_results.csv", index=False)

# -------------------------------
# Graph 1: NDTI vs BOD
# -------------------------------

plt.figure(figsize=(8, 5))
plt.scatter(df["NDTI"], df["BOD"])
plt.xlabel("Satellite-derived NDTI")
plt.ylabel("CPCB BOD")
plt.title("Validation: NDTI vs BOD")
plt.grid(True)
plt.savefig("outputs/ndti_vs_bod.png", dpi=300, bbox_inches="tight")
plt.show()

# -------------------------------
# Graph 2: NDTI vs DO
# -------------------------------

plt.figure(figsize=(8, 5))
plt.scatter(df["NDTI"], df["DO"])
plt.xlabel("Satellite-derived NDTI")
plt.ylabel("CPCB Dissolved Oxygen")
plt.title("Validation: NDTI vs DO")
plt.grid(True)
plt.savefig("outputs/ndti_vs_do.png", dpi=300, bbox_inches="tight")
plt.show()

# -------------------------------
# Graph 3: Water Quality Risk Score
# -------------------------------

plt.figure(figsize=(9, 5))
plt.plot(df["Date"], df["Water_Quality_Risk_Score"], marker="o")
plt.xlabel("Date")
plt.ylabel("Risk Score")
plt.title("Water Quality Risk Score Over Time")
plt.grid(True)
plt.xticks(rotation=45)
plt.savefig("outputs/water_quality_risk_score.png", dpi=300, bbox_inches="tight")
plt.show()

# -------------------------------
# Graph 4: BOD, COD, DO Trend
# -------------------------------

plt.figure(figsize=(9, 5))
plt.plot(df["Date"], df["BOD"], marker="o", label="BOD")
plt.plot(df["Date"], df["COD"], marker="o", label="COD")
plt.plot(df["Date"], df["DO"], marker="o", label="DO")
plt.xlabel("Date")
plt.ylabel("Value")
plt.title("CPCB Water Quality Parameter Trends")
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.savefig("outputs/water_quality_trends.png", dpi=300, bbox_inches="tight")
plt.show()

print("\nFiles generated successfully inside outputs folder:")
print("1. validated_pollution_results.csv")
print("2. correlation_matrix.csv")
print("3. ndti_vs_bod.png")
print("4. ndti_vs_do.png")
print("5. water_quality_risk_score.png")
print("6. water_quality_trends.png")