# EXAMEN TEÓRICO — PERCEPTRÓN, MLP Y CNN (GRUPO A)


## 1. Datos del alumno

- **Nombre:** Daniel Adrian Roque Cortes
- **Grupo:** A
- **Fecha:** 03/11/2026

---

## 2. Pregunta 1 — Idea del perceptrón

1. Explica qué recibe un perceptrón, qué hace con los pesos y el bias, y qué produce.
2. ¿Qué quiere decir que dos clases sean *linealmente separables*?
3. Señala *una* limitación fuerte del perceptrón de una sola capa.

### Respuestas

1. recibe datos de entrada, multip lica cada uno por su peso y luego suma los resultados junto con el bias y con ese resultado genera la prediccion.

2. Que se pueden separar con una linea y dejando una clase en un lado y la otra en el otro.

3. no puede resolver problemas donde las clases no se pueden separar con una linea.

---

## 3. Pregunta 2 — Por qué aparece el MLP

1. ¿En qué sentido un MLP es “más de una capa de neuronas”?
2. ¿Para qué sirve la capa oculta?
3. Si quitas todas las activaciones no lineales, ¿qué tipo de comportamiento te queda y por qué importa?

### Respuestas

1. Porque esta formado por varias capas, normalmente por una de una entrada, una o mas capas ocultas y una de salida donde se procesa la informacion de la capa anterior.

2. Para aprender relaciones y patrones entre los datos de entrada que en una sola capa no se podrian identificar.

3. Se queda con un comportamiento lineal aunque tenga varias capas porque al quitar las activaciones todas las operaciones se pueden reducir a una sola transformacion lineal y asi limitar los problemas que si puede resolver.

---

## 4. Pregunta 3 — XOR como lección histórica

1. ¿Qué enseña el ejemplo XOR sobre el perceptrón simple?
2. ¿Qué cambia al pasar a una red con capas ocultas y no linealidad?
3. ¿Eso significa que el perceptrón nunca sirve en problemas reales? Argumenta.

### Respuestas

1. Enseña que un perceptron de una sola capa no puede resolver todos los problemas ya que XOR no se puede separar con una sola linea.

2. Que ahora puede aprender relaciones mas complejas entre los datos y encontrar formas de separar clases que antes no podrian.

3. No, porque sigue siendo util para problemas sencillos donde las clases se pueden separar con una linea o sea no todos los problemas ocupan una red mas compleja.

---

## 5. Pregunta 4 — Cómo “aprende” la red

1. Describe con palabras el ciclo: predicción → medir error → ajustar pesos.
2. ¿Qué controla el *learning rate* (tasa de aprendizaje) a nivel conceptual?
3. Diferencia *subajuste* y *sobreajuste* con un ejemplo escolar breve.

### Respuestas

1. Primero el modelo realiza una prediccion con los datos que recibe y despues compara el resultado con la respuesta correcta para medir el error y en base a eso ajusta sus pesos para intentar reducirlo.

2. Controla que tanto se modifica los pesos durante cada ajusto, si es muy alto puede hacer que el modelo no prenda correctamente y si es muy bajo el entrenamiento puede ser muy lento.

3. El subajuste pasa cuando el modelo no logra aprender lo suficiente de los datos mientras que el sobreajuste pasa cuando aprende demasiado los ejemplos de entrenamiento y funciona peor con datos nuevos o sea con el sobre ajuste memoriza tal cual los resultados y hace que falle con los nuevos.

---

## 6. Pregunta 5 — Salidas: sigmoide y softmax

1. ¿Cuándo usarías sigmoide y cuándo softmax?
2. ¿Qué significa el vector que sale de un softmax en un problema de varias clases?
3. Pon un ejemplo del curso (juego, riesgo, imágenes, etc.) y di qué salida encajaría.

### Respuestas

1. Usaria sigmoide cuando se necesita clasificar entre dos opciones como si o no, mientras que softmax cuando existen varias clases y se necesita elegir una.

2. Representa la probabilidad que tiene cada clase de ser la respuesta correcta y la suma de todas las probabilidades siempre es 1.

3. Para clasificar imagenes de inundaciones, incendios y tornados utilizaria softmax porque son varias clases y se necesita obtener la probabilidad de cada una.

---

## 7. Pregunta 6 — Motivación de la CNN

1. ¿Qué inconveniente conceptual tiene aplastar una imagen y meterla a un MLP denso?
2. ¿Qué aporta la idea de *filtro local* y *pesos compartidos*?
3. Menciona *dos* dominios (además de fotos cotidianas) donde una CNN tiene sentido.

### Respuestas

1. Que se pierde la estructura de la imagen y se hace mas dificil reconocer las caracteristicas y relaciones entre los pixeles, ademas de que necesita mas parametros.

2. Permite detectar caracteristicas en diferentes partes de la imagen utilizando los mismos pesos, por lo que puede reconocer patrones sin importar tanto su localizacion y necesita menos parametros.

3. En imagenes medicas para detectar enfermedades y en imagenes satelitales para identificar construcciones o zonas afectadas.

---

## 8. Pregunta 7 — Piezas de una CNN

Explica el *para qué* de:

1. Convolución
2. Pooling
3. Flatten + Dense al final
4. Dropout durante el entrenamiento

### Respuestas

1. **Convolucion:** Sirve para detectar caracteristicas de una imagen como bordes, lineas y texturas mediante filtros.

2. **Pooling:** Sirve para reducir el tamaño de la informacion y conservar las caracteristicas mas importantes para facilitar el procesamiento.

3. **Flatten + Dense:** Flatten convierte los resultados de las capas convolucionales en un vector y Dense utiliza esa informacion para realizar la clasificacion final.

4. **Dropout:** Desactiva aleatoriamente algunas neuronas durante el entrenamiento para evitar que el modelo dependa demasiado de ciertas neuronas y reducir el sobreajuste.

---

## 9. Pregunta 8 — Capas bajas vs capas altas

1. ¿Qué suelen captar las primeras capas de una CNN frente a las más profundas?
2. Usa una analogía (lupas, detectores, “de simple a complejo”).
3. ¿Por qué “poner más capas” no garantiza mejor modelo?

### Respuestas

1. Las primeras capas detectan caracteristicas sencillas como bordes y texturas, mientras que las mas profundas combinan esas caracteristicas para identificar patrones y formas mas complejas.

2. Es como utilizar varias lupas, las primeras identifican detalles pequeños como lineas y bordes mientras que las siguientes combinan esos detalles para reconocer formas mas completas.

3. Porque agregar mas capas aumenta la complejidad del modelo y puede provocar sobreajuste si no tiene suficientes datos para aprender correctamente.

---

## 10. Pregunta 9 — Análisis: elige arquitectura

Elige *Perceptrón (o lineal simple)* / *MLP* / *CNN* y justifica en *una* frase:

1. Tabla de alumnos: promedio, faltas, horas de estudio → ¿aprueba?
2. Clasificar el color de un semáforo en una fotografía.
3. Clases en el plano que *no* se separan con una recta.
4. ¿Usarías CNN para autocompletar código o una secuencia larga de texto? ¿Sí/no y qué alternativa del curso mencionarías?

### Respuestas

1. MLP porque puede aprender relaciones entre las variables numericas de una tabla para realizar una prediccion.

2. CNN porque puede identificar caracteristicas visuales como colores, bordes y formas en distintas zonas de la imagen.

3. MLP porque utiliza capas ocultas y activaciones no lineales que permiten resolver problemas que un perceptron simple no puede.

4. No utilizaria CNN porque se necesita analizar una secuencia y aprovechar el contexto anterior. Utilizaria RNN o Transformer para procesar esa informacion.

---

## 11. Pregunta 10 — Análisis: mirada de proyecto

1. Train accuracy altísima y validation baja: ¿qué sospechas? ¿Qué dos preguntas le harías al equipo en la defensa?
2. ¿Por qué más neuronas o más capas no sustituyen un buen planteamiento del problema y buenos datos?
3. Escribe *tres* preguntas orales (tuyas) para verificar que distinguen perceptrón, MLP y CNN.

### Respuestas

1. Sospecharia que existe sobreajuste porque el modelo aprendio muy bien los datos de entrenamiento pero no logra funcionar igual con datos nuevos.
Los datos de entrenamiento y validacion son diferentes o existen imagenes repetidas entre ambos?
Los datos de validacion representan situaciones parecidas a las que encontrara el modelo en un caso real?

2. Porque un modelo mas grande no garantiza mejores resultados si los datos estan incompletos o no representan correctamente el problema. El modelo aprende de la informacion que recibe, por lo que necesita datos adecuados para dar buenos resultados.

3. # EXAMEN TEÓRICO — PERCEPTRÓN, MLP Y CNN (GRUPO A)

**Eduardo Alcaraz**

## 1. Datos del alumno

- **Nombre:** Daniel Adrian Roque Cortes
- **Grupo:** A
- **Fecha:** 03/11/2026

---

## 2. Pregunta 1 — Idea del perceptrón

### Preguntas

1. Explica qué recibe un perceptrón, qué hace con los pesos y el bias, y qué produce.
2. ¿Qué quiere decir que dos clases sean *linealmente separables*?
3. Señala *una* limitación fuerte del perceptrón de una sola capa.

### Respuestas

1. recibe datos de entrada, multip lica cada uno por su peso y luego suma los resultados junto con el bias y con ese resultado genera la prediccion.

2. Que se pueden separar con una linea y dejando una clase en un lado y la otra en el otro.

3. no puede resolver problemas donde las clases no se pueden separar con una linea.

---

## 3. Pregunta 2 — Por qué aparece el MLP

### Preguntas

1. ¿En qué sentido un MLP es “más de una capa de neuronas”?
2. ¿Para qué sirve la capa oculta?
3. Si quitas todas las activaciones no lineales, ¿qué tipo de comportamiento te queda y por qué importa?

### Respuestas

1. Porque esta formado por varias capas, normalmente por una de una entrada, una o mas capas ocultas y una de salida donde se procesa la informacion de la capa anterior.

2. Para aprender relaciones y patrones entre los datos de entrada que en una sola capa no se podrian identificar.

3. Se queda con un comportamiento lineal aunque tenga varias capas porque al quitar las activaciones todas las operaciones se pueden reducir a una sola transformacion lineal y asi limitar los problemas que si puede resolver.

---

## 4. Pregunta 3 — XOR como lección histórica

### Preguntas

1. ¿Qué enseña el ejemplo XOR sobre el perceptrón simple?
2. ¿Qué cambia al pasar a una red con capas ocultas y no linealidad?
3. ¿Eso significa que el perceptrón nunca sirve en problemas reales? Argumenta.

### Respuestas

1. Enseña que un perceptron de una sola capa no puede resolver todos los problemas ya que XOR no se puede separar con una sola linea.

2. Que ahora puede aprender relaciones mas complejas entre los datos y encontrar formas de separar clases que antes no podrian.

3. No, porque sigue siendo util para problemas sencillos donde las clases se pueden separar con una linea o sea no todos los problemas ocupan una red mas compleja.

---

## 5. Pregunta 4 — Cómo “aprende” la red

### Preguntas

1. Describe con palabras el ciclo: predicción → medir error → ajustar pesos.
2. ¿Qué controla el *learning rate* (tasa de aprendizaje) a nivel conceptual?
3. Diferencia *subajuste* y *sobreajuste* con un ejemplo escolar breve.

### Respuestas

1. Primero el modelo realiza una prediccion con los datos que recibe y despues compara el resultado con la respuesta correcta para medir el error y en base a eso ajusta sus pesos para intentar reducirlo.

2. Controla que tanto se modifica los pesos durante cada ajusto, si es muy alto puede hacer que el modelo no prenda correctamente y si es muy bajo el entrenamiento puede ser muy lento.

3. El subajuste pasa cuando el modelo no logra aprender lo suficiente de los datos mientras que el sobreajuste pasa cuando aprende demasiado los ejemplos de entrenamiento y funciona peor con datos nuevos o sea con el sobre ajuste memoriza tal cual los resultados y hace que falle con los nuevos.

---

## 6. Pregunta 5 — Salidas: sigmoide y softmax

### Preguntas

1. ¿Cuándo usarías sigmoide y cuándo softmax?
2. ¿Qué significa el vector que sale de un softmax en un problema de varias clases?
3. Pon un ejemplo del curso (juego, riesgo, imágenes, etc.) y di qué salida encajaría.

### Respuestas

1. Usaria sigmoide cuando se necesita clasificar entre dos opciones como si o no, mientras que softmax cuando existen varias clases y se necesita elegir una.

2. Representa la probabilidad que tiene cada clase de ser la respuesta correcta y la suma de todas las probabilidades siempre es 1.

3. Para clasificar imagenes de inundaciones, incendios y tornados utilizaria softmax porque son varias clases y se necesita obtener la probabilidad de cada una.

---

## 7. Pregunta 6 — Motivación de la CNN

### Preguntas

1. ¿Qué inconveniente conceptual tiene aplastar una imagen y meterla a un MLP denso?
2. ¿Qué aporta la idea de *filtro local* y *pesos compartidos*?
3. Menciona *dos* dominios (además de fotos cotidianas) donde una CNN tiene sentido.

### Respuestas

1. Que se pierde la estructura de la imagen y se hace mas dificil reconocer las caracteristicas y relaciones entre los pixeles, ademas de que necesita mas parametros.

2. Permite detectar caracteristicas en diferentes partes de la imagen utilizando los mismos pesos, por lo que puede reconocer patrones sin importar tanto su localizacion y necesita menos parametros.

3. En imagenes medicas para detectar enfermedades y en imagenes satelitales para identificar construcciones o zonas afectadas.

---

## 8. Pregunta 7 — Piezas de una CNN

### Preguntas

Explica el *para qué* de:

1. Convolución
2. Pooling
3. Flatten + Dense al final
4. Dropout durante el entrenamiento

### Respuestas

1. **Convolucion:** Sirve para detectar caracteristicas de una imagen como bordes, lineas y texturas mediante filtros.

2. **Pooling:** Sirve para reducir el tamaño de la informacion y conservar las caracteristicas mas importantes para facilitar el procesamiento.

3. **Flatten + Dense:** Flatten convierte los resultados de las capas convolucionales en un vector y Dense utiliza esa informacion para realizar la clasificacion final.

4. **Dropout:** Desactiva aleatoriamente algunas neuronas durante el entrenamiento para evitar que el modelo dependa demasiado de ciertas neuronas y reducir el sobreajuste.

---

## 9. Pregunta 8 — Capas bajas vs capas altas

### Preguntas

1. ¿Qué suelen captar las primeras capas de una CNN frente a las más profundas?
2. Usa una analogía (lupas, detectores, “de simple a complejo”).
3. ¿Por qué “poner más capas” no garantiza mejor modelo?

### Respuestas

1. Las primeras capas detectan caracteristicas sencillas como bordes y texturas, mientras que las mas profundas combinan esas caracteristicas para identificar patrones y formas mas complejas.

2. Es como utilizar varias lupas, las primeras identifican detalles pequeños como lineas y bordes mientras que las siguientes combinan esos detalles para reconocer formas mas completas.

3. Porque agregar mas capas aumenta la complejidad del modelo y puede provocar sobreajuste si no tiene suficientes datos para aprender correctamente.

---

## 10. Pregunta 9 — Análisis: elige arquitectura

### Preguntas

Elige *Perceptrón (o lineal simple)* / *MLP* / *CNN* y justifica en *una* frase:

1. Tabla de alumnos: promedio, faltas, horas de estudio → ¿aprueba?
2. Clasificar el color de un semáforo en una fotografía.
3. Clases en el plano que *no* se separan con una recta.
4. ¿Usarías CNN para autocompletar código o una secuencia larga de texto? ¿Sí/no y qué alternativa del curso mencionarías?

### Respuestas

1. MLP porque puede aprender relaciones entre las variables numericas de una tabla para realizar una prediccion.

2. CNN porque puede identificar caracteristicas visuales como colores, bordes y formas en distintas zonas de la imagen.

3. MLP porque utiliza capas ocultas y activaciones no lineales que permiten resolver problemas que un perceptron simple no puede.

4. No utilizaria CNN porque se necesita analizar una secuencia y aprovechar el contexto anterior. Utilizaria RNN o Transformer para procesar esa informacion.

---

## 11. Pregunta 10 — Análisis: mirada de proyecto

### Preguntas

1. Train accuracy altísima y validation baja: ¿qué sospechas? ¿Qué dos preguntas le harías al equipo en la defensa?
2. ¿Por qué más neuronas o más capas no sustituyen un buen planteamiento del problema y buenos datos?
3. Escribe *tres* preguntas orales (tuyas) para verificar que distinguen perceptrón, MLP y CNN.

### Respuestas

1. Sospecharia que existe sobreajuste porque el modelo aprendio muy bien los datos de entrenamiento pero no logra funcionar igual con datos nuevos.
Los datos de entrenamiento y validacion son diferentes o existen imagenes repetidas entre ambos?
Los datos de validacion representan situaciones parecidas a las que encontrara el modelo en un caso real?

2. Porque un modelo mas grande no garantiza mejores resultados si los datos estan incompletos o no representan correctamente el problema. El modelo aprende de la informacion que recibe, por lo que necesita datos adecuados para dar buenos resultados.

3. Que hace un perceptron con los datos que recibe para generar una prediccion?
Que agrega un MLP que no tiene un perceptron de una sola capa?
Por que una CNN es mas conveniente para clasificar imagenes que un MLP?