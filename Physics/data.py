import matplotlib.pyplot as plt
import pandas as pd
import math
df = pd.read_excel(r"C:\Users\Student8\Desktop\other\Physics\Windmills.xlsx", sheet_name="Windmills")

resistance = 38 # amount of load an appliance contains
df = df.rename(columns={
    "Gr - Gear Ratio": "Gr",
    "U - Windspeed at mill height (m/s)": "U",
    "TSR - Tip Speed Ratio": "TSR",
    "Ur - Recorded Wind Speed (m/s)": "Ur",
    "Hr - Height Wind Speed Recorded At (m)": "Hr",
    "H - Height of Windmill (m)": "H",
    "D - Diameter of Windmill (m)": "D",
    "α - Power Law Exponent": "alpha",
})


U = df["Ur"] * (df["H"] / df["Hr"]) ** df["alpha"]
rpm = df["Gr"] * 60 * df["TSR"] * U / (math.pi * df["D"])

df["RPM"] = rpm

valid = df["RPM"].between(60, 522) # takes all experimental data and ignores the rest

df["v"] = float("nan")
df.loc[valid, "v"] = (0.0003123635 * df.loc[valid, "RPM"] - 0.0014873) # formula for calculating voltage

# Calculate current and power
df["i"] = df["v"] / resistance
df["p"] = (df["v"] ** 2) / resistance

# Display calculated values
print("Voltages:")
print(df["v"].to_list())

print("Powers:")
print(df["p"].to_list())

# Calculate averages using valid predictions only
avg_v = df.loc[valid, "v"].mean()
avg_p = df.loc[valid, "p"].mean()

print("Valid windmills:", valid.sum())
print("Outside experimental range:", (~valid).sum())

print("Average voltage:", avg_v)
print("Average power:", avg_p)


#drawing the graphs
plt.hist(df["v"], bins=20, edgecolor="black")
plt.axvline(avg_v, color="red", linestyle="--",label=f"Average = {avg_v:.3f} V")
plt.xlabel("Voltage (V)")
plt.ylabel("Frequency")
plt.title("Voltage produced across the windmills")
plt.legend()
plt.show()

plt.hist(df["p"], bins=20, edgecolor="black")
plt.axvline(avg_p, color="red", linestyle="--",label=f"Average = {avg_p:.3f} W")
plt.xlabel("Power (W)")
plt.ylabel("Frequency")
plt.title("Power produced across the windmills")
plt.legend()
plt.show()

