import streamlit as st
import pandas as pd
import joblib

# Load Assets
@st.cache_resource
def load_assets():
    scaler = joblib.load('scaler.joblib')
    model = joblib.load('final_model.joblib')
    return scaler, model

scaler, model = load_assets()

# Title
st.title("🏡 California Real Estate Price Predictor")

# Sidebar Header
st.sidebar.header("User Input Features")

# User Input Function
def user_input_features():

    house_age = st.sidebar.slider(
        'House Age (years)',
        1, 52, 25
    )

    median_income = st.sidebar.number_input(
        'Median Income',
        1.0, 15.0, 3.5, 0.1
    )

    avg_rooms = st.sidebar.number_input(
        'Average Rooms',
        2.0, 10.0, 5.0, 0.5
    )

    avg_bedrooms = st.sidebar.number_input(
        'Average Bedrooms',
        1.0, 5.0, 1.0, 0.5
    )

    population = st.sidebar.number_input(
        'Population',
        500, 5000, 1500, 100
    )

    avg_occupancy = st.sidebar.number_input(
        'Average Occupancy',
        1.0, 10.0, 2.5, 0.25
    )

    latitude = st.sidebar.number_input(
        'Latitude',
        32.0, 42.0, 35.6, 0.1
    )

    longitude = st.sidebar.number_input(
        'Longitude',
        -124.0, -114.0, -119.5, 0.1
    )

    data = {
    'House_Age': house_age,
    'Median_Income': median_income,
    'Avg_Rooms': avg_rooms,
    'Avg_Bedrooms': avg_bedrooms,
    'Population_Count': population,
    'Avg_Occupancy': avg_occupancy,
    'Latitude': latitude,
    'Longitude': longitude
}

    return data

# Get Inputs
user_inputs = user_input_features()

# Show Inputs
# st.subheader("User Input Values")
# st.write(user_inputs)

# --- NEW CODE STARTS HERE ---

# --- Prepare User Inputs for the Model ---

# Convert the user's input dictionary into a pandas DataFrame.
# The first argument is the dictionary of data.
# The `index=[0]` argument is crucial; it tells pandas to create a DataFrame with a single row.
input_df = pd.DataFrame(user_inputs, index=[0])

# --- Feature Engineering: A Critical Step! ---
# Remember the Feature Engineering step in your notebook? You created new features
# like 'rooms_per_person' and 'bedrooms_per_room'.
# Your model was trained with these features, so you MUST create them for the new
# input data as well, using the exact same calculations.

# Create the 'rooms_per_person' feature.
# We add a small check to avoid division by zero, a good robust practice.
if input_df['Population_Count'][0] > 0:
    input_df['rooms_per_person'] = input_df['Avg_Rooms'][0] / input_df['Population_Count'][0]
else:
    # If population is zero, this ratio is undefined. We can set it to 0 or another sensible default.
    input_df['rooms_per_person'] = 0

# Create the 'bedrooms_per_room' feature.
if input_df['Avg_Rooms'][0] > 0:
    input_df['Bedrooms_per_room'] = input_df['Avg_Bedrooms'][0] / input_df['Avg_Rooms'][0]
else:
    input_df['Bedrooms_per_room'] = 0

# It's important to ensure the final DataFrame has its columns in the exact same order
# as the one used for training the model. Let's define that order.
# You can get this from your original notebook (e.g., from X.columns).
final_feature_order = [
    'Median_Income',
    'House_Age',
    'Avg_Rooms',
    'Avg_Bedrooms',
    'Population_Count',
    'Avg_Occupancy',
    'Latitude',
    'Longitude',
    'rooms_per_person',
    'Bedrooms_per_room'
]

# Reorder the columns of our input DataFrame to match the training data.
input_df = input_df[final_feature_order]

# --- Display the Final Prepared Data ---
# This is great for debugging and for showing the user the final data
# that is being fed into the model.
st.subheader('Final Input Features for Prediction')
st.write(input_df)


# The `st.button()` function returns True when the button is clicked.
# We use this to create a conditional block of code.
if st.button('Predict Price'):
    # Step 1: Scale the user's input data.
    scaled_input = scaler.transform(input_df)
    # st.subheader('Scaled Input Features')
    # st.write("There are the features after Scaling, which will be fed to the model:")
    # st.write(scaled_input)
    # st.write("Next Step: New Predivtion using the model.")
    # Step 2: Make a prediction using the loaded model.
    prediction = model.predict(scaled_input)
    predicted_price = prediction[0]
    # st.write("------")
    # st.write(f"The raw prediction value from the model is:{predicted_price}")
    # st.write("This value will be formatted and displayed nicely in the final step.")
    #  First, convert the model's output (in hundreds of thousands) to an actual dollar value.
    final_price = predicted_price * 100000

    # Use st.success() to display the result in a visually appealing green box.
    # We use an f-string to format the output nicely.
    #   - The '$' sign is added for currency.
    #   - The {final_price:,.0f} part is a format specifier:
    #     - `:` starts the format spec.
    #     - `,` adds a comma as a thousands separator.
    #     - `.0f` formats the number as a float with zero decimal places.
    st.success(f'The predicted median house price is: ${final_price:,.0f}')
