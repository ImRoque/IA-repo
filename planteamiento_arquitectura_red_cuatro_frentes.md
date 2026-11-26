# Red Neuronal para CUATRO FRENTES (Mision 1 - Semaforo Academico)

Para esta parte tome la Mision 1 del reporte de Cuatro Frentes donde hay que decir si un alumno esta en riesgo **verde**, **amarillo** o **rojo** al cierre del parcial

## Perceptron Simple

Un perceptron simple tiene una sola neurona y su salida solo puede ser 0 o 1 porque traza una linea para separar dos grupos

Aqui no alcanza por dos razones:

1. **Son tres clases y no dos:**
   - Una sola neurona solo dice si el dato queda de un lado de la linea o del otro y aqui la red tiene que elegir entre verde, amarillo y rojo

2. **El amarillo queda en medio:**
   - En el reporte los verdes tienen asistencia arriba de 88% y promedio arriba de 8.0 y los rojos asistencia abajo de 55% y promedio abajo de 5.2
   - Los amarillos quedan entre los dos grupos, entonces una linea podria separar verde de rojo pero no puede dejar aparte al grupo del centro
   - Ademas el riesgo no depende de una sola variable porque un alumno puede tener buen promedio pero muy poca asistencia y materias reprobadas antes y eso le cambia el riesgo


## Perceptron Multicapa

Con capas ocultas la red ya no solo suma las variables sino que las puede combinar

1. **Combina señales:**
   - Una neurona oculta puede aprender algo como *"asistencia baja"*, otra *"promedio bajo"* y otra *"tiene reprobadas anteriores"* y la siguiente capa junta esas señales para decidir el nivel de riesgo

2. **Puede separar mas de dos grupos:**
   - Con una neurona de salida por cada color la red da una probabilidad para cada clase y se queda con la mas alta, asi puede tener una zona para verde, otra para amarillo y otra para rojo


## Conclusion

- **Perceptron simple:** solo separa en dos con una linea y aqui hay tres clases con el amarillo en medio
- **Perceptron multicapa:** con las capas ocultas combina asistencia, promedio, tareas y las demas variables y con tres salidas puede elegir entre verde, amarillo y rojo


## Arquitectura del Multicapa

### 1. Capa de Entrada
Las variables del reporte escaladas entre 0 y 1:
- `asistencia_pct`: porcentaje de asistencia
- `promedio_parciales`: promedio de los parciales
- `reprobadas_previas`: materias reprobadas antes
- `tareas_entregadas`: cuantas tareas entrego
- `horas_plataforma`: horas que uso la plataforma
- `turno`: matutino (0) o vespertino (1)

En total son **6 neuronas de entrada**

### 2. Capa Oculta
- **1 capa oculta con 4 neuronas** con activacion ReLU o sigmoide
- Como en el reporte los grupos se separan bastante bien no creo que haga falta una red muy grande y con una capa oculta deberia ser suficiente para detectar cosas como asistencia baja con promedio bajo

### 3. Capa de Salida
- **3 neuronas con Softmax**, una por cada color:
  - `P(verde)` riesgo bajo
  - `P(amarillo)` riesgo medio
  - `P(rojo)` riesgo alto
- Softmax hace que las tres probabilidades sumen 1 y la que tenga el valor mas alto es la prediccion

```
 Entrada (6)            Oculta (4)          Salida (3)
 asistencia_pct  ─┐
 promedio_parc.  ─┤      ( Σ )
 reprobadas_prev ─┤      ( Σ )      ──►     P(verde)
 tareas_entreg.  ─┼──►   ( Σ )      ──►     P(amarillo)
 horas_plataf.   ─┤      ( Σ )      ──►     P(rojo)
 turno           ─┘
 (todas las entradas se conectan con todas las neuronas ocultas
  y todas las ocultas con las 3 salidas)
```

### 4. Puntos a tener en cuenta
- **Rojo es la clase con menos alumnos (25%):** por eso hay que revisar el F1 de rojo y no nada mas la accuracy ya que es el caso que mas importa no perder
- **No meter la calificacion final como entrada:** esa se conoce hasta que termina el semestre y seria leakage
- **Datos raros:** antes de entrenar hay que limpiar los casos con asistencia 0 pero con tareas entregadas como se menciono en el reporte
