import os
import cv2 as cv

# Captura de rostros con la webcam para armar el dataset
# Cada cara detectada se pasa a gris, se recorta a 100x100 y se guarda en
# pruebacaras/<NOMBRE>/

NOMBRE = "daniel"
NUM_FOTOS = 400  # se detiene al llegar a este numero o al presionar ESC

base = os.path.dirname(os.path.abspath(__file__))
carpeta = os.path.join(base, "pruebacaras", NOMBRE)
os.makedirs(carpeta, exist_ok=True)

rostro = cv.CascadeClassifier(os.path.join(base, "haarcascade_frontalface_alt.xml"))
cap = cv.VideoCapture(0)
count = 0
img = None

while count < NUM_FOTOS:
    ret, frame = cap.read()
    if not ret:
        break
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    rostros = rostro.detectMultiScale(gray, 1.2, 5)
    for (x, y, w, h) in rostros:
        # Eigenfaces necesita que todas las imagenes tengan el mismo tamano
        img = cv.resize(gray[y:y + h, x:x + w], (100, 100), interpolation=cv.INTER_CUBIC)
        count += 1
        cv.imwrite(os.path.join(carpeta, f"{NOMBRE}{count}.jpg"), img)
        cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv.putText(frame, f"Fotos: {count}/{NUM_FOTOS}", (10, 30),
               cv.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    cv.imshow("rostros", frame)
    if img is not None:
        cv.imshow("cara", img)
    if cv.waitKey(1) == 27:  # ESC
        break

print(f"Se guardaron {count} fotos en {carpeta}")
cap.release()
cv.destroyAllWindows()
