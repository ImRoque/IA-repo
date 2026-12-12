import os
import time
import tkinter as tk
from tkinter import filedialog

import cv2
import numpy as np
from PIL import Image, ImageTk
from tensorflow.keras.models import load_model

# Ventana para reconocer el desastre de un video en tiempo real
# Uso: python reconocer_video.py
# Antes hay que entrenar con CNNdesastres.ipynb, que guarda desastres.h5

IMG_H, IMG_W = 21, 28  # tamano con el que se entreno la CNN
# Mismo orden que imprime la seccion 3 del notebook
CLASES = ["incendio", "inundacion", "terremoto", "tornado", "tsunami"]
VISTA_W, VISTA_H = 800, 500  # espacio maximo del video en la ventana

base = os.path.dirname(os.path.abspath(__file__))


def predecir(modelo, frame):
    # Mismo tratamiento que las imagenes del dataset: RGB, 28x21 y valores 0-1
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    cuadro = cv2.resize(rgb, (IMG_W, IMG_H), interpolation=cv2.INTER_AREA)
    X = np.array([cuadro], dtype=np.float32) / 255.0
    return modelo(X, training=False).numpy()[0]


class Ventana:
    def __init__(self, raiz):
        self.raiz = raiz
        self.modelo = load_model(os.path.join(base, "desastres.h5"), compile=False)
        self.cap = None
        self.pendiente = None  # siguiente cuadro programado

        raiz.title("Proyecto 2 - Deteccion de desastres")
        tk.Button(raiz, text="Seleccionar video", command=self.seleccionar).pack(pady=8)
        self.resultado = tk.Label(raiz, text="Selecciona un video", font=("Arial", 22))
        self.resultado.pack()
        self.detalle = tk.Label(raiz, text="", font=("Arial", 11))
        self.detalle.pack(pady=4)
        marco = tk.Frame(raiz, width=VISTA_W, height=VISTA_H, bg="black")
        marco.pack_propagate(False)
        marco.pack(padx=8, pady=8)
        self.vista = tk.Label(marco, bg="black")
        self.vista.pack(expand=True)
        raiz.protocol("WM_DELETE_WINDOW", self.cerrar)

    def seleccionar(self):
        ruta = filedialog.askopenfilename(
            title="Selecciona el video",
            filetypes=[("Videos", "*.mp4 *.avi *.mov *.mkv *.webm"), ("Todos", "*.*")],
        )
        if ruta:
            self.abrir(ruta)

    def abrir(self, ruta):
        self.detener()
        self.cap = cv2.VideoCapture(ruta)
        if not self.cap.isOpened():
            self.detener()
            self.resultado.config(text="No se pudo abrir el video")
            return
        self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30
        self.n = 0
        self.inicio = time.time()
        self.siguiente()

    def siguiente(self):
        # Si la deteccion se atrasa se saltan cuadros para ir a velocidad normal
        while self.n < int((time.time() - self.inicio) * self.fps) - 1:
            if not self.cap.grab():
                break
            self.n += 1
        ret, frame = self.cap.read()
        if not ret:
            self.detener()
            self.detalle.config(text="Fin del video")
            return
        self.n += 1

        p = predecir(self.modelo, frame)
        pred = int(np.argmax(p))
        self.resultado.config(text="{}  {:.0%}".format(CLASES[pred].upper(), p[pred]))
        self.detalle.config(text="   ".join("{}: {:.0%}".format(c, v) for c, v in zip(CLASES, p)))

        alto, ancho = frame.shape[:2]
        e = min(VISTA_W / ancho, VISTA_H / alto)
        frame = cv2.resize(frame, (int(ancho * e), int(alto * e)))
        self.imagen = ImageTk.PhotoImage(Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)))
        self.vista.config(image=self.imagen)

        espera = int(1000 * (self.inicio + self.n / self.fps - time.time()))
        self.pendiente = self.raiz.after(max(1, espera), self.siguiente)

    def detener(self):
        if self.pendiente is not None:
            self.raiz.after_cancel(self.pendiente)
            self.pendiente = None
        if self.cap is not None:
            self.cap.release()
            self.cap = None

    def cerrar(self):
        self.detener()
        self.raiz.destroy()


if __name__ == "__main__":
    raiz = tk.Tk()
    Ventana(raiz)
    raiz.mainloop()
