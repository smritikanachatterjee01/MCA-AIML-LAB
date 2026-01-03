# Import necessary libraries
import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
import matplotlib.pyplot as plt

# Load the Iris dataset
iris = load_iris()
X = iris.data
y = iris.target
feature_names = iris.feature_names
target_names = iris.target_names

# Convert to DataFrame for easier handling
df = pd.DataFrame(X, columns=feature_names)
df['Target'] = y
print("Original Dataset (first 5 rows):")
print(df.head(), "\n")

# Standardize the features (optional but recommended)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply LDA
lda = LDA(n_components=2)  # reduce to 2 linear discriminants
X_lda = lda.fit_transform(X_scaled, y)

# Create a DataFrame with linear discriminants
df_lda = pd.DataFrame(X_lda, columns=['LD1', 'LD2'])
df_lda['Target'] = y
print("LDA Result (first 5 rows):")
print(df_lda.head(), "\n")

# Explained variance ratio (how much of class separation is explained)
print("Explained Variance Ratio of Linear Discriminants:")
print(lda.explained_variance_ratio_, "\n")

# Plot the LDA result
plt.figure(figsize=(8,6))
for target, color in zip([0, 1, 2], ['r', 'g', 'b']):
    plt.scatter(df_lda[df_lda['Target'] == target]['LD1'], 
                df_lda[df_lda['Target'] == target]['LD2'], 
                label=target_names[target], c=color)
plt.xlabel('Linear Discriminant 1')
plt.ylabel('Linear Discriminant 2')
plt.title('LDA of Iris Dataset')
plt.legend()
plt.show()
