# Import libraries
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt

# Load dataset (Iris dataset)
iris = load_iris()
X = iris.data   # Features
y = iris.target # Labels

# Convert to DataFrame for clarity
df = pd.DataFrame(X, columns=iris.feature_names)
df['species'] = y

print("First 5 rows of dataset:")
print(df.head())

# Split dataset into Training (70%) and Testing (30%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Create Decision Tree Classifier
clf = DecisionTreeClassifier(criterion="entropy", random_state=42)

# Train the model
clf.fit(X_train, y_train)

# Test the model
y_pred = clf.predict(X_test)

# Evaluate accuracy
from sklearn.metrics import accuracy_score, classification_report

print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred, target_names=iris.target_names))

# Plot the Decision Tree
plt.figure(figsize=(12,8))
plot_tree(clf, filled=True, feature_names=iris.feature_names, class_names=iris.target_names)
plt.show()
