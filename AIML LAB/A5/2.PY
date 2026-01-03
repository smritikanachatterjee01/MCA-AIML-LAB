# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset (California Housing dataset)
data = fetch_california_housing(as_frame=True)
X = data.data   # Features
y = data.target # Target (house value)

# Convert to DataFrame for clarity
df = pd.DataFrame(X, columns=data.feature_names)
df['HouseValue'] = y

print("First 5 rows of dataset:")
print(df.head())

# Split dataset (70% training, 30% testing)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Create Linear Regression model
lin_reg = LinearRegression()

# Train the model
lin_reg.fit(X_train, y_train)

# Predict on test data
y_pred = lin_reg.predict(X_test)

# Evaluate model
print("\nModel Coefficients:", lin_reg.coef_)
print("Intercept:", lin_reg.intercept_)
print("\nMean Squared Error (MSE):", mean_squared_error(y_test, y_pred))
print("R² Score:", r2_score(y_test, y_pred))

# Plot Actual vs Predicted values
plt.figure(figsize=(6,6))
plt.scatter(y_test, y_pred, alpha=0.6, color="blue")
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')
plt.xlabel("Actual House Value")
plt.ylabel("Predicted House Value")
plt.title("Linear Regression - Actual vs Predicted")
plt.show()
