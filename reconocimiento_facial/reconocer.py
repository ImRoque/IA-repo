import os
import cv2 as cv

# Reconocimiento en vivo: webcam + Haar + modelo Eigenfaces

base = os.path.dirname(os.path.abspath(__file__))
data_set = os.path.join(base, "pruebacaras")
personas = sorted(
    d for d in os.listdir(data_set)
    if os.path.isdir(os.path.join(data_set, d))
)

face_recognizer = cv.face.EigenFaceRecognizer_create()
face_recognizer.read(os.path.join(base, "danielEigenface.xml"))

cap = cv.VideoCapture(0)
cascade = cv.CascadeClassifier(os.path.join(base, "haarcascade_frontalface_alt.xml"))
THRESHOLD = 3100  # entre mas bajo, mas estricto

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    rostros = cascade.detectMultiScale(gray, 1.2, 4)

    for (x, y, w, h) in rostros:
        roi = cv.resize(gray[y:y + h, x:x + w], (100, 100), interpolation=cv.INTER_CUBIC)
        label_id, confidence = face_recognizer.predict(roi)

        if confidence < THRESHOLD:
            color = (0, 255, 0)
            texto = f"{personas[label_id]} ({confidence:.0f})"
        else:
            color = (0, 0, 255)
            texto = f"Desconocido ({confidence:.0f})"

        cv.putText(frame, texto, (x, y - 12), cv.FONT_HERSHEY_SIMPLEX, 0.7, color, 1, cv.LINE_AA)
        cv.rectangle(frame, (x, y), (x + w, y + h), color, 2)

    cv.imshow("Eigenfaces", frame)
    if cv.waitKey(1) == 27:  # ESC
        break

cap.release()
cv.destroyAllWindows()
