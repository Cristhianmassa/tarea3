import random


class Agente:
    def __init__(self, cuadricula):
        self.choque = 0
        self.cuadricula = cuadricula
        self.orientacion = "D"  # Arriba por defecto

        # Elegir una celda en blanco aleatoria para empezar
        posiciones_libres = [
            (i, j)
            for i in range(cuadricula.m)
            for j in range(cuadricula.n)
            if cuadricula.grid[i][j] == "░"
        ]
        self.x, self.y = random.choice(posiciones_libres)

        # registrar el agente en la cuadricula
        cuadricula.agente = self

    @property
    def posicion(self):
        return (self.x, self.y)

    def __repr__(self):
        return f"Agente en {self.posicion}, orientación: {self.orientacion}"

    def avanzar(self):
        # Movimientos según la orientación
        movimientos = {
            "A": (-1, 0),  # Arriba
            "B": (1, 0),  # Abajo
            "I": (0, -1),  # Izquierda
            "D": (0, 1),  # Derecha
        }

        dx, dy = movimientos[self.orientacion]
        nuevo_x, nuevo_y = self.x + dx, self.y + dy

        # Verificar que esté dentro de los límites
        if 0 <= nuevo_x < self.cuadricula.m and 0 <= nuevo_y < self.cuadricula.n:
            self.x, self.y = nuevo_x, nuevo_y
            self.choque = 0  # no hubo choque
            return True
        else:
            self.choque = 1  # hubo choque
            return False


    def cuerpo_camera(self):
        """
        Retorna:
          - 1 si la celda actual está pintada ("O")
          - 0 si la celda actual está en blanco ("░")
          - None si el agente no está colocado (self.pos is None)
        """
        if self.posicion  is None:
            return None
        r, c = self.posicion
        return 1 if self.cuadricula.grid[r][c] == "O" else 0

