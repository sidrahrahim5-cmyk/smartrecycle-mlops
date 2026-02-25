import streamlit as st
import requests
from PIL import Image

st.set_page_config(
    page_title="SmartRecycle",
    page_icon="♻️",
    layout="wide"
)

st.title("SmartRecycle - Waste Classifier! ♻️")
st.caption("Upload an image of waste to classify it as recyclable or non-recyclable.")

st.sidebar.header("Settings")
show_confidence = st.sidebar.checkbox("Show Confidence Scores", value=True) 

col1,col2=st.columns([1,1])

with col1:
    st.header("1) Upload Waste Image")
    uploaded_file = st.file_uploader(
        "Choose an image (jpg/png)...", 
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=False,
        help="Upload an image of waste to classify it as recyclable or non-recyclable.")
    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption="Uploaded Image", use_column_width=True)

with col2:
    st.header("2) Prediction")
    st.info("Model is not connected yet. Next step: connect this UI to FastAPI /predict endpoint.")

    API_URL = st.sidebar.text_input("API URL", value="http://127.0.0.1:8000")

    if uploaded_file is None:
        st.warning("Upload an image to get prediction.")
        st.metric("Predicted Class", "-")
        if show_confidence:
            st.metric("Confidence", "-")
    else:
        try:
            resp = requests.post(
            f"{API_URL}/predict",
            files={"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)},
            timeout=20,
            )
            resp.raise_for_status()
            data = resp.json()

            st.metric("Predicted class", data.get("predicted_class", "-"))
            if show_confidence:
                st.metric("Confidence", f'{float(data.get("confidence", 0)):.2f}')

            tip = data.get("disposal_tip", "—")
            st.success(tip)

        except Exception as e:
            st.error(f"API error: {e}")

st.divider()
st.subheader("Disposal guidance")
st.write("Next: once we predict class (plastic/paper/metal/glass/...), we will show guidance here.")