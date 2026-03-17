from clases.figura import Figura

class Circulo(Figura):
    def __init__(self, color, radio):
        super().__init__(color)
        self.radio = radio

    def dibujar(self):
        return "Dibujando un círculo"

    def __str__(self):
        return f"Círculo | Color: {self.color} | Radio: {self.radio}"