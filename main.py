
from ultralytics import YOLO
import cv2
import numpy as np
import os


# Model path
model_path = r"C:\Users\dell\Downloads\last (3).pt"

# Input paths
image_path = r"C:\Users\dell\Downloads\Screenshot 2026-12-19 140000.png"

video_path = r"C:\Users\dell\Downloads\archive (3)\Pothole_Segmentation_YOLOv8\sample_video.mp4"


# Check model
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model not found: {model_path}")


# Load model
model = YOLO(model_path)


# Select input type
print("Choose input type:")
print("1 - Image")
print("2 - Video")

choice = input("Enter your choice (1 or 2): ")


# Select image
if choice == "1":

    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    img = cv2.imread(image_path)

    if img is None:
        raise ValueError("Could not read image.")

    H, W = img.shape[:2]

    results = model(img, verbose=False)

    overlay = img.copy()
    combined_mask = np.zeros((H, W), dtype=np.uint8)

    for result in results:

        if result.masks is None:
            continue

        for mask in result.masks.data:

            mask = mask.cpu().numpy()

            mask = cv2.resize(
                mask,
                (W, H),
                interpolation=cv2.INTER_NEAREST
            )

            binary_mask = (mask > 0.5).astype(np.uint8)

            overlay[binary_mask == 1] = (0, 0, 255)

            combined_mask = np.maximum(
                combined_mask,
                binary_mask
            )

    # Red transparent overlay
    output = cv2.addWeighted(
        overlay, 0.35,
        img, 0.65,
        0
    )

    # Draw pothole boundaries
    contours, _ = cv2.findContours(
        combined_mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    cv2.drawContours(
        output,
        contours,
        -1,
        (0, 0, 255),
        2
    )

    # Display image
    cv2.imshow("Pothole Segmentation - Image", output)

    # Save result
    cv2.imwrite("image_result.jpg", output)

    print("Image processing completed!")
    print("Press Q to exit.")

    while True:

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q') or key == ord('Q'):
            break

    cv2.destroyAllWindows()


# Select video
elif choice == "2":

    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Video not found: {video_path}")

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Could not open video.")

    print("Video processing started!")
    print("Press Q to stop.")

    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            break

        H, W = frame.shape[:2]

        results = model(frame, verbose=False)

        overlay = frame.copy()
        combined_mask = np.zeros((H, W), dtype=np.uint8)

        for result in results:

            if result.masks is None:
                continue

            for mask in result.masks.data:

                mask = mask.cpu().numpy()

                mask = cv2.resize(
                    mask,
                    (W, H),
                    interpolation=cv2.INTER_NEAREST
                )

                binary_mask = (mask > 0.5).astype(np.uint8)

                overlay[binary_mask == 1] = (0, 0, 255)

                combined_mask = np.maximum(
                    combined_mask,
                    binary_mask
                )

        # Red transparent overlay
        output = cv2.addWeighted(
            overlay, 0.35,
            frame, 0.65,
            0
        )

        # Draw pothole boundaries
        contours, _ = cv2.findContours(
            combined_mask,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        cv2.drawContours(
            output,
            contours,
            -1,
            (0, 0, 255),
            2
        )

        # Display video
        cv2.imshow("Pothole Segmentation - Video", output)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q') or key == ord('Q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    print("Video processing finished!")


else:
    print("Invalid choice! Enter 1 or 2.")
