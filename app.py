import streamlit as st
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

st.title("Simple Linear Regression Visualizer")

# Interactive controls
st.sidebar.header("Parameters")
num_points = st.sidebar.slider("Number of points", 5, 500, 100)
a = st.sidebar.slider("Slope (a)", -5.0, 5.0, 2.5)
noise = st.sidebar.slider("Noise", 0.0, 10.0, 1.0)

# Data generation
X = np.linspace(0, 10, num_points).reshape(-1, 1)
y = a * X.squeeze() + np.random.normal(0, noise, num_points)

# Model training
model = LinearRegression()
model.fit(X, y)
y_pred = model.predict(X)

# Outlier detection
residuals = np.abs(y - y_pred)
outlier_indices = np.argsort(residuals)[-5:]

# Plotting
fig, ax = plt.subplots()
ax.scatter(X, y, label="Data points")
ax.plot(X, y_pred, color='red', linewidth=2, label="Regression line")
ax.scatter(X[outlier_indices], y[outlier_indices], color='red', s=100, label='Top 5 Outliers', edgecolors='black')
ax.set_xlabel("X")
ax.set_ylabel("y")
ax.legend()

st.pyplot(fig)

# Display outliers
st.subheader("Top 5 Outliers")
outlier_data = {
    'X': X.squeeze()[outlier_indices],
    'Y': y[outlier_indices],
    'Residual': residuals[outlier_indices]
}
st.table(outlier_data)
