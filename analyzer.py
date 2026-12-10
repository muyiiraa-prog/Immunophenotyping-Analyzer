import pandas as pd

data = pd.read_csv("sample_data.csv")

print("IMMUNOPHENOTYPING REPORT")
print("-" * 30)

for _, row in data.iterrows():

    ratio = row["CD4"] / row["CD8"]

    if ratio < 1:
        status = "Low CD4 Ratio"
    else:
        status = "Normal"

    print(f"\nSample: {row['Sample']}")
    print(f"CD4 Count: {row['CD4']}")
    print(f"CD8 Count: {row['CD8']}")
    print(f"CD4/CD8 Ratio: {ratio:.2f}")
    print(f"Status: {status}")
