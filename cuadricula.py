import random
from agente import Agente
import pandas as pd
import time

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

class Cuadricula:
    def __init__(self, m, n, o):
        self.agente = None
        self.m = m  # filas
        self.n = n  # columnas
        self.o = o  # porcentaje de oscuras (0-100)
        self.grid = [["░" for _ in range(n)] for _ in range(m)]
        self._pintar_aleatorias()

    def _pintar_aleatorias(self):
        total_celdas = self.m * self.n
        cantidad_oscuras = int(total_celdas * self.o / 100)

        # obtener posiciones aleatorias sin repetir
        posiciones = random.sample(
            [(i, j) for i in range(self.m) for j in range(self.n)],
            cantidad_oscuras
        )

        for i, j in posiciones:
            self.grid[i][j] = "O"

    def imprimir(self, agente=None):
        for i in range(self.m):
            fila = ""
            for j in range(self.n):
                if agente is not None and agente.posicion == (i, j):
                    fila += "A "
                else:
                    fila += self.grid[i][j] + " "
            print(fila)

    def contar_oscuras(self):
        return sum(celda == "O" for fila in self.grid for celda in fila)

    def posiciones_oscuras(self):
        return [(i, j) for i, fila in enumerate(self.grid) for j, celda in enumerate(fila) if celda == "O"]

    def estado_celda(self, fila, columna):
        if 0 <= fila < self.m and 0 <= columna < self.n:
            return self.grid[fila][columna]
        else:
            raise IndexError("La posición está fuera de la cuadricula")

    def colocar_agente_aleatorio(self):
        # buscar todas las posiciones blancas
        blancas = [(i, j) for i, fila in enumerate(self.grid) for j, celda in enumerate(fila) if celda == "░"]

        if not blancas:
            raise ValueError("No hay celdas blancas disponibles para colocar el agente")

        # elegir una posición al azar
        self.agente = random.choice(blancas)

    def posicion_agente(self):
        if self.agente is None:
            return None
        return self.agente

# Ejemplo de uso
if __name__ == "__main__":
    cuad = Cuadricula(5, 10, 40)  # 5 filas, 8 columnas, 30% oscuras
    ag = Agente(cuad)
    cuad.imprimir(agente=ag)

    #print("Celdas oscuras:", cuad.contar_oscuras())
    # print("Posiciones oscuras:", cuad.posiciones_oscuras())
    # print(cuad.estado_celda(0, 2))
    # print(cuad.estado_celda(3, 5))
    # print("El agente está en:", cuad.agente.posicion)
    #print("El agente está en:", cuad.agente)
    #print("Inicial:", ag.posicion, "orientación:", ag.orientacion)
    #if ag.avanzar():
    #    print("Se movió a:", ag.posicion, "Choque:", ag.choque)
    #else:
    #    print("No se movió. Choque:", ag.choque)
    #    print("Se quedo a:", ag.posicion)

    recorrido = []
    posiciones_visitadas = set()
    iteracion = 0

    start_time = time.time()

    while True:
        iteracion += 1

        # Posición y orientación antes del paso
        pos = ag.posicion
        orientacion = ag.orientacion

        # Leer sensores
        cuerpo, izq, centro, der = ag.leer_sensores()

        # Decidir acción
        accion1, accion2 = ag.decidir_accion(cuerpo, izq, centro, der)

        # Guardar id de regla aplicada
        id_regla = cuerpo * 8 + izq * 4 + centro * 2 + der * 1

        # Ejecutar acciones
        if accion1 == "Avanzar":
            ag.avanzar()

        if accion2 == "Rotar -90":
            ag.rotar(-90)
        elif accion2 == "Rotar +90":
            ag.rotar(90)
        elif accion2 == "MarcaPisoOscuro":
            ag.marcar_piso_oscuro()

        # Si chocó, girar automáticamente (ejemplo: 90° a la derecha)
        if ag.choque:
            ag.rotar(90)

        # Posición, orientación y choque después de las acciones
        pos2 = ag.posicion
        orientacion2 = ag.orientacion
        choque = ag.choque

        # Guardar toda la info en la lista
        recorrido.append({
            "iteracion": iteracion,
            "pos": pos,
            "orientacion": orientacion,
            "cuerpo": cuerpo,
            "izq": izq,
            "centro": centro,
            "der": der,
            "choque": choque,
            "regla": id_regla,
            "accion1": accion1,
            "accion2": accion2,
            "pos2": pos2,
            "orientacion2": orientacion2
        })

        # Detectar bucle usando la posición y orientación después de ejecutar acciones
        estado_actual = (*ag.posicion, ag.orientacion)
        if estado_actual in posiciones_visitadas:
            break
        posiciones_visitadas.add(estado_actual)

    end_time = time.time()
    tiempo_total = end_time - start_time

    # Convertir a DataFrame y mostrar
    df_recorrido = pd.DataFrame(recorrido)
    print(df_recorrido)

    # Estadísticas de eficiencia
    total_oscuras = cuad.contar_oscuras()
    marcadas = len(ag.celdas_marcadas)
    eficiencia = (marcadas / total_oscuras) * 100 if total_oscuras > 0 else 0

    print("\nCuadrícula final:")
    cuad.imprimir(agente=ag)

    print(f"\nCeldas oscuras marcadas: {marcadas}")
    print(f"Total de celdas oscuras: {total_oscuras}")
    print(f"Eficiencia del agente: {eficiencia:.2f}%")
    print(f"Tiempo total de simulación: {tiempo_total:.4f} segundos")