# Pothole Segmentation with YOLO

This project uses a YOLO segmentation model to detect and segment potholes in images and video. The application overlays segmentation masks and boundary contours on the original frames and saves processed image results.

## Features

- Pothole segmentation in images and videos
- Red mask overlay and contour drawing
- Interactive image or video mode
- Automatic saving of processed images as `image_result.jpg`
- Google Colab-compatible training notebook

## Project Structure

```text
.
├── main.py           # Image and video inference
├── Train.ipynb       # Ultralytics YOLO training notebook
├── requirements.txt  # Local Python dependencies
├── README.md         # Project documentation
└── .gitignore        # Git ignore rules
```

## Requirements

- Python 3.9 or newer
- A graphical environment that supports OpenCV windows
- A trained YOLO PyTorch model, usually with a `.pt` extension
- A supported image or a valid video file

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

```bash
# Linux/macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

Install the dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Configure Paths

Update the file paths in `main.py` before running the application:

```python
model_path = r"C:\Users\dell\Downloads\last (3).pt"
image_path = r"C:\Users\dell\Downloads\image.png"
video_path = r"C:\Users\dell\Downloads\video.mp4"
```

You can also use relative paths:

```python
model_path = "models/best.pt"
image_path = "data/sample.jpg"
video_path = "data/sample.mp4"
```

Ensure that the model and input files exist at the configured locations.

## Run the Application

Run the script from the project root:

```bash
python main.py
```

Choose an input type:

```text
1 - Image
2 - Video
```

- **Image mode:** displays the result and saves it as `image_result.jpg`.
- **Video mode:** processes and displays frames in real time.
- Press `Q` to close an image window or stop video processing.

> Model weights and test data are not included unless they are added to the repository.

## Model Training

`Train.ipynb` contains the setup and workflow for training a pothole segmentation model with Ultralytics YOLO in Google Colab.

To train in Colab:

1. Open `Train.ipynb`.
2. Mount Google Drive if required.
3. Update the dataset path.
4. Run the notebook cells in order.
5. Download or save the resulting model weights.

## Output

- `Pothole Segmentation - Image` window for image processing
- `Pothole Segmentation - Video` window for video processing
- `image_result.jpg` for image mode

## Troubleshooting

### `Model not found`

Verify that `model_path` points to an existing `.pt` file.

### `Image not found` or `Could not read image`

Check the image path and confirm that OpenCV supports the file format.

### `Could not open video`

Check the video path and ensure that a compatible video codec is installed.

### The display window does not open

Use an environment with graphical display support. OpenCV `imshow` may not work in a headless server or container without display forwarding.
