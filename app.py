import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Car Price Prediction", page_icon="🚗", layout="centered")

st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(180deg, #0b1720 0%, #10253a 45%, #122b42 100%);
        color: #f5f7fb;
    }
    .stApp {
        color: #f5f7fb;
    }
    .css-18e3th9, .css-1d391kg {
        background: rgba(16, 37, 58, 0.92);
        border: 1px solid rgba(255, 255, 255, 0.08);
        box-shadow: 0 18px 45px rgba(0, 0, 0, 0.4);
        border-radius: 20px;
    }
    .stButton>button {
        background-color: #1f76a1;
        color: #ffffff;
        border: none;
    }
    .stButton>button:hover {
        background-color: #176387;
    }
    .css-1v0mbdj.e1fqkh3o3 {
        color: #f5f7fb;
    }
    .css-1v0mbdj.e1fqkh3o3 h1 {
        color: #ffffff;
    }
    .stMarkdown, .stText, .stSelectbox, .stNumberInput {
        color: #f5f7fb;
    }
    .css-1q8dd3e.edgvbvh3 {
        color: #f5f7fb;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

model = joblib.load("models/car_price_prediction_model.pkl")
brand_encoder=joblib.load("models/brand_encoder.pkl")
model_encoder=joblib.load("models/model_encoder.pkl")
fuel_type_encoder=joblib.load("models/fuel_type_encoder.pkl")
transmission_encoder=joblib.load("models/transmission_encoder.pkl")
owner_type_encoder=joblib.load("models/owner_type_encoder.pkl")



st.title("🚗 Car Price Prediction")

brand = st.selectbox(
    "Brand",
    [None] + list(brand_encoder.classes_),
    format_func=lambda x: "Select Brand" if x is None else x,
    key='brand'
)
model_name = st.selectbox(
    "Model",
    [None] + list(model_encoder.classes_),
    format_func=lambda x: "Select Model" if x is None else x,
    key='model_name'
)
year = st.text_input("Year", placeholder='enter the year of purchase eg:2016', key='year')

km = st.text_input("Kilometers Driven", placeholder='enter the kilometers driven eg:15000', key='km')

fuel = st.selectbox(
    "Fuel Type",
    [None, "Petrol", "Diesel"],
    format_func=lambda x: "Select Fuel Type" if x is None else x,
    key='fuel'
)

transmission = st.selectbox(
    "Transmission",
    [None, "Manual", "Automatic"],
    format_func=lambda x: "Select Transmission" if x is None else x,
    key='transmission'
)

owner = st.selectbox(
    "Owner Type",
    [None, "First", "Second", "Third"],
    format_func=lambda x: "Select Owner Type" if x is None else x,
    key='owner'
)

mileage = st.text_input(
    "Mileage",
    placeholder="Enter the mileage eg: 15",
    key='mileage'
)

engine = st.text_input("Engine", placeholder='enter the engine capacity eg: 1000', key='engine')

power = st.text_input("Power", placeholder='enter power eg: 70', key='power')

seats = st.selectbox(
    "Seats",
    [None, "2", "4", "5", "7", "9"],
    format_func=lambda x: "Select Seats" if x is None else str(x),
    key='seats'
)

if st.button("Predict Price"):
    
    if None in [brand, model_name, fuel, transmission, owner, seats]:
        st.error("Please fill all the fields.")
        st.stop()

    mileage = int(mileage)
    engine = int(engine)
    power = int(power)
    year = int(year)
    km = int(km)
    seats = int(seats)


    input_df = pd.DataFrame({
        "Brand": [brand],
        "Model": [model_name],
        "Year": [year],
        "Kilometers_Driven": [km],
        "Fuel_Type": [fuel],
        "Transmission": [transmission],
        "Owner_Type": [owner],
        "Mileage": [mileage],
        "Engine": [engine],
        "Power": [power],
        "Seats": [seats]
    })

    input_df["Brand"] = brand_encoder.transform(input_df["Brand"])
    input_df["Model"] = model_encoder.transform(input_df["Model"])
    input_df["Fuel_Type"] = fuel_type_encoder.transform(input_df["Fuel_Type"])
    input_df["Transmission"] = transmission_encoder.transform(input_df["Transmission"])
    input_df[["Owner_Type"]] = owner_type_encoder.transform(input_df[["Owner_Type"]])

    if mileage < 5 or mileage > 50:
        st.error("Mileage must be between 5 to 50 km/l.")
    elif engine < 500 or engine > 5000:
        st.error("Engine must be between 500 to 5000.")
    elif power < 50 or power > 500:
        st.error('Power must be between 50 to 500.')
    elif year < 2000 or year > 2025:
        st.error("Enter a valid manufacturing year.")
    elif km < 0:
        st.error("Kilometers driven cannot be negative.")
    else:
        prediction = model.predict(input_df)
        st.success(f"Predicted Price: ₹{prediction[0]:,.0f}")

