# Actividad Arboles de decision y redes neuronales multicapa

**Alumno:** Daniel Adrian Roque Cortes

---

## Parte I. Conceptos y definiciones

### Pregunta 1
**¿Qué es un árbol de decisión y cuál es su objetivo principal dentro de un problema de clasificación?**

Es un modelo que va haciendo preguntas sobre las variables una despues de otra y dependiendo de la respuesta se va por un camino o por otro hasta llegar a una clase. Su objetivo es ir separando los datos en grupos cada vez mas parecidos hasta que cada grupo quede con una sola clase y asi cuando llega un dato nuevo se le hacen las mismas preguntas para saber a que clase pertenece

### Pregunta 2
**Explique con sus propias palabras los siguientes elementos de un árbol de decisión:**

- **Nodo raiz:** es la primera pregunta del arbol y se escoge con la variable que mejor separa los datos desde el inicio
- **Nodo interno:** son las preguntas que siguen despues de la raiz y van dividiendo los datos que quedaron en cada camino
- **Rama:** es cada respuesta posible de una pregunta y es lo que une un nodo con el siguiente
- **Hoja:** es donde termina el camino porque ya no hay mas preguntas y ahi esta la clase que se le asigna al dato

### Pregunta 3
**¿Qué es una red neuronal multicapa y qué función cumplen las siguientes capas?**

Es una red que tiene varias capas de neuronas conectadas donde lo que sale de una capa es la entrada de la siguiente, cada neurona multiplica sus entradas por sus pesos y le suma el sesgo y luego eso pasa por una funcion de activacion

- **Capa de entrada:** recibe los datos como vienen, una neurona por cada variable y solo los pasa a la siguiente capa
- **Capa oculta:** combina las entradas para encontrar relaciones que no se ven a simple vista y es la que hace que la red pueda resolver problemas no lineales como el XOR
- **Capa de salida:** es la que da el resultado final que puede ser una clase, una probabilidad o un numero

### Pregunta 4
**¿Qué representan los pesos y los sesgos dentro de una red neuronal? Explique también por qué sus valores cambian durante el entrenamiento.**

Los pesos dicen que tanto influye cada entrada en la neurona, si el peso es grande esa entrada importa mas y si es negativo le resta. El sesgo es un valor que se suma aparte y sirve para mover el punto donde la neurona se activa aunque las entradas sean cero

Cambian en el entrenamiento porque la red compara lo que predijo con el valor real y calcula el error, despues con backpropagation y descenso por gradiente ajusta poco a poco los pesos y sesgos para que el error baje y eso se repite muchas veces hasta que las predicciones salen cerca de lo esperado

### Pregunta 5
**¿Cuál es la principal diferencia entre la forma en que aprende un árbol de decisión y la forma en que aprende una red neuronal multicapa? Explique qué elementos aprende cada modelo.**

El arbol aprende escogiendo en cada paso que variable y que valor de corte separan mejor los datos, entonces lo que aprende son reglas o sea que preguntar, en que orden y con que umbral

La red en cambio no aprende reglas sino numeros que son los pesos y sesgos de todas las conexiones y los va ajustando con el error de cada prediccion, por eso el arbol se puede leer como un si pasa esto entonces haz esto y la red no

---

## Parte II. Análisis y aplicación

### Pregunta 6
**Detección de compras fraudulentas en un banco.**

El arbol de decision tiene la ventaja de que se puede saber que regla marco la compra como sospechosa por ejemplo un monto muy alto en una ciudad diferente a la de siempre, eso le sirve al banco para explicarle al cliente y ademas es rapido. Su desventaja es que el fraude muchas veces no se ve en una sola variable sino en combinaciones raras de hora, lugar, tipo de tienda e historial y si el arbol intenta cubrir todo eso crece mucho y se sobreajusta

La red neuronal multicapa tiene la ventaja de que puede encontrar esas combinaciones entre muchas variables como varias compras pequeñas seguidas a una hora rara en otra ciudad y como el banco tiene mucho historial de transacciones la red puede aprender bien que es lo normal para cada cliente. Su desventaja es que es dificil explicar porque rechazo una compra y necesita muchos datos ya normalizados

Yo utilizaria la red neuronal porque el banco tiene bastantes datos para entrenarla y el fraude se esconde justo en combinaciones de variables que es donde la red funciona mejor, pero no la dejaria decidir sola sino que la usaria para marcar las compras sospechosas y que se confirmen con el cliente en lugar de bloquear la tarjeta sin explicacion

### Pregunta 7
**Riesgo de reprobar con la misma precisión en ambos modelos.**

Si los dos tienen casi la misma precision yo escogeria el arbol de decision porque a los maestros les sirve saber porque un alumno esta en riesgo por ejemplo que tiene menos de 70% de asistencia y dos materias reprobadas y asi saben en que apoyarlo, con la red solo tendrian el resultado

Tambien tomaria en cuenta la cantidad de datos porque una escuela normalmente no tiene tantos registros y con pocos datos el arbol funciona bien mientras que la red se puede sobreajustar, ademas el arbol es mas facil de entrenar, de revisar y de explicarle a alguien que no sabe de IA y gasta menos recursos. Entonces si la precision es igual lo que decide es todo lo demas y ahi el arbol sale ganando

### Pregunta 8
**Hospital: la red es más precisa pero no se puede explicar.**

No creo que la precision sea suficiente porque en un hospital un error puede afectar la salud o la vida de un paciente y el medico necesita entender porque el sistema dice que alguien es prioritario o no

Si se elige la red sin pensarlo puede pasar que se equivoque y mande a esperar a un paciente grave y nadie sepa explicar porque paso ni como corregirlo, tambien los medicos podrian desconfiar del sistema y no usarlo o al reves confiar de mas y dejar de revisar. Ademas si los datos de entrenamiento tenian algun sesgo como pocos pacientes de cierta edad seria muy dificil darse cuenta

Por eso yo usaria la red solo como apoyo para el medico y no como la decision final, y si no hay forma de explicar sus resultados preferiria el arbol aunque sea un poco menos preciso

### Pregunta 9
**Pedido: el árbol dice "a tiempo" y la red "probablemente tarde".**

Con un solo pedido no se puede saber cual tiene la razon, lo que haria es revisar como les fue a los dos modelos con datos de prueba que no se usaron para entrenar viendo accuracy, precision, recall y F1 sobre todo en la clase de llega tarde que es la que importa detectar, y tambien la matriz de confusion para ver cual se equivoca mas diciendo a tiempo cuando en realidad llego tarde

Tambien veria la probabilidad que da la red porque no es lo mismo que diga tarde con 52% que con 90%, y el camino que siguio el arbol para ver con que regla lo decidio y si tomo en cuenta cosas como el clima o el trafico. Revisaria si ese pedido se parece a los datos con los que se entrenaron o si es un caso raro como una tormenta en hora pico y al final compararia con lo que realmente paso con ese pedido y con otros parecidos

### Pregunta 10
**Sistema para otorgar créditos.**

Yo utilizaria el arbol de decision para tomar la decision final porque cuando a alguien le niegan un credito tiene derecho a saber porque y el banco tiene que poder justificarlo, con el arbol se puede decir que fue rechazado porque sus ingresos son menores a cierta cantidad y tiene pagos atrasados

Las ventajas de esto son que las decisiones se pueden explicar y revisar, es mas facil ver si el modelo esta siendo injusto con algun grupo de personas y el cliente sabe que tiene que mejorar para que se lo aprueben despues. Los riesgos son que al ser menos preciso el banco podria aprobar creditos a personas que no van a pagar o rechazar a personas que si pagarian, y si el arbol crece demasiado se puede sobreajustar

Si creo que se pueden usar los dos en el mismo sistema, la red podria servir como primer filtro para marcar los casos dudosos y el arbol para tomar y explicar la decision, o tambien cuando los dos modelos no coincidan que el caso lo revise una persona y asi se aprovecha la precision de la red sin perder la explicacion del arbol

---

## Explicar la afirmación
**"No existe un algoritmo de Inteligencia Artificial que sea el mejor para todos los problemas."**

En todos los ejercicios la respuesta fue cambiando segun el problema, la red suele tener mejor precision cuando hay patrones complicados como en el fraude pero la precision no es lo unico que importa porque en el hospital y en los creditos se necesita explicar la decision y ahi el arbol tiene ventaja por su interpretabilidad

Tambien depende de la cantidad de datos ya que con muchos datos como en el banco la red aprovecha mejor la informacion y con pocos como en la escuela el arbol funciona igual y es mas sencillo, y de la complejidad del problema porque si se puede resolver con reglas claras basta con un arbol pero si depende de muchas variables combinadas conviene la red. Por ultimo estan las consecuencias de equivocarse, si un error es grave como en la salud o el dinero de una persona se necesita poder revisar porque paso

Entonces el mejor algoritmo depende de lo que se necesite en cada caso y hay que ver el problema, los datos y que pasa si el modelo se equivoca para escoger el modelo
