import cv2

# Load OpenCV eye detector
eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_eye.xml"
)


def analyze_eye_contact(gray_frame, face_coordinates):
    """
    Parameters:
        gray_frame: grayscale frame
        face_coordinates: (x, y, w, h)

    Returns:
        "Good Eye Contact"
        "Looking Away"
        "Eyes Not Detected"
    """

    x, y, w, h = face_coordinates

    # Extract face region
    face_roi = gray_frame[y:y+h, x:x+w]

    # Detect eyes inside face
    eyes = eye_cascade.detectMultiScale(
        face_roi,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(20, 20)
    )

    # If less than 2 eyes are found
    if len(eyes) < 2:
        return "Eyes Not Detected"

    # Sort eyes from left to right
    eyes = sorted(eyes, key=lambda e: e[0])

    # Take first two eyes
    left_eye = eyes[0]
    right_eye = eyes[1]

    # Compute eye centers
    lx, ly, lw, lh = left_eye
    rx, ry, rw, rh = right_eye

    left_center_x = lx + lw / 2
    right_center_x = rx + rw / 2

    # Eye positions relative to face width
    left_ratio = left_center_x / w
    right_ratio = right_center_x / w

    # Expected rough ranges when facing camera
    # Left eye ~ 20% to 45% of face width
    # Right eye ~ 55% to 85% of face width
    if (
        0.20 <= left_ratio <= 0.45 and
        0.55 <= right_ratio <= 0.85
    ):
        return "Good Eye Contact"
    else:
        return "Looking Away"


# -----------------------------------------
# Standalone Test
# Run this file directly:
# python eye_tracking.py
# -----------------------------------------
if __name__ == "__main__":

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    cam = cv2.VideoCapture(0)

    print("Press 'q' to quit")

    while True:

        ret, frame = cam.read()

        if not ret:
            break

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=5
        )

        for (x, y, w, h) in faces:

            # Analyze eye contact
            status = analyze_eye_contact(
                gray,
                (x, y, w, h)
            )

            # Draw face rectangle
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            # Draw status text
            cv2.putText(
                frame,
                status,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 255),
                2
            )

        cv2.imshow(
            "Eye Tracking Test",
            frame
        )

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()
