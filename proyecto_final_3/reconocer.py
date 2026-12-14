import os
import cv2 as cv
import numpy as np
from tensorflow.keras.models import load_model

# Reconocimiento en vivo: webcam + Haar + CNN
# Parte de reconocimiento_facial/reconocer.py, cambiando Eigenfaces por la CNN
# Antes hay que entrenar con CNNrostros.ipynb, que guarda rostros.h5

CAMARA = 0     # 0 = webcam normal
UMBRAL = 0.80  # probabilidad minima para aceptar el nombre, entre mas alto, mas estricto

# Un color por persona, en el orden de las carpetas (OpenCV usa azul, verde, rojo)
COLORES = [
    (0, 255, 0),    # verde
    (255, 120, 0),  # azul
    (0, 255, 255),  # amarillo
    (255, 0, 255),  # morado
    (255, 255, 0),  # celeste
]
ROJO = (0, 0, 255)  # solo para Desconocido

# OpenCV no lee rutas con acentos, por eso se usan rutas relativas a esta carpeta
os.chdir(os.path.dirname(os.path.abspath(__file__)))
data_set = "dataset"
# Mismo orden con el que se entreno (seccion 1 del notebook)
personas = sorted(
    d for d in os.listdir(data_set)
    if os.path.isdir(os.path.join(data_set, d))
)


def etiqueta(p):
    # Nombre y color del recuadro segun las probabilidades de la CNN
    pred = int(np.argmax(p))
    if p[pred] >= UMBRAL:
        return f"{personas[pred]} ({p[pred]:.0%})", COLORES[pred % len(COLORES)]
    return f"Desconocido ({p[pred]:.0%})", ROJO


def predecir(modelo, gray, x, y, w, h):
    # Mismo tratamiento que el dataset: gris, 100x100 y valores 0-1
    roi = cv.resize(gray[y:y + h, x:x + w], (100, 100), interpolation=cv.INTER_CUBIC)
    X = roi.reshape(1, 100, 100, 1).astype("float32") / 255.0
    return modelo(X, training=False).numpy()[0]


if __name__ == "__main__":
    modelo = load_model("rostros.h5", compile=False)
    cap = cv.VideoCapture(CAMARA, cv.CAP_DSHOW)
    cap.set(cv.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv.CAP_PROP_FRAME_HEIGHT, 720)
    cascade = cv.CascadeClassifier("haarcascade_frontalface_alt.xml")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        rostros = cascade.detectMultiScale(gray, 1.3, 3)

        for (x, y, w, h) in rostros:
            texto, color = etiqueta(predecir(modelo, gray, x, y, w, h))
            cv.putText(frame, texto, (x, y - 12), cv.FONT_HERSHEY_SIMPLEX, 0.7, color, 2, cv.LINE_AA)
            cv.rectangle(frame, (x, y), (x + w, y + h), color, 2)

        cv.imshow("CNN", frame)
        if cv.waitKey(1) == 27:  # ESC
            break

    cap.release()
    cv.destroyAllWindows()
