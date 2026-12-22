<div align="center">

# 🚧 Pothole Detection & Segmentation

### AI-Powered Road Damage Analysis with YOLOv8 Instance Segmentation

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/YOLOv8-Segmentation-111827?logo=ultralytics&logoColor=white" alt="YOLOv8">
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?logo=opencv&logoColor=white" alt="OpenCV">
  <img src="https://img.shields.io/badge/Google%20Colab-Training-F9AB00?logo=googlecolab&logoColor=white" alt="Google Colab">
  <img src="https://img.shields.io/badge/Project-Computer%20Vision-0A7B83" alt="Computer Vision">
</p>

<p>
  <strong>Detect potholes. Segment affected road areas. Visualize model predictions.</strong>
</p>

[GitHub Repository](https://github.com/abdullahalrefai7/Image-segmentation)
&nbsp; • &nbsp;
[Dataset & Training Files](https://drive.google.com/drive/folders/1n7Pl_g5Du8SB1nN4PMBcqp5cEhRlYDhJ)

</div>

---

## 🎯 YOLOv8 Object Tracking

### Project Description

This project uses YOLOv8 and OpenCV to perform object detection and tracking on video files. The model detects objects in each video frame and tracks them across consecutive frames using persistent tracking IDs.

### Prediction Demo

https://github.com/user-attachments/assets/b3f998b9-9316-4677-902c-aed1d6d846ba

### Technologies Used

- Python
- Ultralytics YOLOv8
- OpenCV

### How It Works

1. Load the pretrained YOLOv8 Nano model.
2. Load the input video using OpenCV.
3. Read the video frame by frame.
4. Detect and track objects using `model.track()`.
5. Use `persist=True` to maintain tracking information between frames.
6. Draw bounding boxes, class labels, and tracking IDs.
7. Display the processed video.

### Model

The project uses the pretrained YOLOv8 Nano model (`yolov8n.pt`). Ultralytics automatically downloads the model weights if they are not available locally.

### Installation and Run

```bash
pip install -r requirements.txt
python main.py
```

Press `q` to exit the video window.

### Requirements

- Python 3.8+
- Ultralytics
- OpenCV

### References

- [Ultralytics YOLO Documentation](https://docs.ultralytics.com/)
- [OpenCV Documentation](https://docs.opencv.org/)

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Demo](#-demo)
- [Project Objectives](#-project-objectives)
- [Key Features](#-key-features)
- [How It Works](#-how-it-works)
- [Technology Stack](#-technology-stack)
- [Dataset](#-dataset)
- [Repository Structure](#-repository-structure)
- [Installation](#-installation)
- [Training](#-training)
- [Inference](#-inference)
- [Evaluation](#-evaluation)
- [Limitations](#-limitations)
- [Future Improvements](#-future-improvements)
- [Project Resources](#-project-resources)
- [License](#-license)

## 🎯 Overview

**Pothole Detection & Segmentation** is a Computer Vision project that applies a YOLOv8 instance-segmentation model to identify potholes in road imagery and highlight their regions.

Unlike object detection, which generally represents an object with a rectangular bounding box, instance segmentation predicts a pixel-level mask for each detected instance. This makes it possible to visualize the estimated shape and location of a pothole in the image.

The project includes a model-training workflow in a Jupyter Notebook / Google Colab and an inference script for processing road images and video frames.

> **Project scope:** This is an educational and experimental Computer Vision project. Its predictions are visual model outputs and should not be treated as certified road-condition measurements or an automated road-safety decision.

## 🎬 Demo Videos

### Pothole Detection & Segmentation

https://github.com/user-attachments/assets/7e8a9fb9-a266-4668-8146-ad832e20f024

https://github.com/user-attachments/assets/9479ae25-6297-48bf-ab7e-a99cd97d03a9

## 🎯 Project Objectives

- Explore YOLO-based Instance Segmentation for road-damage imagery.
- Train a segmentation model using an annotated dataset.
- Run inference on road images and video.
- Visualize predicted masks and contour boundaries.
- Practice an end-to-end Computer Vision workflow, from dataset preparation to inference.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🕳️ Pothole identification | Detects pothole instances learned by the trained model. |
| 🎭 Instance segmentation | Produces a segmentation mask for detected regions. |
| 🔴 Mask visualization | Displays predicted regions as colored overlays. |
| 📐 Contour visualization | Draws contours around predicted mask regions. |
| 🖼️ Image inference | Processes a road image and saves the resulting image. |
| 🎞️ Video inference | Processes video frames and displays the annotated frames. |
| 🧪 Model training | Includes a training notebook for the YOLO segmentation workflow. |

## ⚙️ How It Works

The project workflow can be summarized in the following stages:

1. **Dataset preparation** — organize the training and validation data and provide the dataset configuration.
2. **Model training** — run the training notebook with the selected YOLO segmentation model.
3. **Checkpoint selection** — use the trained weights produced by the training run.
4. **Input loading** — load a road image or video.
5. **Inference** — pass the input through the YOLO segmentation model.
6. **Mask processing** — retrieve predicted masks and prepare them for visualization.
7. **Visualization** — overlay the predicted regions and draw contours.
8. **Output** — save the processed image or display the processed video frames.

```text
Road Image / Video
        │
        ▼
   Input Loading
        │
        ▼
  YOLOv8 Segmentation
        │
        ▼
  Predicted Segmentation Masks
        │
        ▼
 Mask Overlay + Contours
        │
        ▼
 Visualized Prediction
```

## 🧰 Technology Stack

- **Python** — main programming language.
- **Ultralytics YOLOv8** — object detection and instance-segmentation framework.
- **OpenCV** — image/video input, frame processing, and visualization.
- **NumPy** — numerical and array operations.
- **Google Colab / Jupyter Notebook** — model-training environment.

## 🗂️ Dataset

The shared Google Drive folder contains the dataset and supporting training resources. The visible folder structure includes:

| Item | Purpose |
|---|---|
| `train/` | Training split. |
| `valid/` | Validation split. |
| `config.yaml` | Dataset configuration used by the training workflow. |
| `runs/` | Training run outputs. |
| `sample_video...` | Sample road video. |
| `README` files | Additional dataset or project notes. |

📂 **Dataset, configuration, training outputs, and sample video:**

[Open the Google Drive folder](https://drive.google.com/drive/folders/1n7Pl_g5Du8SB1nN4PMBcqp5cEhRlYDhJ)

**Dataset details to document from `config.yaml`:**
- Dataset source and license: *To be confirmed from the dataset documentation.*
- Class names: *Use the exact names defined in `config.yaml`.*
- Number of training images: *Not yet documented here.*
- Number of validation images: *Not yet documented here.*
- Annotation format: *Confirm from the dataset files.*

## 📁 Repository Structure

The repository contains the training notebook, inference script, and dependency list. The dataset and additional training resources are linked separately in Google Drive.

```text
Image-segmentation/
│
├── Train.ipynb             # Model training notebook
├── main.py                 # Image and video inference script
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
│
├── train/                  # Dataset training split (Google Drive)
├── valid/                  # Dataset validation split (Google Drive)
├── config.yaml             # Dataset configuration (Google Drive)
├── runs/                   # Training outputs (Google Drive)
└── sample_video            # Sample video (Google Drive)
```

> The `train/`, `valid/`, `config.yaml`, `runs/`, and sample-video entries are shown in the shared Drive folder. They may not be present in the GitHub repository unless copied into it.

## 💻 Installation

### 1. Clone the repository

```bash
git clone https://github.com/abdullahalrefai7/Image-segmentation.git
cd Image-segmentation
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
```

Activate it:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> Use a Python version compatible with the packages listed in `requirements.txt`. The exact tested Python version should be added after verifying the project environment.

## 🧠 Training

The training workflow is provided in `Train.ipynb`.

1. Open the notebook in Google Colab or a compatible Jupyter environment.
2. Make the dataset available in the runtime.
3. Check the dataset YAML path and confirm that its class configuration matches the dataset.
4. Run the notebook cells in order.
5. Review the generated training and validation outputs.
6. Identify the final trained checkpoint and record its location.

### Training configuration

The previously reviewed notebook shows the following configuration:

| Parameter | Value |
|---|---:|
| Model | YOLOv8n-seg |
| Epochs | 44 |
| Image size | 640 |
| Batch size | 8 |
| Early-stopping patience | 20 |
| Training environment shown | Google Colab |
| GPU shown in notebook output | NVIDIA Tesla T4 |

These are notebook settings/output details, not independently reproduced benchmark results. Check the actual run configuration before comparing experiments.

## 🚀 Inference

The inference script is `main.py`.

Before running it:

1. Make sure the trained model checkpoint is available.
2. Open `main.py`.
3. Update the model-weight path and input image/video paths to match your local environment.
4. Run the script.

```bash
python main.py
```

### Image inference

The reviewed script processes an image, visualizes the predicted segmentation mask and contours, and saves the processed image as:

```text
image_result.jpg
```

### Video inference

The reviewed script reads a video frame by frame, runs segmentation, and displays the annotated frames.

**Current implementation note:** The reviewed version displays the processed video but does not save an annotated output video. Video export can be added as a future improvement.

## 📊 Evaluation

Model quality should be reported using results from the actual validation or test run. No verified performance metrics are included in this README yet.

When available, add:

| Metric / Artifact | Result |
|---|---|
| Precision | Not documented yet |
| Recall | Not documented yet |
| mAP50 | Not documented yet |
| mAP50-95 | Not documented yet |
| Mask IoU / segmentation metric | Not documented yet |
| Training curves | Add actual `results.png` |
| Confusion matrix | Add if generated by the training workflow |

Do not estimate or invent metrics. Include the evaluation split and the exact run/checkpoint used so results can be interpreted correctly.

## ⚠️ Limitations

- Predictions depend on the dataset, annotation quality, lighting, camera angle, road surface, and model confidence threshold.
- A segmentation mask estimates the visible region; it does not measure pothole depth.
- The current inference script uses local file paths that need updating on another computer.
- The reviewed video workflow displays processed frames but does not currently export a video file.
- The repository documentation does not yet establish real-world accuracy or suitability for road-inspection decisions.

## 🔭 Future Improvements

- [ ] Add a clean configuration file for model and input paths.
- [ ] Add command-line arguments for image and video inputs.
- [ ] Add annotated video export using OpenCV `VideoWriter`.
- [ ] Add validation metrics and training plots from the actual run.
- [ ] Add real before/after prediction examples.
- [ ] Add confidence-threshold and mask-visualization options.
- [ ] Evaluate on a separate test set.
- [ ] Add a simple web interface for uploading images and videos.
- [ ] Document model weights, dataset source, and dataset license.

## 🔗 Project Resources

| Resource | Link |
|---|---|
| 💻 GitHub Repository | [abdullahalrefai7/Image-segmentation](https://github.com/abdullahalrefai7/Image-segmentation) |
| 📂 Dataset & Training Files | [Google Drive Folder](https://drive.google.com/drive/folders/1n7Pl_g5Du8SB1nN4PMBcqp5cEhRlYDhJ) |
| 📓 Training Notebook | [`Train.ipynb`](https://github.com/abdullahalrefai7/Image-segmentation/blob/main/Train.ipynb) |
| 🐍 Inference Script | [`main.py`](https://github.com/abdullahalrefai7/Image-segmentation/blob/main/main.py) |
| 📦 Dependencies | [`requirements.txt`](https://github.com/abdullahalrefai7/Image-segmentation/blob/main/requirements.txt) |

## 📄 License

No project license has been confirmed in the reviewed repository. Add a `LICENSE` file before granting reuse or redistribution permissions. Also verify the dataset license separately; a project license does not automatically cover third-party data or pretrained model weights.

---

<div align="center">

### ⭐ Thanks for checking out this project!

**Pothole Detection & Segmentation — Exploring Computer Vision for real-world road imagery.**

</div>
