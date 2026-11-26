#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>

/*
 * Perceptron modificado para resolver XOR
 *
 * El perceptron de una sola neurona no puede con XOR porque los puntos
 * (0,1) y (1,0) no se pueden separar de (0,0) y (1,1) con una sola recta.
 * Por eso aqui se usa una red 2-2-1:
 *   - 2 entradas (x0, x1)
 *   - 1 capa oculta con 2 neuronas
 *   - 1 neurona de salida
 * Todas con sigmoide y entrenadas con backpropagation.
 */

#define epoca 100000
#define K 0.5f   // tasa de aprendizaje

// Funcion de entrenamiento (un ejemplo a la vez)
float EntNt(float x0, float x1, float target);
// Funcion para calcular la salida con los pesos ya entrenados
float InitNt(float x0, float x1);
// Sigmoide
float sigmoide(float s);
// Pesos aleatorios
void pesos_initNt(void);

float PesosOculta[2][2];  // PesosOculta[neurona][entrada]
float BiasOculta[2];
float PesosSalida[2];     // un peso por cada neurona oculta
float BiasSalida;
float Error;

float aleatorio(void)
{
    // numero entre -1 y 1
    return ((float)rand() / RAND_MAX) * 2.0f - 1.0f;
}

void pesos_initNt(void)
{
    int i, j;
    for (j = 0; j < 2; j++) {
        for (i = 0; i < 2; i++) {
            PesosOculta[j][i] = aleatorio();
        }
        BiasOculta[j] = aleatorio();
        PesosSalida[j] = aleatorio();
    }
    BiasSalida = aleatorio();
}

float sigmoide(float s)
{
    // en la version anterior faltaba la exponencial
    return 1.0f / (1.0f + expf(-s));
}

float EntNt(float x0, float x1, float target)
{
    float x[2] = {x0, x1};
    float h[2];             // salidas de la capa oculta
    float deltaOculta[2];
    float deltaSalida;
    float out;
    int i, j;

    // 1. Hacia adelante
    for (j = 0; j < 2; j++) {
        h[j] = sigmoide(PesosOculta[j][0] * x[0] + PesosOculta[j][1] * x[1] + BiasOculta[j]);
    }
    out = sigmoide(PesosSalida[0] * h[0] + PesosSalida[1] * h[1] + BiasSalida);

    // 2. Error en la salida
    Error = target - out;
    deltaSalida = Error * out * (1.0f - out);

    // 3. Error que le toca a cada neurona oculta
    //    (se calcula antes de cambiar los pesos de salida)
    for (j = 0; j < 2; j++) {
        deltaOculta[j] = deltaSalida * PesosSalida[j] * h[j] * (1.0f - h[j]);
    }

    // 4. Ajuste de pesos de la capa de salida
    for (j = 0; j < 2; j++) {
        PesosSalida[j] += K * deltaSalida * h[j];
    }
    BiasSalida += K * deltaSalida;

    // 5. Ajuste de pesos de la capa oculta
    for (j = 0; j < 2; j++) {
        for (i = 0; i < 2; i++) {
            PesosOculta[j][i] += K * deltaOculta[j] * x[i];
        }
        BiasOculta[j] += K * deltaOculta[j];
    }

    return out;
}

float InitNt(float x0, float x1)
{
    float h0 = sigmoide(PesosOculta[0][0] * x0 + PesosOculta[0][1] * x1 + BiasOculta[0]);
    float h1 = sigmoide(PesosOculta[1][0] * x0 + PesosOculta[1][1] * x1 + BiasOculta[1]);
    return sigmoide(PesosSalida[0] * h0 + PesosSalida[1] * h1 + BiasSalida);
}

void imprimir_pesos(void)
{
    printf("Oculta 1: w = %f, %f  bias = %f\n", PesosOculta[0][0], PesosOculta[0][1], BiasOculta[0]);
    printf("Oculta 2: w = %f, %f  bias = %f\n", PesosOculta[1][0], PesosOculta[1][1], BiasOculta[1]);
    printf("Salida:   w = %f, %f  bias = %f\n", PesosSalida[0], PesosSalida[1], BiasSalida);
}

int main()
{
    int i = 0;

    srand((unsigned)time(NULL));
    pesos_initNt();

    //  x0  x1  XOR
    //  1   1   0
    //  1   0   1
    //  0   1   1
    //  0   0   0
    while (i < epoca) {
        EntNt(1, 1, 0);
        EntNt(1, 0, 1);
        EntNt(0, 1, 1);
        EntNt(0, 0, 0);

        if (i % 10000 == 0) {
            printf("------------------------\n");
            printf("Epoca %d\n", i);
            printf("1,1 = %f\n", InitNt(1, 1));
            printf("1,0 = %f\n", InitNt(1, 0));
            printf("0,1 = %f\n", InitNt(0, 1));
            printf("0,0 = %f\n", InitNt(0, 0));
            printf("Error = %f\n", Error);
        }
        i++;
    }

    printf("\n======== Resultados ========\n");
    printf("1,1 = %f -> %d\n", InitNt(1, 1), InitNt(1, 1) >= 0.5f);
    printf("1,0 = %f -> %d\n", InitNt(1, 0), InitNt(1, 0) >= 0.5f);
    printf("0,1 = %f -> %d\n", InitNt(0, 1), InitNt(0, 1) >= 0.5f);
    printf("0,0 = %f -> %d\n", InitNt(0, 0), InitNt(0, 0) >= 0.5f);
    printf("\nPesos finales\n");
    imprimir_pesos();

    // Con solo 2 neuronas ocultas a veces se queda atorada en un minimo local
    // (las salidas se quedan cerca de 0.5). Si pasa, se vuelve a correr y
    // como los pesos iniciales son aleatorios normalmente ya converge.

    return 0;
}
