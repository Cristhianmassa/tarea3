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

        self.celdas_marcadas = set()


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

    def leer_sensores(self):
        m, n = self.cuadricula.m, self.cuadricula.n
        x, y = self.posicion

        # Valor del cuerpo
        cuerpo = 1 if self.cuadricula.grid[x][y] == "O" else 0

        # Movimientos del centro según orientación
        movimientos_centro = {
            "A": (-1, 0),  # Arriba
            "B": (1, 0),   # Abajo
            "I": (0, -1),  # Izquierda
            "D": (0, 1)    # Derecha
        }
        dx, dy = movimientos_centro[self.orientacion]
        cx, cy = x + dx, y + dy

        # Centro
        if 0 <= cx < m and 0 <= cy < n:
            centro = 1 if self.cuadricula.grid[cx][cy] == "O" else 0
        else:
            centro = 0  # fuera de límites

        # Diagonal izquierda y derecha del centro según orientación
        if self.orientacion == "A":  # Arriba
            izq = 1 if (0 <= cx < m and 0 <= cy-1 < n and self.cuadricula.grid[cx][cy-1] == "O") else 0
            der = 1 if (0 <= cx < m and 0 <= cy+1 < n and self.cuadricula.grid[cx][cy+1] == "O") else 0
        elif self.orientacion == "B":  # Abajo
            izq = 1 if (0 <= cx < m and 0 <= cy+1 < n and self.cuadricula.grid[cx][cy+1] == "O") else 0
            der = 1 if (0 <= cx < m and 0 <= cy-1 < n and self.cuadricula.grid[cx][cy-1] == "O") else 0
        elif self.orientacion == "D":  # Derecha
            izq = 1 if (0 <= cx-1 < m and 0 <= cy < n and self.cuadricula.grid[cx-1][cy] == "O") else 0
            der = 1 if (0 <= cx+1 < m and 0 <= cy < n and self.cuadricula.grid[cx+1][cy] == "O") else 0
        else:  # Izquierda
            izq = 1 if (0 <= cx+1 < m and 0 <= cy < n and self.cuadricula.grid[cx+1][cy] == "O") else 0
            der = 1 if (0 <= cx-1 < m and 0 <= cy < n and self.cuadricula.grid[cx-1][cy] == "O") else 0

        return cuerpo, izq, centro, der

    def decidir_accion(self, cuerpo, izq, centro, der):
        """
        Devuelve las acciones según los sensores y las reglas definidas.
        Retorna: (accion1, accion2)
        """
        # Regla 0: choque (ya definido en self.choque)
        if self.choque == 1:
            return "Rotar -90", "-"  # siempre girar izquierda al chocar

        # Combinación de sensores como ID
        # ID = cuerpo*8 + izq*4 + centro*2 + der*1  (código binario)
        id_regla = cuerpo * 8 + izq * 4 + centro * 2 + der * 1

        # Diccionario de acciones por ID
        reglas = {
            0: ("Avanzar", "-"),  # 0000
            1: ("Avanzar", "Rotar +90"),  # 0001
            2: ("Avanzar", "MarcaPisoOscuro"),  # 0010
            3: ("Avanzar", "MarcaPisoOscuro"),  # 0011
            4: ("Avanzar", "Rotar -90"),  # 0100
            5: ("Avanzar", "Rotar -90"),  # 0101
            6: ("Avanzar", "MarcaPisoOscuro"),  # 0110
            7: ("Avanzar", "MarcaPisoOscuro"),  # 0111
            8: ("Avanzar", "-"),  # 1000
            9: ("Avanzar", "Rotar +90"),  # 1001  (Regla 10)
            10: ("Avanzar", "MarcaPisoOscuro"),  # 1010
            11: ("Avanzar", "MarcaPisoOscuro"),  # 1011
            12: ("Avanzar", "Rotar -90"),  # 1100
            13: ("Avanzar", "Rotar -90"),  # 1101
            14: ("Avanzar", "MarcaPisoOscuro"),  # 1110
            15: ("Avanzar", "MarcaPisoOscuro")  # 1111
        }

        # Retornar las acciones según la regla correspondiente
        return reglas.get(id_regla, ("Avanzar", "-"))

    def rotar(self, angulo):
        """
        Gira la orientación del agente.
        angulo: -90 (izquierda) o +90 (derecha)
        """
        # Orden de orientaciones en sentido horario
        orientaciones = ["A", "D", "B", "I"]  # Arriba, Derecha, Abajo, Izquierda
        idx = orientaciones.index(self.orientacion)

        if angulo == -90:  # giro a la izquierda
            self.orientacion = orientaciones[(idx - 1) % 4]
        elif angulo == 90:  # giro a la derecha
            self.orientacion = orientaciones[(idx + 1) % 4]
        else:
            raise ValueError("Solo se permite girar ±90°")

    def marcar_piso_oscuro(self):
        if self.cuadricula.grid[self.x][self.y] == "O":
            self.celdas_marcadas.add((self.x, self.y))

    def ejecutar_paso(self, posiciones_visitadas):
        """
        Ejecuta un paso del agente según reglas.
        posiciones_visitadas: set de (x, y, orientacion) para detectar bucles
        Retorna False si entra en bucle, True si sigue
        """
        # 1️⃣ Leer sensores
        cuerpo, izq, centro, der = self.leer_sensores()

        # 2️⃣ Decidir acciones
        accion1, accion2 = self.decidir_accion(cuerpo, izq, centro, der)

        # 3️⃣ Ejecutar accion1
        if accion1 == "Avanzar":
            self.avanzar()

        # 4️⃣ Ejecutar accion2
        if accion2 == "Rotar -90":
            self.rotar(-90)
        elif accion2 == "Rotar +90":
            self.rotar(90)
        elif accion2 == "MarcaPisoOscuro":
            self.marcar_piso_oscuro()

        # 5️⃣ Registrar posición + orientación
        estado_actual = (self.x, self.y, self.orientacion)
        if estado_actual in posiciones_visitadas:
            return False  # entró en bucle
        posiciones_visitadas.add(estado_actual)

        return True  # sigue funcionando