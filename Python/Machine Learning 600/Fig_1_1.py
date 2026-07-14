import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

# 1. GENERATE SAMPLE DATA
# We set a seed so the "random" noise is the same every time you run it.
np.random.seed(42)

# Create 100 points between 0 and 10. Reshape to (-1, 1) because sklearn 
# expects a 2D array (features) rather than a 1D list.
X = np.linspace(0, 10, 100).reshape(-1, 1)

# We create a target 'y' based on a sine wave. 
# We add np.random.normal (noise) to simulate real-world messy data.
y = np.sin(X).ravel() + np.random.normal(scale=0.5, size=X.shape[0])

# 2. FIT A LINEAR MODEL (UNDERFITTING)
# Why: A straight line cannot capture the curves of a sine wave.
# This model has "High Bias" because it makes a strong, wrong assumption 
# that the relationship is linear.
lin_reg = LinearRegression()
lin_reg.fit(X, y) # Training the model
y_pred_linear = lin_reg.predict(X) # Making predictions to plot later

# 3. FIT A POLYNOMIAL MODEL (OVERFITTING)
# Why: By setting degree=10, we allow the model to wiggle and bend significantly.
# It becomes so flexible that it starts following the random noise 
# rather than the underlying sine wave pattern. This is "High Variance."

# Transform our single feature (X) into 10 features (X, X^2, X^3... X^10)
poly_features = PolynomialFeatures(degree=5)
X_poly = poly_features.fit_transform(X)

# Now we apply Linear Regression to those new polynomial features.
poly_reg = LinearRegression()
poly_reg.fit(X_poly, y)
y_pred_poly = poly_reg.predict(X_poly)

# 4. PLOT RESULTS
# Visualizing makes it easy to see where the models fail.
plt.scatter(X, y, color='blue', label="Data") # The actual noisy data points

# The Green Line: Shows Underfitting. It's too "stiff" to see the curves.
plt.plot(X, y_pred_linear, color='green', label="Underfitting (Linear Model)")

# The Red Line: Shows Overfitting. It's too "jittery" because it tries 
# to touch every noisy point.
plt.plot(X, y_pred_poly, color='red', label="Overfitting (Polynomial Model)")

plt.legend()
plt.title("Overfitting vs. Underfitting")
plt.show()