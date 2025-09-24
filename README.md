# Simple Linear Regression Visualizer

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://aiothw1-lr.streamlit.app/)

This project is an interactive web application that visualizes simple linear regression. It allows users to intuitively understand the impact of different parameters on a linear regression model.

## Live Demo

You can access the live application here: **[https://aiothw1-lr.streamlit.app/](https://aiothw1-lr.streamlit.app/)**

## Features

-   **Interactive Controls:** Users can modify the following parameters in real-time:
    -   The number of data points.
    -   The slope `a` of the linear relationship `y = ax + b`.
    -   The level of random noise in the data.
-   **Real-time Visualization:** The application displays a scatter plot of the generated data points and the corresponding linear regression line, which updates as the parameters are changed.
-   **Outlier Detection:** The top five outliers are highlighted on the plot and listed in a table.

## Technology Stack

-   **Programming Language:** Python
-   **Web Framework:** Streamlit
-   **Libraries:**
    -   `numpy`
    -   `scikit-learn`
    -   `matplotlib`

## How to Run Locally

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Application:**
    ```bash
    streamlit run app.py
    ```
    Or simply run the `run.sh` script:
    ```bash
    sh run.sh
    ```