import streamlit as st
import pandas as pd
import joblib

# Load the saved model and columns
model = joblib.load('models/car_price_model.pkl')
model_columns = joblib.load('models/model_columns.pkl')

st.title('Car Price Prediction')
st.write('Enter the car details below to predict its selling price.')

# User inputs
year = st.number_input('Year', min_value=1992, max_value=2026, value=2015)
km_driven = st.number_input('KM Driven', min_value=0, value=50000)
fuel = st.selectbox('Fuel Type', ['Diesel', 'Petrol', 'CNG', 'LPG', 'Electric'])
seller_type = st.selectbox('Seller Type', ['Individual', 'Dealer', 'Trustmark Dealer'])
transmission = st.selectbox('Transmission', ['Manual', 'Automatic'])
owner = st.selectbox('Owner', ['First Owner', 'Second Owner', 'Third Owner', 'Fourth & Above Owner', 'Test Drive Car'])
brand = st.selectbox('Brand', sorted([col.replace('brand_', '') for col in model_columns if col.startswith('brand_')]))

if st.button('Predict Price'):
    # Build the input row with all zeros
    input_data = pd.DataFrame(0, index=[0], columns=model_columns)

    input_data['year'] = year
    input_data['km_driven'] = km_driven

    fuel_col = f'fuel_{fuel}'
    if fuel_col in input_data.columns:
        input_data[fuel_col] = 1

    seller_col = f'seller_type_{seller_type}'
    if seller_col in input_data.columns:
        input_data[seller_col] = 1

    trans_col = f'transmission_{transmission}'
    if trans_col in input_data.columns:
        input_data[trans_col] = 1

    owner_col = f'owner_{owner}'
    if owner_col in input_data.columns:
        input_data[owner_col] = 1

    brand_col = f'brand_{brand}'
    if brand_col in input_data.columns:
        input_data[brand_col] = 1

    prediction = model.predict(input_data)[0]
    st.success(f'Predicted Selling Price: {prediction:,.0f}')