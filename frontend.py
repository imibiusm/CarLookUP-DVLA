
import http

import requests
import streamlit as st


# Page configuration
st.set_page_config(
    page_title="AutoLookup",
    page_icon="#",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #17263c);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.hero {
    text-align: center;
    padding: 35px 10px 20px 10px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 5px;
}

.hero p {
    color: #a9b8ca !important;
    font-size: 16px;
}

.vehicle-card {
    background: #22334b;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #354963;
    margin-bottom: 15px;
}

.vehicle-label {
    color: #9eafc5;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.vehicle-value {
    color: white;
    font-size: 23px;
    font-weight: 700;
    margin-top: 7px;
}

div.stButton > button {
    background: #3b82f6;
    color: white;
    border-radius: 10px;
    border: none;
    height: 48px;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    background: #2563eb;
    color: white;
}

.footer {
    text-align: center;
    color: #8293a9;
    padding: 30px;
    font-size: 12px;
}
</style>
""", unsafe_allow_html=True)


# Header
st.markdown("""
<div class="hero">
    <h1>AutoLookup</h1>
    <p>Your vehicle information, all in one place.</p>
</div>
""", unsafe_allow_html=True)


# Registration input
st.markdown("### Vehicle Search")

with st.form("vehicle_form"):
    reg = st.text_input(
        "Vehicle Registration",
        placeholder="e.g. AB12 CDE"
    )

    search = st.form_submit_button("Search Vehicle")


# Search logic
if search:
    if not reg.strip():
        st.warning("Please enter a registration number.")

    else:
        reg = reg.strip().upper()

        try:
            with st.spinner("Retrieving vehicle information..."):

                response1 = requests.post(
                    "https://carlookup-dvla.onrender.com/vehicle/make",
                    json={"registration": reg},
                    timeout=10
                )
                response1.raise_for_status()
                text1 = response1.json()

                response2 = requests.post(
                    "https://carlookup-dvla.onrender.com/vehicle/colour",
                    json={"registration": reg},
                    timeout=10
                )
                response2.raise_for_status()
                text2 = response2.json()

                response3 = requests.post(
                    "https://carlookup-dvla.onrender.com/vehicle/fuel",
                    json={"registration": reg},
                    timeout=10
                )
                response3.raise_for_status()
                text3 = response3.json()

                response4 = requests.post(
                    "https://carlookup-dvla.onrender.com/vehicle/year",
                    json={"registration": reg},
                    timeout=10
                )
                response4.raise_for_status()
                text4 = response4.json()

                response5 = requests.post(
                    "https://carlookup-dvla.onrender.com/vehicle/tax_status",
                    json={"registration": reg},
                    timeout=10
                )
                response5.raise_for_status()
                text5 = response5.json()

                response6 = requests.post(
                    "https://carlookup-dvla.onrender.com/vehicle/euro_status",
                    json={"registration": reg},
                    timeout=10
                )

                response6.raise_for_status()
                text6 = response6.json()

            st.success("Vehicle information retrieved!")

            st.markdown("## Vehicle Overview")

            # Registration plate
            st.markdown(f"""
            <div class="vehicle-card" style="text-align:center;">
                <div class="vehicle-label">Registration Number</div>
                <div style="
                    background:#facc15;
                    color:#111827;
                    display:inline-block;
                    padding:10px 30px;
                    border-radius:8px;
                    font-size:26px;
                    font-weight:900;
                    margin-top:12px;
                    letter-spacing:3px;">
                    {reg}
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Vehicle information
            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"""
                <div class="vehicle-card">
                    <div class="vehicle-label">Make</div>
                    <div class="vehicle-value">{text1.get('make', 'Unknown')}</div>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div class="vehicle-card">
                    <div class="vehicle-label">Colour</div>
                    <div class="vehicle-value">{text2.get('colour', 'Unknown')}</div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="vehicle-card">
                <div class="vehicle-label">Fuel Type</div>
                <div class="vehicle-value">{text3.get('fuel', 'Unknown')}</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="vehicle-card">
                <div class="vehicle-label">Year of Manufacture</div>
                <div class="vehicle-value">{text4.get('year', 'Unknown')}</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="vehicle-card">
                <div class="vehicle-label">Tax Status</div>
                <div class="vehicle-value">{text5.get('tax_status', 'Unknown')}</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="vehicle-card">
                <div class="vehicle-label">Tax Status</div>
                <div class="vehicle-value">{text6.get('euro_status', 'Unknown')}</div>
            </div>
            """, unsafe_allow_html=True)
        
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == http.HTTPStatus.NOT_FOUND:
                st.error("Vehicle not found, Check registration again.")

            elif e.response.status_code == http.HTTPStatus.TOO_MANY_REQUESTS:
                st.error("Too much request per minute, Please try again later.")

            elif e.response.status_code == http.HTTPStatus.BAD_GATEWAY:
                st.error("Bad Gateway. Try Again later!")
            else:
                st.error(f"An error occurred: {e}")

        except ValueError:
            st.error("The API returned an invalid response.")

        except requests.exceptions.RequestException as e:
            st.error(f"An error occurred while connecting to the API, Please try again later! ")


# Footer
st.markdown("""
<div class="footer">
    AutoLookup • Vehicle Information Dashboard
</div>
""", unsafe_allow_html=True)
