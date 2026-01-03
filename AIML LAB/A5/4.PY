# Import libraries
import numpy as np
import matplotlib.pyplot as plt
from sklearn.svm import SVR
from sklearn.metrics import mean_squared_error, r2_score

# Generate synthetic dataset (non-linear)
np.random.seed(42)
X = np.sort(5 * np.random.rand(100, 1), axis=0)  # feature
y = np.sin(X).ravel() + np.random.randn(100) * 0.1  # target with noise

# Train SVR models with different kernels
svr_rbf = SVR(kernel='rbf', C=100, gamma=0.1, epsilon=0.1)   # RBF kernel
svr_lin = SVR(kernel='linear', C=100, epsilon=0.1)           # Linear kernel
svr_poly = SVR(kernel='poly', C=100, degree=2, epsilon=0.1)  # Polynomial kernel

# Fit models
svr_rbf.fit(X, y)
svr_lin.fit(X, y)
svr_poly.fit(X, y)

# Predictions
y_rbf = svr_rbf.predict(X)
y_lin = svr_lin.predict(X)
y_poly = svr_poly.predict(X)

# Evaluate best model (RBF usually best for non-linear)
print("RBF Kernel Performance:")
print("MSE:", mean_squared_error(y, y_rbf))
print("R² Score:", r2_score(y, y_rbf))

# Plot results
plt.scatter(X, y, color='black', label='Actual Data', alpha=0.6)
plt.plot(X, y_rbf, color='red', label='SVR with RBF kernel')
plt.plot(X, y_lin, color='blue', label='SVR with Linear kernel')
plt.plot(X, y_poly, color='green', label='SVR with Polynomial kernel (deg=2)')
plt.xlabel("X")
plt.ylabel("y")
plt.title("Support Vector Regression")
plt.legend()
plt.show()
