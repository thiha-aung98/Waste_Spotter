"""Waste spotting demo using a pretrained YOLO model."""

from collections import Counter

import streamlit as st
from PIL import Image
from ultralytics import YOLO
from sorting_guide import GROUP_HINTS, SORTING_GUIDE

MODEL_NAME = "yolov8n.pt"  # Ultralytics downloads weights on first run.
SORTING_HINTS = {
    "bottle": "Potential container — check whether it is glass or plastic and follow local recycling rules.",
    "cup": "Cup detected — reusable cups should be kept; disposable cup materials vary, so check local rules.",
    "wine glass": "Glass item detected — reuse if possible, or check local glass recycling rules.",
    "bowl": "Bowl detected — usually reusable; if disposable, check its material and local rules.",
    "fork": "Reusable utensil detected — wash and reuse. Disposable utensil materials vary.",
    "knife": "Reusable utensil detected — wash and reuse. Disposable utensil materials vary.",
    "spoon": "Reusable utensil detected — wash and reuse. Disposable utensil materials vary.",
    "banana": "Food item detected — food scraps may be compostable where local services accept them.",
    "apple": "Food item detected — food scraps may be compostable where local services accept them.",
    "orange": "Food item detected — food scraps may be compostable where local services accept them.",
    "broccoli": "Food item detected — food scraps may be compostable where local services accept them.",
    "carrot": "Food item detected — food scraps may be compostable where local services accept them.",
    "sandwich": "Food item detected — separate packaging; food scraps may be compostable where accepted locally.",
    "pizza": "Food item detected — separate packaging; food scraps may be compostable where accepted locally.",
    "donut": "Food item detected — separate packaging; food scraps may be compostable where accepted locally.",
    "cake": "Food item detected — separate packaging; food scraps may be compostable where accepted locally.",
    "book": "Book detected — consider reuse or donation; recycle only if local paper rules allow it.",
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
        "sorting hints are examples, not authoritative recycling advice. The model must detect "
        "an object before a hint can appear."
    )
else:
    st.info("Upload an image to start. Avoid uploading private or sensitive photos.")

st.divider()
st.subheader(f"Sorting guide ({len(SORTING_GUIDE)} items)")
st.caption(
    "This guide is separate from YOLO detection: search any item below for general advice. "
    "Local recycling rules differ, so confirm with your local service."
)
query = st.text_input("Search the sorting guide", placeholder="For example: glass jar")
matches = {
    item: details
    for item, details in SORTING_GUIDE.items()
    if query.lower().strip() in item.lower()
}
if matches:
    for item, details in matches.items():
        st.markdown(f"**{item.title()}** · {details['group']}  \n{details['hint']}")
else:
    st.info("No guide items match that search. Try a shorter word.")

st.subheader("Look up another item manually")
st.caption(
    "For an object YOLO missed or an item outside the guide, type its name and choose "
    "the closest material/category. The app cannot verify the material from your photo."
)
manual_item = st.text_input("Item name", placeholder="For example: snack wrapper")
manual_group = st.selectbox("Closest material or category", list(GROUP_HINTS))
if manual_item.strip():
    st.markdown(f"**{manual_item.strip().title()}** · {manual_group}  \n{GROUP_HINTS[manual_group]}")
