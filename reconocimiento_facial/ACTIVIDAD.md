# Actividad Reconocimiento Facial

La actividad se divide en tres scripts, uno para capturar las fotos, otro para entrenar el modelo y el ultimo para reconocer la cara en vivo con la webcam

## Estructura

```
reconocimiento_facial/
├── capturar_fotos.py
├── entrenar.py
├── reconocer.py
├── haarcascade_frontalface_alt.xml
└── pruebacaras/
    └── daniel/
```

## Captura de fotos
En `capturar_fotos.py` se abre la webcam y con el clasificador `haarcascade_frontalface_alt.xml` se detecta la cara, cada rostro que detecta se pasa a escala de grises y se recorta a 100x100 para guardarlo en la carpeta `pruebacaras/daniel` con el nombre daniel1.jpg, daniel2.jpg y asi. Se detiene cuando llega a 400 fotos o al presionar ESC

Es mejor ir moviendo un poco la cara y cambiar de expresion mientras toma las fotos para que no queden todas iguales

## Entrenamiento
En `entrenar.py` se leen las carpetas que hay dentro de `pruebacaras` donde cada carpeta es una persona y se le da una etiqueta, despues se cargan todas las imagenes en gris y se entrena con el metodo Eigenfaces de OpenCV que usa PCA para quedarse con los patrones principales de las caras y al final se guarda el modelo en `danielEigenface.xml`

## Reconocimiento en vivo
En `reconocer.py` se carga el archivo `danielEigenface.xml` y se abre otra vez la webcam, con el haarcascade se ubica la cara y se recorta a 100x100 para compararla con `predict()` que regresa la etiqueta y un valor de confidence. Ese valor es una distancia entonces entre mas bajo mas se parece, si es menor a 3100 se muestra el nombre con un cuadro verde y si no se muestra como desconocido en rojo

## Modificaciones realizadas
Las rutas venian fijas para Linux con `/home/likcos/pruebacaras` y se cambiaron para que se tomen desde la carpeta donde esta el script y asi funcione en Windows

En la captura se agrego el resize a 100x100 porque Eigenfaces necesita que todas las imagenes tengan el mismo tamaño y tambien se agrego un limite de fotos con un contador en pantalla

Se cambio el nombre de la carpeta y del modelo de lalo a daniel quedando como `danielEigenface.xml`

El umbral se subio de 2800 a 3100 para que no fuera tan estricto y la deteccion se dejo con un factor de escala de 1.2

## Como se corre
Se necesita tener `opencv-contrib-python` porque el modulo `cv.face` no viene en el OpenCV normal

```
python capturar_fotos.py
python entrenar.py
python reconocer.py
```

Las fotos y el modelo entrenado no se suben al repositorio por eso la carpeta `pruebacaras/daniel` esta vacia
