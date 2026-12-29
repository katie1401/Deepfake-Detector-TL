import cv2
import numpy as np
import streamlit as st

from src.face_crop import create_detector, crop_faces
from src.detector import load_model, predict


@st.cache_resource
def get_face_detector():
    return create_detector()


@st.cache_resource
def get_deepfake_model():
    return load_model()


def fake_probability(scores):
    """Find the 'fake' probability, whatever the model calls that label."""
    for label, p in scores.items():
        if "fake" in label.lower():
            return p
    raise ValueError(f"No fake label found in {list(scores)}")


def verdict(fake_p, low=0.4, high=0.6):
    """Turn a fake probability into a verdict, with an uncertain zone in the middle."""
    if fake_p >= high:
        return "Likely FAKE"
    if fake_p <= low:
        return "Likely REAL"
    return "UNCERTAIN"


st.title("Deepfake Detector")
st.write("Upload a photo with a face. The app finds each face and estimates "
         "whether it is real or AI-manipulated.")
st.caption("Results can be wrong. Treat them as an estimate, not proof.")

uploaded = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

if uploaded is not None:
    file_bytes = np.frombuffer(uploaded.read(), dtype=np.uint8)
    # Turning the uploaded file into an OpenCV image
    image_bgr = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    if image_bgr is None:
        st.error("Could not read this image. Please upload a JPG or PNG.")
        st.stop()

    st.image(cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB),
             caption="Uploaded image")

    detector = get_face_detector()
    processor, model = get_deepfake_model()

    with st.spinner("Looking for faces..."):
        faces = crop_faces(image_bgr, detector)

    if not faces:
        st.warning("No face found. Try a clearer, front-facing photo.")
        st.stop()

    st.subheader(f"Found {len(faces)} face(s)")

    for i, face in enumerate(faces):
        scores = predict(face, processor, model)
        fake_p = fake_probability(scores)
        result = verdict(fake_p)

        col1, col2 = st.columns([1, 2])
        with col1:
            st.image(cv2.cvtColor(face, cv2.COLOR_BGR2RGB),
                     caption=f"Face {i + 1}")
        with col2:
            if result == "Likely FAKE":
                st.error(result)
            elif result == "Likely REAL":
                st.success(result)
            else:
                st.warning(f"{result}: the model is not confident either way")
            st.write(f"Fake probability: **{fake_p:.1%}**")
            st.progress(fake_p)
            with st.expander("All scores"):
                st.write(scores)
