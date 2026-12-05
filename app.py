"""Waste spotting demo using a pretrained YOLO model."""

from collections import Counter

import streamlit as st
from PIL import Image
from ultralytics import YOLO

MODEL_NAME = "yolov8n.pt"  # Ultralytics downloads weights on first run.
SORTING_HINTS = {
    "bottle": "Potential recyclable container — check its material and local rules.",
    "cup": "Possible disposable cup — material and local rules need checking.",
    "wine glass": "Glass-like item detected — check local glass recycling rules.",
}


@st.cache_resource
def load_model():
    """Load YOLO once and reuse it between Streamlit reruns."""
    return YOLO(MODEL_NAME)


def detect(image: Image.Image, confidence: float):
    """Return an annotated image and the detected COCO class names."""
    result = load_model().predict(source=image, conf=confidence, verbose=False)[0]
    annotated = Image.fromarray(result.plot()[..., ::-1])
    labels = [result.names[int(box.cls[0])] for box in result.boxes]
    return annotated, labels


st.set_page_config(page_title="Waste Spotter", page_icon="♻️", layout="wide")
st.title("♻️ Waste Spotter")
st.write(
    "Upload a photo to see objects detected by YOLO and get cautious sorting hints. "
    "This classroom prototype cannot determine an object's material or guarantee "
    "that it is recyclable."
)

confidence = st.slider("Detection confidence", 0.10, 0.95, 0.45, 0.05)
upload = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png", "webp"])

if upload:
    image = Image.open(upload).convert("RGB")
    with st.spinner("Detecting objects…"):
        annotated, labels = detect(image, confidence)

    left, right = st.columns(2)
    with left:
        st.subheader("Your image")
        st.image(image, use_container_width=True)
    with right:
        st.subheader("YOLO detections")
        st.image(annotated, use_container_width=True)

    counts = Counter(labels)
    st.subheader("Detected object counts")
    if counts:
        st.table([{"Object": name, "Count": count} for name, count in sorted(counts.items())])
        st.subheader("Sorting hints")
        matched = False
        for name, count in sorted(counts.items()):
            if name in SORTING_HINTS:
                matched = True
                st.write(f"- **{name}** × {count}: {SORTING_HINTS[name]}")
        if not matched:
            st.info("No object with a built-in sorting hint was detected in this image.")
    else:
        st.info("No objects were detected. Try a clearer, well-lit image.")

    st.caption(
        "Model: Ultralytics YOLOv8n pretrained on COCO. Predictions may be wrong; "
        "sorting hints are examples, not authoritative recycling advice."
    )
else:
    st.info("Upload an image to start. Avoid uploading private or sensitive photos.")
