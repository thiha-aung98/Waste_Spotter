# Waste Spotter

An educational computer vision demo that uses a pretrained YOLOv8 model to detect objects in an uploaded image, draw bounding boxes, count detected classes, and show cautious sorting hints for a few COCO classes.

## What this project does

- Accepts JPG, JPEG, PNG, or WebP images in a small Streamlit web app.
- Runs Ultralytics YOLOv8n object detection and displays confidence-filtered detections.
- Counts detected object classes and gives example hints for containers and utensils, some food items, and books when those COCO classes are detected.
- Includes a searchable 100-item general sorting guide. The guide is separate from object detection and gives broad advice that must be checked against local rules.

This prototype does **not** identify material composition, cleanliness, or local recycling eligibility. A COCO `bottle` label does not mean an item is plastic or recyclable. Verify sorting decisions using local guidance. Model predictions may also be inaccurate.

Detection hints are only shown when YOLO detects a class included in the app's hint list. The separate 100-item guide can be searched even for objects the model cannot detect. Adding a guide entry does not add a class to the model or improve detection accuracy.

## Run locally

Python 3.10 or later is recommended.

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
```

On first run, Ultralytics downloads the `yolov8n.pt` pretrained model. An internet connection is needed for that initial download. The model file is not committed to this repository.

## How to use

1. Open the local Streamlit URL printed in the terminal.
2. Upload a clear image with a few everyday objects.
3. Adjust the confidence slider if you want to filter weaker detections.
4. Review the annotated image, object counts, and limited sorting hints.

## Project notes

- **Purpose:** demonstrate how object detection can support a waste-awareness tool.
- **Model:** Ultralytics YOLOv8n pretrained on the COCO dataset; this project does not train a new model.
- **Implementation in this starter:** image upload interface, inference flow, object counting, and transparent example sorting hints. Make sure you understand and can explain each part, and accurately describe your own contributions in the final submission.
- **Attribution:** cite the pretrained model and libraries above, and disclose AI assistance if your course rules require it. Do not present copied or generated code as entirely your own work.
- **Next improvements:** collect a properly licensed local waste dataset, label material categories, evaluate precision/recall, and only then train or fine-tune a model for the target categories.

## Credits and licenses

- Ultralytics YOLO and its pretrained model are provided by [Ultralytics](https://github.com/ultralytics/ultralytics). Review the [Ultralytics licensing terms](https://www.ultralytics.com/license) before distributing a project that includes or depends on its software or model weights. This repository does not include the weights.
- The model was pretrained on the [COCO dataset](https://cocodataset.org/). See its site for dataset details and terms.
- Streamlit, Pillow, and other dependencies retain their own licenses; see their respective projects.
- This project's source code is licensed under the MIT License in `LICENSE`.

## License

MIT. See [LICENSE](LICENSE).
