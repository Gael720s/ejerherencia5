class Figura:
    def __init__(self, color):
        self.color = color

    def dibujar(self):
        return "Dibujando figura..."

    def establecerColor(self, color):
        self.color = color

    def obtenerColor(self):
        return self.color

    def __str__(self):
        return f"Figura | Color: {self.color}"