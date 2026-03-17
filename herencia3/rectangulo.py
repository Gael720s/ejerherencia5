from clases.figura import Figura

class Rectangulo(Figura):
    def __init__(self, color, punto1, punto2):
        super().__init__(color)
        self.punto1 = punto1
        self.punto2 = punto2

    def dibujar(self):
        return "Dibujando un rectángulo"

    def __str__(self):
        return f"Rectángulo | Color: {self.color} | Punto1: {self.punto1} | Punto2: {self.punto2}"