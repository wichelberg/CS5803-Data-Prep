import pandas as pd
import numpy as np
import os
from sklearn.preprocessing import RobustScaler
from sklearn.cluster import KMeans

# Load dataset
file_path = 'Master_Cleaned_Satellite_Data.csv'
df = pd.read_csv(file_path)

# Select features for clustering
features = df[['Launch Mass (kg.)', 'Expected Lifetime (yrs.)']].copy()

# Scale features
scaler = RobustScaler()
X_scaled = scaler.fit_transform(features)

# Apply KMeans
np.random.seed(42)
kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
df['Risk Cluster (raw)'] = kmeans.fit_predict(X_scaled)

# Determine risk levels based on cluster means
cluster_means = df.groupby('Risk Cluster (raw)')[['Launch Mass (kg.)', 'Expected Lifetime (yrs.)']].mean()
cluster_means['score'] = cluster_means['Launch Mass (kg.)'] * cluster_means['Expected Lifetime (yrs.)']
rank = cluster_means['score'].rank()

label_map = {
    int(idx): ('High Risk' if r == 1 else 'Medium Risk' if r == 2 else 'Low Risk')
    for idx, r in rank.items()
}

df['Risk Cluster'] = df['Risk Cluster (raw)'].map(label_map)
df = df.drop(columns=['Risk Cluster (raw)'])

# Save to the same directory
output_filename = 'Master_Cleaned_Satellite_Data_Clustered.csv'
output_path = os.path.join(os.path.dirname(os.path.abspath(file_path)), output_filename)

df.to_csv(output_path, index=False)

print(f"File saved to: {output_path}")
print("\nCluster Distribution:")
print(df['Risk Cluster'].value_counts())