import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned dataset
df = pd.read_csv('cleaned_marketing_campaign.csv')

# Select the RFM features for clustering
X = df[['Recency', 'Total_Purchases', 'Total_Spend']]

# Standardize the data to ensure each feature contributes equally to the clustering
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Based on the elbow plot, choose a number of clusters (e.g., 3, 4, or 5)
# Let's assume K=4 for this example, a common choice for this kind of data.
optimal_k = 4
kmeans = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
df['Segment'] = kmeans.fit_predict(X_scaled)

# Display the size of each segment
print("Customer Segment Sizes:")
print(df['Segment'].value_counts())     

# Calculate the mean values of the RFM features for each segment
segment_analysis = df.groupby('Segment')[['Recency', 'Total_Purchases', 'Total_Spend']].mean().sort_values(by='Total_Spend', ascending=False)
print("\nSegment Characterization (Average RFM Values):")
print(segment_analysis.to_markdown(numalign="left", stralign="left"))

# Optional: Add other key attributes to your analysis
other_metrics = df.groupby('Segment')[['Income', 'Kidhome', 'Teenhome', 'NumWebVisitsMonth']].mean()
print("\nAdditional Segment Metrics:")
print(other_metrics.to_markdown(numalign="left", stralign="left"))