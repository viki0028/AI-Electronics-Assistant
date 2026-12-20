
import streamlit as st

st.set_page_config(
    page_title="AI Electronics Assistant",
    page_icon="🔧",
    layout="centered"
)

st.title("🔧 AI Electronics Assistant")
st.caption("Open-source electronics troubleshooting assistant")

st.subheader("Device Information")

device = st.text_input("Device name")
model = st.text_input("Device model")

symptoms = st.text_area(
    "Describe the fault",
    placeholder="Example: Device turns on but does not heat..."
)

st.subheader("Measurements")

voltage = st.text_input("Measured voltage (V)")
resistance = st.text_input("Measured resistance (Ω)")

if st.button("Analyze Fault"):
    if not device or not symptoms:
        st.warning("Please enter device name and symptoms.")
    else:
        st.success("Diagnostic information received!")

        st.write("### Diagnostic Report")
        st.write("Device:", device)
        st.write("Model:", model or "Not specified")
        st.write("Symptoms:", symptoms)
        st.write("Voltage:", voltage or "Not measured")
        st.write("Resistance:", resistance or "Not measured")

        st.info(
            "AI diagnostic engine will be integrated "
            "in the next development stage."
        )
