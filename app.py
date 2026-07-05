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



st.title("Car Price Prediction")

brand = st.selectbox(
    "Brand",
    [None] + list(brand_encoder.classes_),
    format_func=lambda x: "Select Brand" if x is None else x
)
model_name = st.selectbox(
    "Model",
    [None] + list(model_encoder.classes_),
    format_func=lambda x: "Select Model" if x is None else x
)
year = st.number_input("Year",value=2020, min_value=1990, max_value=2025)

km = st.number_input("Kilometers Driven",min_value=0)

fuel = st.selectbox("Fuel Type",["Petrol", "Diesel"],index=None,placeholder='select fuel type')

transmission = st.selectbox("Transmission", ["Manual", "Automatic"],index=None,placeholder='select transmission')

owner = st.selectbox("Owner Type", ["First", "Second", "Third"],placeholder='select ownertype')

mileage = st.number_input("Mileage",placeholder='enter the mileage',min_value=2,max_value=90,step=1)

engine = st.number_input("Engine",placeholder='enter the engine capacity',min_value=500,max_value=3000,step=1)

power = st.number_input("Power",placeholder='enter power',min_value=10,max_value=400,step=1)

seats = st.selectbox("Seats", [2, 4, 5, 7, 9], index=None, placeholder='select number of seats')

if st.button("Predict Price"):
    if None in [brand, model_name, fuel, transmission, owner]:
        st.error("Please fill all the fields.")
        st.stop()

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

    prediction = model.predict(input_df)
    st.success(f"Predicted Price: ₹{prediction[0]:,.2f}")

