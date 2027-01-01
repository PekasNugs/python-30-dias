# Ask the user for two points in 2D space.
while True:
    try:
        coordA = input("Escribe los valores X y Y para el punto 'A'; separados por coma: ")
        xA, yA = map(float, coordA.split(","))
        coordB = input("Escribe los valores X y Y para el punto 'B'; separados por coma: ")
        xB, yB = map(float, coordB.split(","))
        break
    except ValueError:
        print("Formato inválido. Asegúrate de escribir dos números separados por coma (ej. 4.3, -3.6).")
print(f"Coordenadas punto A: ({xA}, {yA})")
print(f"Coordenadas punto B: ({xB}, {yB})")
# Calculate the distance between them.
import math
first = (xA, yA)
second = (xB, yB)
length = math.dist(first, second)
print(f"Distancia entre dos puntos: {length:.2f}")
# Calculate the midpoint between them.
def middle(xA, yA, xB, yB):
    return (xA + xB) / 2, (yA + yB) / 2
mid_x, mid_y = middle(xA, yA, xB, yB)
print(f"El punto medio entre A y B es: ({mid_x:.2f}, {mid_y:.2f})")