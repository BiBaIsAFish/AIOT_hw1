# Project Development Steps

This document outlines the steps taken to develop the Simple Linear Regression Visualizer application.

## Step 1: Planning and Setup

-   **Initial Idea:** The project started with the idea of creating an interactive tool to visualize simple linear regression, based on the requirements in `ref/idea.md`.
-   **Project Plan:** A detailed `project_plan.md` was created to outline the project's goals, features, technology stack, and development process, following the CRISP-DM methodology.
-   **Logging:** A `log.md` file was created to keep a record of each development step.

## Step 2: Environment and Dependencies

-   **Dependencies:** A `requirements.txt` file was created to list all the necessary Python libraries for the project: `streamlit`, `numpy`, `scikit-learn`, and `matplotlib`.

## Step 3: Application Scaffolding

-   **Main Application File:** The main application file, `app.py`, was created.
-   **Initial Title:** A title was added to the Streamlit application to give it a clear identity.

## Step 4: Core Feature Implementation

-   **Interactive Controls:** Streamlit's sidebar was used to add sliders for user input, allowing users to control:
    -   The number of data points.
    -   The slope `a` of the linear relationship.
    -   The amount of noise in the data.
-   **Data Generation:** Logic was implemented using `numpy` to synthetically generate data based on the user's input.

## Step 5: Modeling and Visualization

-   **Linear Regression:** The `scikit-learn` library was used to implement a simple linear regression model that trains on the generated data.
-   **Plotting:** `matplotlib` was used to create a scatter plot of the data points and to draw the regression line based on the model's predictions.
-   **Display:** The generated plot was displayed in the Streamlit application.

## Step 6: Finalization

-   **Running the Application:** A `run.sh` script was created to simplify the process of installing dependencies and running the application.
-   **Documentation:** This `steps.md` and a `README.md` were created to provide clear instructions and information about the project.

## Step 7: Deployment

-   **Push to GitHub:** The project was pushed to a GitHub repository.
-   **Streamlit Community Cloud:** The application was deployed using the Streamlit Community Cloud platform.
    -   Connected the GitHub repository to Streamlit Cloud.
    -   Configured the deployment to use the `main` branch and the `app.py` file.
-   **URL Customization:** The default Streamlit URL was updated to a more descriptive one: `https://aiothw1-lr.streamlit.app/`.
-   **Update README:** The `README.md` was updated to include the live application link and a Streamlit badge.
