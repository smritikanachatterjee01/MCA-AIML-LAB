# Import necessary libraries
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load the Iris dataset
iris = load_iris()
X = iris.data
y = iris.target  # Actual labels (for comparison)
feature_names = iris.feature_names

# Convert to DataFrame for easier handling
df = pd.DataFrame(X, columns=feature_names)
print("Original Dataset (first 5 rows):")
print(df.head(), "\n")

# Standardize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply K-Means clustering
kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(X_scaled)
clusters = kmeans.labels_

# Add cluster labels to DataFrame
df['Cluster'] = clusters
print("Dataset with Cluster Labels (first 5 rows):")
print(df.head(), "\n")

# Cluster centers
print("Cluster Centers (in standardized scale):")
print(kmeans.cluster_centers_, "\n")

# Visualize clusters (using first two features)
plt.figure(figsize=(8,6))
colors = ['r', 'g', 'b']
for cluster in range(3):
    plt.scatter(df[df['Cluster'] == cluster][feature_names[0]], 
                df[df['Cluster'] == cluster][feature_names[1]], 
                label=f'Cluster {cluster}', c=colors[cluster])
plt.xlabel(feature_names[0])
plt.ylabel(feature_names[1])
plt.title('K-Means Clustering on Iris Dataset')
plt.legend()
plt.show()
