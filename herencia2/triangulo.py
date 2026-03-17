from clases.figura import Figura

class Triangulo(Figura):
    def __init__(self, color, base, altura):
        super().__init__(color)
        self.base = base
        self.altura = altura

    def dibujar(self):
        return "Dibujando un triángulo"

    def __str__(self):
        return f"Triángulo | Color: {self.color} | Base: {self.base} | Altura: {self.altura}"