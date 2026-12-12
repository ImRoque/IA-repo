import os
import cv2 as cv

# Herramienta para crear el dataset del proyecto 2 a partir de videos
# Es la misma idea que videoimg.cpp del profesor: se lee el video cuadro por
# cuadro, cada cuadro se reduce al tamano que espera la CNN y se guarda como jpg
#
# Estructura esperada (una carpeta por desastre):
#   videos/terremoto/*.mp4   ->  dataset/terremoto/terremoto_1.jpg, ...
#   videos/inundacion/*.mp4  ->  dataset/inundacion/...
#   videos/tsunami/*.mp4     ->  dataset/tsunami/...
#   videos/incendio/*.mp4    ->  dataset/incendio/...
#   videos/tornado/*.mp4     ->  dataset/tornado/...

CLASES = ["terremoto", "inundacion", "tsunami", "incendio", "tornado"]
ANCHO, ALTO = 28, 21  # IMG_W e IMG_H del notebook (21 x 28 como CNNriesgo)
CADA_N = 1            # guarda 1 de cada N cuadros (1 = todos, como videoimg.cpp)
MINIMO = 5000         # imagenes minimas por desastre
EXTENSIONES = (".mp4", ".avi", ".mov", ".mkv", ".webm")

# OpenCV no guarda en rutas con acentos, por eso se usan rutas relativas a esta carpeta
os.chdir(os.path.dirname(os.path.abspath(__file__)))
base = "."

for clase in CLASES:
    carpeta_videos = os.path.join(base, "videos", clase)
    carpeta_salida = os.path.join(base, "dataset", clase)
    os.makedirs(carpeta_salida, exist_ok=True)

    if not os.path.isdir(carpeta_videos):
        print(f"{clase}: no existe la carpeta {carpeta_videos}")
        continue

    guardadas = 0
    for archivo in sorted(os.listdir(carpeta_videos)):
        if not archivo.lower().endswith(EXTENSIONES):
            continue
        cap = cv.VideoCapture(os.path.join(carpeta_videos, archivo))
        n = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            if n % CADA_N == 0:
                aux = cv.resize(frame, (ANCHO, ALTO), interpolation=cv.INTER_AREA)
                guardadas += 1
                cv.imwrite(os.path.join(carpeta_salida, f"{clase}_{guardadas}.jpg"), aux)
            n += 1
        cap.release()
        print(f"{clase}: {archivo} -> {n} cuadros leidos")

    aviso = "" if guardadas >= MINIMO else f"  (faltan {MINIMO - guardadas} para {MINIMO})"
    print(f"== {clase}: {guardadas} imagenes en dataset/{clase}{aviso}")
