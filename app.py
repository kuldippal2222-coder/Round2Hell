import streamlit as st
import numpy as np
import joblib

# Load model
model = joblib.load("Random_search.pkl")

# Inject Bootstrap + custom CSS + typing animation
st.markdown("""
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">

<style>
body {
    background-color: #0f172a;
    color: white;
}

.card {
    border-radius: 15px;
    padding: 20px;
    background: linear-gradient(145deg, #1e293b, #0f172a);
    box-shadow: 0 10px 25px rgba(0,0,0,0.5);
}

.title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    color: #38bdf8;
}

.typing {
    font-size: 20px;
    color: #94a3b8;
    text-align: center;
}
</style>

<div class="title">🏠 House Price Prediction</div>
<div class="typing" id="typing-text"></div>

<script>
let text = "AI-powered smart real estate prediction system...";
let i = 0;
function typeEffect() {
    if (i < text.length) {
        document.getElementById("typing-text").innerHTML += text.charAt(i);
        i++;
        setTimeout(typeEffect, 50);
    }
}
typeEffect();
</script>
""", unsafe_allow_html=True)

st.markdown("---")

# Input card
st.markdown('<div class="card">', unsafe_allow_html=True)

bedroom = st.number_input("Bedrooms", min_value=0, value=0)
bathroom = st.number_input("Bathrooms", min_value=0, value=0)
living_area = st.number_input("Living Area (sq ft)", min_value=0, value=2000)
condition_of_house = st.number_input("Condition (1-5)", min_value=0, value=3)
school = st.number_input("School Rating", min_value=0, value=0)

st.markdown('</div>', unsafe_allow_html=True)

x = [[bedroom, bathroom, living_area, condition_of_house, school]]

pred = st.button("🚀 Predict Price")

if pred:
    np_array = np.array(x)
    price = int(model.predict(np_array)[0])

    st.markdown(f"""
    <div class="card" style="margin-top:20px; text-align:center;">
        <h2 style="color:#22c55e;">💰 Estimated Price</h2>
        <h1 style="font-size:50px;">₹ {price}</h1>
    </div>
    """, unsafe_allow_html=True)

else:
    st.info("Click the button to predict house price")