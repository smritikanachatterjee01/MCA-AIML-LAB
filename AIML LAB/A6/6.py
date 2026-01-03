# Import necessary libraries
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import DBSCAN

# Create synthetic dataset
X, _ = make_blobs(n_samples=300, centers=3, cluster_std=0.6, random_state=42)

# Standardize the dataset
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply DBSCAN algorithm
dbscan = DBSCAN(eps=0.5, min_samples=5)
clusters = dbscan.fit_predict(X_scaled)

# Print cluster labels (-1 indicates noise points)
print("Cluster labels (first 20 points):")
print(clusters[:20], "\n")

# Visualize the clusters
plt.figure(figsize=(8,6))
unique_clusters = np.unique(clusters)
colors = [plt.cm.Spectral(each) for each in np.linspace(0, 1, len(unique_clusters))]

for cluster, color in zip(unique_clusters, colors):
    class_member_mask = (clusters == cluster)
    if cluster == -1:
        # Black color for noise
        color = [0, 0, 0, 1]
    plt.scatter(X_scaled[class_member_mask, 0], X_scaled[class_member_mask, 1], 
                c=[color], label=f'Cluster {cluster}', edgecolors='k')

plt.title("DBSCAN Clustering")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.legend()
plt.show()
