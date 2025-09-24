# Development Log

This log details the steps taken to complete the homework assignment.

## Step 1: Initial Setup

- Created this `log.md` file to document the development process.

## Step 2: Create `requirements.txt`

- Created the `requirements.txt` file to list the project's Python dependencies: `streamlit`, `numpy`, `scikit-learn`, and `matplotlib`.

## Step 3: Create `app.py`

- Created the main application file, `app.py`.
- Added a title to the Streamlit application.

## Step 4: Add Interactive Controls and Data Generation

- Added Streamlit sliders to the sidebar for user input:
    - Number of points
    - Slope (a)
    - Noise level
- Implemented logic to generate synthetic data using NumPy based on the user-defined parameters.

## Step 5: Implement Linear Regression and Plotting

- Added `scikit-learn` to perform linear regression on the generated data.
- Used `matplotlib` to create a scatter plot of the data points and the regression line.
- Displayed the plot in the Streamlit application.

## Step 6: Application Complete

- The core features of the application are now complete.
- The application can be run locally using the command `streamlit run app.py`.
- Further steps could include deployment to a cloud service and more detailed documentation.

## Step 7: Add Outlier Detection

- Modified `app.py` to identify and display the top five outliers.
- Calculated residuals (the difference between actual and predicted values).
- Highlighted the top five outliers on the plot.
- Added a table to display the details of the outliers.
