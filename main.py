from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.platypus.flowables import KeepTogether
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet

import cv2
import os
import pandas as pd
from datetime import datetime
from interview_questions import questions

# Load face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Load smile detector
smile_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_smile.xml"
)

# Create reports folder if it does not exist
if not os.path.exists("reports"):
    os.makedirs("reports")

# Start webcam
cam = cv2.VideoCapture(0)

# Question variables
question_index = 0
frame_counter = 0

# Emotion counters
happy_count = 0
neutral_count = 0

print("Press 'q' to quit")

while True:
    ret, frame = cam.read()

    if not ret:
        print("Camera Error")
        break

    # Update frame counter
    frame_counter += 1

    # Change question every 300 frames
    if frame_counter % 300 == 0:
        question_index += 1
        if question_index >= len(questions):
            question_index = 0

    current_question = questions[question_index]

    # Convert to grayscale
    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    # Detect faces
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    # Process each face
    for (x, y, w, h) in faces:

        # Draw rectangle around face
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Face region
        roi_gray = gray[y:y+h, x:x+w]

        # Detect smiles
        smiles = smile_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.8,
            minNeighbors=20
        )

        # Simple emotion logic
        emotion = "Neutral"

        if len(smiles) > 0:
            emotion = "Happy"
            happy_count += 1
        else:
            neutral_count += 1

        # Show emotion
        cv2.putText(
            frame,
            emotion,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    # Show interview question
    cv2.putText(
        frame,
        current_question,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    # Show exit instruction
    cv2.putText(
        frame,
        "Press Q to Exit",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 255),
        2
    )

    # Display window
    cv2.imshow(
        "AI Interview System",
        frame
    )

    # Exit when q is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cam.release()
cv2.destroyAllWindows()

# -----------------------------
# CALCULATE CONFIDENCE SCORE
# -----------------------------
total_frames = happy_count + neutral_count

if total_frames == 0:
    confidence_score = 0
else:
    confidence_score = round(
        (happy_count / total_frames) * 100,
        2
    )

# Confidence Level
if confidence_score >= 70:
    confidence_level = "High"

elif confidence_score >= 40:
    confidence_level = "Medium"

else:
    confidence_level = "Low"

# -----------------------------
# CURRENT DATE AND TIME
# -----------------------------
now = datetime.now()

date_string = now.strftime("%Y-%m-%d")
time_string = now.strftime("%H:%M:%S")

# -----------------------------
# CREATE REPORT DATAFRAME
# -----------------------------
report = pd.DataFrame(
    [[
        date_string,
        time_string,
        happy_count,
        neutral_count,
        confidence_score,
        confidence_level
    ]],
    columns=[
        "Date",
        "Time",
        "Happy Count",
        "Neutral Count",
        "Confidence Score (%)",
        "Confidence Level"
    ]
)

# -----------------------------
# SAVE CSV REPORT
# -----------------------------
csv_file = "reports/interview_report.csv"

report.to_csv(
    csv_file,
    index=False
)

# -----------------------------
# SAVE EXCEL REPORT
# -----------------------------
excel_file = "reports/interview_report.xlsx"

report.to_excel(
    excel_file,
    index=False
)

print("CSV Report Saved")
print("Excel Report Saved")
# -----------------------------
# SAVE PDF REPORT
# -----------------------------
pdf_file = "reports/interview_report.pdf"

doc = SimpleDocTemplate(
    pdf_file,
    pagesize=A4
)

styles = getSampleStyleSheet()

story = []

story.append(
    Paragraph(
        "<b>AI Interview Analysis Report</b>",
        styles["Title"]
    )
)

story.append(Spacer(1, 20))

lines = [
    f"Date: {date_string}",
    f"Time: {time_string}",
    f"Happy Count: {happy_count}",
    f"Neutral Count: {neutral_count}",
    f"Confidence Score: {confidence_score}%",
    f"Confidence Level: {confidence_level}"
]

for line in lines:
    story.append(
        Paragraph(
            line,
            styles["Normal"]
        )
    )
    story.append(Spacer(1, 10))

doc.build(story)

print("PDF Report Saved")
print(f"Confidence Score: {confidence_score}%")
print(f"Confidence Level: {confidence_level}")

