from herencia1.circulo import Circulo
from herencia2.triangulo import Triangulo
from herencia3.rectangulo import Rectangulo

print("=== MENÚ DE FIGURAS ===")
print("1. Círculo")
print("2. Triángulo")
print("3. Rectángulo")

opcion = input("Elige una opción: ")

if opcion == "1":
    color = input("Color del círculo: ")
    radio = float(input("Radio: "))
    figura = Circulo(color, radio)

elif opcion == "2":
    color = input("Color del triángulo: ")
    base = float(input("Base: "))
    altura = float(input("Altura: "))
    figura = Triangulo(color, base, altura)

elif opcion == "3":
    color = input("Color del rectángulo: ")
    x1 = float(input("Punto1 X: "))
    y1 = float(input("Punto1 Y: "))
    x2 = float(input("Punto2 X: "))
    y2 = float(input("Punto2 Y: "))
    figura = Rectangulo(color, (x1, y1), (x2, y2))

else:
    print("Opción inválida")
    exit()

print("\n=== RESULTADO ===")
print(figura)
print(figura.dibujar())