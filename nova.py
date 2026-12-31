import streamlit as st
import pandas as pd
import pickle

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="NOVA | House Price Prediction",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==================================================
# 2. LOAD TRAINED MODEL
# ==================================================

@st.cache_resource
def load_model():

    with open("house_price_model.pkl", "rb") as file:
        model = pickle.load(file)

    with open("model_columns.pkl", "rb") as file:
        columns = pickle.load(file)

    return model, columns


try:
    model, model_columns = load_model()

except FileNotFoundError:
    st.error(
        "Model files are missing. Please place "
        "house_price_model.pkl and model_columns.pkl "
        "in the same folder as nova.py."
    )
    st.stop()

except Exception as error:
    st.error(f"Model loading error: {error}")
    st.stop()


# ==================================================
# 3. NOVA CUSTOM DESIGN
# ==================================================

st.markdown("""
<style>

/* --------------------------------
   MAIN BACKGROUND
-------------------------------- */

.stApp {
    background:
        radial-gradient(
            circle at 10% 10%,
            rgba(255, 218, 145, 0.18),
            transparent 30%
        ),
        radial-gradient(
            circle at 90% 70%,
            rgba(214, 183, 122, 0.16),
            transparent 35%
        ),
        #F7F2E9;

    color: #4A3026;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}


/* --------------------------------
   ANIMATED GOLD GLITTER
-------------------------------- */

.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 1000;

    background-image:
        radial-gradient(circle, #FFD76A 1.5px, transparent 2px),
        radial-gradient(circle, #FFFFFF 1px, transparent 2px),
        radial-gradient(circle, #D6A83D 1.5px, transparent 2px),
        radial-gradient(circle, #FFF0B5 1px, transparent 2px);

    background-size:
        130px 150px,
        180px 190px,
        210px 170px,
        155px 220px;

    animation: glitterMove 14s linear infinite;
    opacity: 0.65;
}

@keyframes glitterMove {

    0% {
        background-position:
            0px 0px,
            40px 50px,
            90px 20px,
            20px 100px;
        opacity: 0.35;
    }

    50% {
        opacity: 0.85;
    }

    100% {
        background-position:
            0px -200px,
            40px -150px,
            90px -180px,
            20px -120px;
        opacity: 0.35;
    }
}


/* --------------------------------
   GENERAL TEXT
-------------------------------- */

h1, h2, h3 {
    color: #4A3026 !important;
    font-family: Georgia, serif !important;
}

p {
    color: #725A47;
}


/* --------------------------------
   NOVA BRANDING
-------------------------------- */

.nova-title {
    text-align: center;
    font-family: Georgia, serif;
    font-size: 76px;
    font-weight: bold;
    letter-spacing: 12px;
    color: #80551F;

    text-shadow:
        0 0 5px #FFE5A3,
        0 0 15px #FFD76A,
        0 0 30px rgba(255,190,50,0.8),
        0 0 45px rgba(214,165,65,0.5);

    padding-top: 15px;
}

.nova-subtitle {
    text-align: center;
    font-size: 13px;
    letter-spacing: 4px;
    color: #99733B;
    font-weight: 600;
    margin-top: 5px;
}


/* --------------------------------
   GOLD DIVIDER
-------------------------------- */

.gold-line {
    height: 2px;

    background: linear-gradient(
        90deg,
        transparent,
        #A77930,
        #FFF0B5,
        #D6A83D,
        #FFF0B5,
        transparent
    );

    box-shadow:
        0 0 8px #FFD76A,
        0 0 18px rgba(255,190,50,0.6);

    margin: 30px 0;
}


/* --------------------------------
   SECTION HEADINGS
-------------------------------- */

.section-heading {
    text-align: center;
    font-family: Georgia, serif;
    font-size: 30px;
    font-weight: bold;
    color: #4A3026;
    margin-bottom: 8px;
}

.section-description {
    text-align: center;
    color: #997B58;
    margin-bottom: 25px;
}


/* --------------------------------
   PROPERTY FORM
-------------------------------- */

div[data-testid="stForm"] {
    background: rgba(255,252,246,0.9);
    padding: 28px;
    border: 1px solid #D6B77A;
    border-radius: 18px;

    box-shadow:
        0 4px 20px rgba(100,65,40,0.07),
        0 0 12px rgba(214,165,65,0.12);
}


/* --------------------------------
   INPUT LABELS
-------------------------------- */

div[data-testid="stNumberInput"] label {
    color: #654431 !important;
    font-weight: 600 !important;
}


/* --------------------------------
   INPUT FIELDS
-------------------------------- */

div[data-testid="stNumberInput"] input {
    background: #FFFCF6 !important;
    color: #4A3026 !important;
    border: 1px solid #D6B77A !important;
    border-radius: 9px !important;
    transition: all 0.3s ease !important;
}


/* --------------------------------
   GOLD NEON INPUT FOCUS
-------------------------------- */

div[data-testid="stNumberInput"] input:focus {
    border: 1px solid #FFD76A !important;

    box-shadow:
        0 0 6px #FFD76A,
        0 0 15px rgba(255,205,85,0.9),
        0 0 28px rgba(255,190,50,0.5) !important;
}

div[data-testid="stNumberInput"] button {
    color: #80551F !important;
}


/* --------------------------------
   PREDICTION BUTTON
-------------------------------- */

div[data-testid="stFormSubmitButton"] button {

    width: 100%;
    min-height: 52px;

    background: linear-gradient(
        110deg,
        #80551F,
        #C99B42,
        #FFE6A3,
        #C99B42,
        #80551F
    ) !important;

    background-size: 300% 100% !important;

    color: #3B261D !important;
    border: 1px solid #FFE6A3 !important;
    border-radius: 12px !important;

    font-weight: 800 !important;
    letter-spacing: 2px !important;
    text-shadow: none !important;

    box-shadow:
        0 0 8px rgba(255,215,106,0.8),
        0 0 20px rgba(214,165,65,0.45);

    transition: all 0.3s ease !important;
}

div[data-testid="stFormSubmitButton"] button:hover {

    background-position: 100% 50% !important;

    box-shadow:
        0 0 10px #FFD76A,
        0 0 22px #FFD76A,
        0 0 40px rgba(255,190,50,0.85) !important;

    transform: translateY(-2px);
}

div[data-testid="stFormSubmitButton"] button:focus {

    border: 2px solid #FFF0B5 !important;

    box-shadow:
        0 0 10px #FFD76A,
        0 0 25px #FFD76A,
        0 0 40px rgba(255,190,50,0.8) !important;
}


/* --------------------------------
   PREDICTION RESULT CARD
-------------------------------- */

.result-card {

    background: linear-gradient(
        135deg,
        #3B261D,
        #67452E,
        #3B261D
    );

    border: 2px solid #FFD76A;
    border-radius: 20px;

    padding: 40px 20px;
    text-align: center;

    box-shadow:
        0 0 10px #FFD76A,
        0 0 25px rgba(255,215,106,0.7),
        0 0 50px rgba(214,165,65,0.35);

    animation: resultGlow 3s ease-in-out infinite;
}

@keyframes resultGlow {

    0%, 100% {
        box-shadow:
            0 0 8px #FFD76A,
            0 0 18px rgba(255,215,106,0.5);
    }

    50% {
        box-shadow:
            0 0 15px #FFD76A,
            0 0 30px rgba(255,215,106,0.9),
            0 0 48px rgba(214,165,65,0.5);
    }
}

.result-label {
    color: #E9D7B5;
    font-size: 13px;
    letter-spacing: 4px;
}

.result-value {
    color: #FFE3A0;
    font-family: Georgia, serif;
    font-size: 46px;
    font-weight: bold;

    text-shadow:
        0 0 8px #FFD76A,
        0 0 20px rgba(255,215,106,0.9);
}


/* --------------------------------
   ABOUT CARDS
-------------------------------- */

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #D6B77A !important;
    border-radius: 14px !important;
    background: rgba(255,252,246,0.8);
}


/* --------------------------------
   FOOTER
-------------------------------- */

.footer-text {
    text-align: center;
    color: #997B58;
    font-size: 12px;
    letter-spacing: 3px;
    padding: 25px 0;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 4. HEADER
# ==================================================

st.markdown(
    '<div class="nova-title">NOVA ✦</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="nova-subtitle">HOUSE PRICE PREDICTION</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="gold-line"></div>',
    unsafe_allow_html=True
)


# ==================================================
# 5. PROPERTY DETAILS
# ==================================================

st.markdown(
    '<div class="section-heading">✧ Property Details ✧</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Enter the property and neighbourhood information below.'
    '</div>',
    unsafe_allow_html=True
)


with st.form("nova_prediction_form"):

    st.subheader("🏡 Property Information")

    left, right = st.columns(2, gap="large")

    with left:

        med_inc = st.number_input(
            "Median Income (tens of thousands USD)",
            min_value=0.0,
            value=5.0,
            step=0.1
        )

        house_age = st.number_input(
            "Median House Age (years)",
            min_value=1.0,
            max_value=52.0,
            value=28.0,
            step=1.0
        )

        ave_rooms = st.number_input(
            "Average Rooms",
            min_value=0.1,
            value=5.0,
            step=0.1
        )

        ave_bedrms = st.number_input(
            "Average Bedrooms",
            min_value=0.1,
            value=1.0,
            step=0.1
        )

    with right:

        population = st.number_input(
            "Neighbourhood Population",
            min_value=1.0,
            value=1400.0,
            step=10.0
        )

        ave_occup = st.number_input(
            "Average Occupancy",
            min_value=0.1,
            value=3.0,
            step=0.1
        )

        latitude = st.number_input(
            "Latitude",
            min_value=32.0,
            max_value=42.0,
            value=34.0,
            step=0.01,
            format="%.4f"
        )

        longitude = st.number_input(
            "Longitude",
            min_value=-124.0,
            max_value=-114.0,
            value=-118.0,
            step=0.01,
            format="%.4f"
        )

    st.markdown(
        '<div class="gold-line"></div>',
        unsafe_allow_html=True
    )

    predict_button = st.form_submit_button(
        "✦  PREDICT PROPERTY VALUE  ✦"
    )


# ==================================================
# 6. PREDICTION RESULT
# ==================================================

if predict_button:

    input_data = pd.DataFrame(
        [[
            med_inc,
            house_age,
            ave_rooms,
            ave_bedrms,
            population,
            ave_occup,
            latitude,
            longitude
        ]],
        columns=[
            "MedInc",
            "HouseAge",
            "AveRooms",
            "AveBedrms",
            "Population",
            "AveOccup",
            "Latitude",
            "Longitude"
        ]
    )

    input_data = input_data[model_columns]

    prediction = model.predict(input_data)[0]

    estimated_value = prediction * 100000

    st.markdown(
        '<div class="gold-line"></div>',
        unsafe_allow_html=True
    )

    if estimated_value < 0:

        st.warning(
            "The model produced a negative estimate. "
            "Please try a different combination of inputs."
        )

    else:

        st.markdown(
            '<div class="section-heading">'
            '✧ Your Estimated Property Value ✧'
            '</div>',
            unsafe_allow_html=True
        )

        # Corrected result card: HTML elements kept together
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">ESTIMATED MEDIAN HOUSE VALUE</div>
                <div class="result-value">${estimated_value:,.2f}</div>
                <p style="color:#E9D7B5; margin-top:15px;">A NOVA machine learning estimate</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if estimated_value >= 500000:

            st.info(
                "The original dataset caps its target values "
                "at approximately $500,001. Linear Regression "
                "can produce predictions above this cap."
            )

        st.caption(
            "This is an estimate of a California neighbourhood's "
            "median house value, not an individual property's "
            "guaranteed selling price."
        )


# ==================================================
# 7. ABOUT NOVA
# ==================================================

st.markdown(
    '<div class="gold-line"></div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">✧ About NOVA ✧</div>',
    unsafe_allow_html=True
)

st.write("")

c1, c2, c3 = st.columns(3, gap="medium")

with c1:

    with st.container(border=True):

        st.subheader("01 · Dataset")

        st.write(
            "California Housing dataset containing "
            "neighbourhood-level housing information."
        )


with c2:

    with st.container(border=True):

        st.subheader("02 · Algorithm")

        st.write(
            "Linear Regression trained using "
            "Scikit-learn."
        )


with c3:

    with st.container(border=True):

        st.subheader("03 · Purpose")

        st.write(
            "Estimate median house values using "
            "eight neighbourhood features."
        )


# ==================================================
# 8. FOOTER
# ==================================================

st.markdown(
    '<div class="gold-line"></div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="footer-text">
    NOVA ✦
    <br><br>
    POWERED BY MACHINE LEARNING
</div>
""", unsafe_allow_html=True)
