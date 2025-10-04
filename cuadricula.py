import random
from agente import Agente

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

    print("Celdas oscuras:", cuad.contar_oscuras())
    # print("Posiciones oscuras:", cuad.posiciones_oscuras())
    # print(cuad.estado_celda(0, 2))
    # print(cuad.estado_celda(3, 5))
    # print("El agente está en:", cuad.agente.posicion)
    print("El agente está en:", cuad.agente)

    print("Inicial:", ag.posicion, "orientación:", ag.orientacion)

    if ag.avanzar():
        print("Se movió a:", ag.posicion, "Choque:", ag.choque)
    else:
        print("No se movió. Choque:", ag.choque)
        print("Se quedo a:", ag.posicion)