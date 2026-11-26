import os
import cv2 as cv
import numpy as np

# Entrenamiento con Eigenfaces (necesita opencv-contrib-python por cv.face)
# Cada subcarpeta de pruebacaras/ es una persona (una clase)

base = os.path.dirname(os.path.abspath(__file__))
data_set = os.path.join(base, "pruebacaras")
MODELO = os.path.join(base, "danielEigenface.xml")

personas = sorted(
    d for d in os.listdir(data_set)
    if os.path.isdir(os.path.join(data_set, d))
)
print("Personas:", personas)

labels = []
faces_data = []

for label, persona in enumerate(personas):
    ruta = os.path.join(data_set, persona)
    total = 0
    for img_name in os.listdir(ruta):
        img = cv.imread(os.path.join(ruta, img_name), 0)
        if img is None:  # se salta archivos que no son imagen (.gitkeep)
            continue
        img = cv.resize(img, (100, 100))
        faces_data.append(img)
        labels.append(label)
        total += 1
    print(f"  {persona} (label={label}): {total} imagenes")

face_recognizer = cv.face.EigenFaceRecognizer_create()
face_recognizer.train(faces_data, np.array(labels))
face_recognizer.write(MODELO)
print("Modelo escrito:", MODELO)
