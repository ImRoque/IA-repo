import os
import cv2 as cv

# Captura de rostros con la webcam para armar el dataset del proyecto 3
# Se corre una vez por persona cambiando NOMBRE (5 personas en total)
# El haarcascade detecta la cara, se recorta a color a 100x100 y se guarda en
# dataset/<NOMBRE>/ (una carpeta = una persona = una clase, igual que CNNriesgo)

NOMBRE = "daniel"
NUM_FOTOS = 400  # se detiene al llegar a este numero o al presionar ESC
TAM = 100        # IMG_H e IMG_W del notebook

base = os.path.dirname(os.path.abspath(__file__))
carpeta = os.path.join(base, "dataset", NOMBRE)
os.makedirs(carpeta, exist_ok=True)

rostro = cv.CascadeClassifier(os.path.join(base, "haarcascade_frontalface_alt.xml"))
cap = cv.VideoCapture(0)
count = 0
img = None

while count < NUM_FOTOS:
    ret, frame = cap.read()
    if not ret:
        break
    limpio = frame.copy()  # el recorte sale de aqui para que no lleve el rectangulo
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    rostros = rostro.detectMultiScale(gray, 1.2, 5)
    for (x, y, w, h) in rostros:
        # La CNN necesita que todas las imagenes tengan el mismo tamano
        img = cv.resize(limpio[y:y + h, x:x + w], (TAM, TAM), interpolation=cv.INTER_CUBIC)
        count += 1
        cv.imwrite(os.path.join(carpeta, f"{NOMBRE}{count}.jpg"), img)
        cv.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv.putText(frame, f"{NOMBRE}: {count}/{NUM_FOTOS}", (10, 30),
               cv.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    cv.imshow("rostros", frame)
    if img is not None:
        cv.imshow("cara", img)
    if cv.waitKey(1) == 27:  # ESC
        break

print(f"Se guardaron {count} fotos en {carpeta}")
cap.release()
cv.destroyAllWindows()
