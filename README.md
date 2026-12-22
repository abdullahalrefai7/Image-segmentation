<div align="center">

# Pothole Detection & Segmentation

**Instance segmentation of road potholes in images and video using YOLOv8**

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/YOLOv8n--seg-Ultralytics-111827" alt="YOLOv8n-seg">
  <img src="https://img.shields.io/badge/OpenCV-4.8%2B-5C3EE8?logo=opencv&logoColor=white" alt="OpenCV">
  <img src="https://img.shields.io/badge/Task-Instance%20Segmentation-0A7B83" alt="Instance segmentation">
</p>

<a href="https://colab.research.google.com/github/abdullahalrefai7/Image-segmentation/blob/main/Train.ipynb">
  <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab">
</a>

[Demo](#demo) •
[Results](#results) •
[Installation](#installation) •
[Usage](#usage) •
[Training](#training) •
[Dataset](#dataset)

</div>

---

## Overview

This project trains a **YOLOv8n-seg** model to find potholes in road imagery and outline each one with a pixel-level mask. Unlike a bounding box, a mask follows the visible shape of the damaged area.

- Instance segmentation of a single class: `pothole`
- Image and video inference
- Semi-transparent red mask overlay with contour outlines
- Reproducible training notebook for Google Colab

## Demo

https://github.com/user-attachments/assets/7e8a9fb9-a266-4668-8146-ad832e20f024

https://github.com/user-attachments/assets/9479ae25-6297-48bf-ab7e-a99cd97d03a9

## Pipeline

```mermaid
flowchart LR
    A[Image / Video frame] --> B[YOLOv8n-seg]
    B --> C[Instance masks]
    C --> D[Resize and threshold at 0.5]
    D --> E[Red overlay and contours]
    E --> F[Annotated output]
```

## Results

Validation metrics of the `best.pt` checkpoint, as recorded in [`Train.ipynb`](Train.ipynb):

| Output | Precision | Recall | mAP@50 | mAP@50-95 |
|---|:---:|:---:|:---:|:---:|
| Bounding box | 0.655 | 0.660 | 0.658 | 0.394 |
| **Segmentation mask** | **0.674** | **0.630** | **0.652** | **0.363** |

| Model property | Value |
|---|---|
| Parameters | 3.39 M |
| Compute | 11.9 GFLOPs |
| Weights size | 7.0 MB |
| Inference time (Tesla T4) | 6.5 ms per image, excluding pre/post-processing |

> **Evaluation scope:** these figures cover **66 of the 160** validation images (216 pothole instances). The other 94 were skipped because their labels use class IDs outside the single class declared in `config.yaml`. See [Dataset](#dataset).

## Installation

```bash
git clone https://github.com/abdullahalrefai7/Image-segmentation.git
cd Image-segmentation

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

## Usage

1. Place your trained checkpoint on your machine (`runs/train/weights/best.pt` from the training run).
2. Set the three paths at the top of `main.py`:

```python
model_path = r"path/to/best.pt"
image_path = r"path/to/road.jpg"
video_path = r"path/to/sample_video.mp4"
```

3. Run the script and choose the input type:

```bash
python main.py
# 1 - Image
# 2 - Video
```

| Mode | Behavior |
|---|---|
| Image | Shows the annotated image and saves it as `image_result.jpg` |
| Video | Displays annotated frames live (no video file is saved) |

Press `Q` in the preview window to exit.

## Training

Open [`Train.ipynb`](Train.ipynb) in Google Colab with a GPU runtime. The notebook reads the dataset from:

```text
My Drive/Potholes/Pothole_Segmentation/
```

Core training call:

```python
from ultralytics import YOLO

model = YOLO("yolov8n-seg.pt")
model.train(data=DATA_YAML, epochs=44, imgsz=640, batch=8, patience=20)
```

The recorded run completed all 44 epochs in about 1.5 hours on an NVIDIA Tesla T4 (Ultralytics 8.4.251).

## Dataset

The dataset, configuration, training outputs and sample video are hosted on
**[Google Drive](https://drive.google.com/drive/folders/1n7Pl_g5Du8SB1nN4PMBcqp5cEhRlYDhJ)**.

| Split | Total images | Skipped (invalid class ID) | Used |
|---|:---:|:---:|:---:|
| Train | 3,878 | 704 | 3,174 |
| Validation | 160 | 94 | 66 |

The training log also reports 2,361 training images with no labels, which are treated as background.

Source and license details are in `README.dataset.txt` and `README.roboflow.txt` inside the Drive folder.

## Project Structure

```text
Image-segmentation/
├── Train.ipynb          # Training notebook
├── main.py              # Image and video inference
└── requirements.txt     # Python dependencies

Google Drive/
├── train/               # Training split
├── valid/               # Validation split
├── runs/                # Training outputs and weights
├── config.yaml          # Dataset configuration
└── sample_video.mp4     # Sample road video
```

## Limitations

- Label class IDs do not match `config.yaml`, so part of the data is left out of training and evaluation.
- There is no separate test set; reported metrics come from the validation split.
- Accuracy may vary with lighting, camera angle and road surface.
- Masks show the visible pothole area only; depth and physical size are not measured.
- This is an educational project, not a certified road-inspection tool.

## Roadmap

- [ ] Audit class labels, fix `config.yaml`, then retrain and re-evaluate
- [ ] Verify the unlabeled training images
- [ ] Add command-line arguments for model and input paths
- [ ] Export annotated video with OpenCV `VideoWriter`
- [ ] Evaluate on an independent test set

## License

No license has been added to this repository yet. The dataset is subject to its own license terms.
