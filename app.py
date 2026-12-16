import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="Hotel Cancellation Predictor",
    page_icon="🏨",
    layout="wide"
)

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("models/hotel_cancellation_model.pkl")

model = load_model()

# App title
st.title("🏨 Hotel Booking Cancellation Predictor")

st.write(
    "Predict whether a hotel booking is likely to be cancelled "
    "using Machine Learning."
)

st.divider()

# Booking details form
st.subheader("Enter Booking Details")

with st.form("booking_form"):

    col1, col2 = st.columns(2)

    with col1:
        hotel = st.selectbox(
            "Hotel Type",
            ["City Hotel", "Resort Hotel"]
        )

        lead_time = st.number_input(
            "Lead Time (days)", min_value=0, value=100
        )

        arrival_date_month = st.selectbox(
            "Arrival Month",
            ["January", "February", "March", "April",
             "May", "June", "July", "August",
             "September", "October", "November", "December"]
        )

        arrival_date_year = st.selectbox(
            "Arrival Year", [2015, 2016, 2017]
        )

        arrival_date_week_number = st.number_input(
            "Arrival Week Number", 1, 53, 27
        )

        arrival_date_day_of_month = st.number_input(
            "Arrival Day", 1, 31, 15
        )

        stays_in_weekend_nights = st.number_input(
            "Weekend Nights", 0, 20, 2
        )

        stays_in_week_nights = st.number_input(
            "Week Nights", 0, 30, 3
        )

        adults = st.number_input(
            "Adults", 0, 20, 2
        )

        children = st.number_input(
            "Children", 0, 10, 0
        )

        babies = st.number_input(
            "Babies", 0, 10, 0
        )

        meal = st.selectbox(
            "Meal Type", ["BB", "HB", "FB", "SC", "Undefined"]
        )

        country = st.text_input(
            "Country Code", value="PRT"
        ).upper()

        market_segment = st.selectbox(
            "Market Segment",
            ["Online TA", "Offline TA/TO", "Groups",
             "Direct", "Corporate", "Complementary",
             "Aviation", "Undefined"]
        )

    with col2:
        distribution_channel = st.selectbox(
            "Distribution Channel",
            ["TA/TO", "Direct", "Corporate", "GDS", "Undefined"]
        )

        reserved_room_type = st.selectbox(
            "Reserved Room Type",
            ["A", "B", "C", "D", "E", "F", "G", "H", "L", "P"]
        )

        deposit_type = st.selectbox(
            "Deposit Type",
            ["No Deposit", "Non Refund", "Refundable"]
        )

        customer_type = st.selectbox(
            "Customer Type",
            ["Transient", "Transient-Party", "Contract", "Group"]
        )

        is_repeated_guest = st.selectbox(
            "Repeated Guest", [0, 1]
        )

        previous_cancellations = st.number_input(
            "Previous Cancellations", 0, 100, 0
        )

        previous_bookings_not_canceled = st.number_input(
            "Previous Bookings Not Cancelled", 0, 100, 0
        )

        days_in_waiting_list = st.number_input(
            "Days in Waiting List", 0, 365, 0
        )

        adr = st.number_input(
            "Average Daily Rate (ADR)", 0.0, 1000.0, 100.0
        )

        required_car_parking_spaces = st.number_input(
            "Required Parking Spaces", 0, 10, 0
        )

        total_of_special_requests = st.number_input(
            "Total Special Requests", 0, 10, 0
        )

    submitted = st.form_submit_button("Predict Cancellation")

# Prediction
if submitted:

    input_data = pd.DataFrame([{
        "hotel": hotel,
        "lead_time": lead_time,
        "arrival_date_month": arrival_date_month,
        "arrival_date_year": arrival_date_year,
        "arrival_date_week_number": arrival_date_week_number,
        "arrival_date_day_of_month": arrival_date_day_of_month,
        "stays_in_weekend_nights": stays_in_weekend_nights,
        "stays_in_week_nights": stays_in_week_nights,
        "adults": adults,
        "children": children,
        "babies": babies,
        "meal": meal,
        "country": country,
        "market_segment": market_segment,
        "distribution_channel": distribution_channel,
        "reserved_room_type": reserved_room_type,
        "deposit_type": deposit_type,
        "customer_type": customer_type,
        "is_repeated_guest": is_repeated_guest,
        "previous_cancellations": previous_cancellations,
        "previous_bookings_not_canceled": previous_bookings_not_canceled,
        "days_in_waiting_list": days_in_waiting_list,
        "adr": adr,
        "required_car_parking_spaces": required_car_parking_spaces,
        "total_of_special_requests": total_of_special_requests
    }])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.divider()
    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("⚠️ This booking is predicted to be CANCELLED.")
    else:
        st.success("✅ This booking is predicted to be NOT CANCELLED.")

    st.metric(
        "Predicted Cancellation Probability",
        f"{probability * 100:.2f}%"
    )

    st.progress(float(probability))