import pandas as pd
import datetime

file_path = 'UCS-Satellite-Database 5-1-2023.xlsx'
df = pd.read_excel(file_path)

# 2. 10 Essentıal columns that I need
cols_to_keep = [
    'Current Official Name of Satellite',
    'Country of Operator/Owner',
    'Users',
    'Purpose',
    'Class of Orbit',
    'Perigee (km)',
    'Apogee (km)',
    'Launch Mass (kg.)',
    'Date of Launch',
    'Expected Lifetime (yrs.)'
]
df_subset = df[cols_to_keep].copy()

# 3. Cleanıng the numeric columns (convert to numbers, handle commas)
numeric_cols = ['Perigee (km)', 'Apogee (km)', 'Launch Mass (kg.)', 'Expected Lifetime (yrs.)']
for col in numeric_cols:
    df_subset[col] = pd.to_numeric(df_subset[col], errors='coerce')

# 4. Cleanıng the Date column
df_subset['Date of Launch'] = pd.to_datetime(df_subset['Date of Launch'], errors='coerce')

# 5. REMOVE NULLS: Delete any row with blank/NaN in these specific columns
df_clean = df_subset.dropna().copy()

# 6. Since the nulls are dropped, guaranteed to have dates and lifetimes
current_year = 2026 # Reference year for the 2025/26 assessment

def determine_status(row):
    launch_year = row['Date of Launch'].year
    lifetime = row['Expected Lifetime (yrs.)']
    if (launch_year + lifetime) < current_year:
        return "Inactive (Archaeology)"
    else:
        return "Active"

df_clean['Satellite Status'] = df_clean.apply(determine_status, axis=1)


print(f"Original Row Count: {len(df)}")
print(f"Final Cleaned Row Count: {len(df_clean)}")
print(f"Final Column Count: {len(df_clean.columns)}")


df_clean.to_csv('Master_Cleaned_Satellite_Data.csv', index=False)