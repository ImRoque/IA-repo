import os
import cv2 as cv

# Captura de rostros con la webcam para armar el dataset del proyecto 3
# Se corre una vez por persona cambiando NOMBRE (5 personas en total)
# Parte de reconocimiento_facial/capturar_fotos.py: cada cara detectada se pasa a
# gris, se recorta a 100x100 y se guarda en
# dataset/<NOMBRE>/ (una carpeta = una persona = una clase, igual que CNNriesgo)

NOMBRE = "daniel"
NUM_FOTOS = 800   # se detiene al llegar a este numero o al presionar ESC
CADA_N = 2       # usa 1 de cada N cuadros para que las fotos no salgan tan repetidas
CAMARA = 0       # 0 = webcam normal
TAM = 100        # IMG_H e IMG_W del notebook

# OpenCV no guarda en rutas con acentos, por eso se usan rutas relativas a esta carpeta
os.chdir(os.path.dirname(os.path.abspath(__file__)))
base = "."
carpeta = os.path.join(base, "dataset", NOMBRE)
os.makedirs(carpeta, exist_ok=True)

rostro = cv.CascadeClassifier(os.path.join(base, "haarcascade_frontalface_alt.xml"))
cap = cv.VideoCapture(CAMARA, cv.CAP_DSHOW)
# Se pide 16:9 porque a 640x480 la imagen de OBS llega aplastada
cap.set(cv.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv.CAP_PROP_FRAME_HEIGHT, 720)
# Si ya hay fotos de esta persona continua despues de la ultima, sin reemplazarlas
count = max([int(f[len(NOMBRE):-4]) for f in os.listdir(carpeta) if f.endswith(".jpg")], default=0)
cuadro = 0
img = None

while count < NUM_FOTOS:
    ret, frame = cap.read()
    if not ret:
        break
    cuadro += 1
    if cuadro % CADA_N:
        continue
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    rostros = rostro.detectMultiScale(gray, 1.3, 5)
    for (x, y, w, h) in rostros:
        # La CNN necesita que todas las imagenes tengan el mismo tamano
        img = cv.resize(gray[y:y + h, x:x + w], (TAM, TAM), interpolation=cv.INTER_CUBIC)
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

print(f"Hay {count} fotos en {carpeta}")
cap.release()
cv.destroyAllWindows()
