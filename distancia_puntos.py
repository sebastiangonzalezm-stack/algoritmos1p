# Programa para calcular la distancia entre dos puntos en el plano
import math

# Solicitar las coordenadas del primer punto
x1 = float(input("Ingrese la coordenada x1: "))
y1 = float(input("Ingrese la coordenada y1: "))

# Solicitar las coordenadas del segundo punto
x2 = float(input("Ingrese la coordenada x2: "))
y2 = float(input("Ingrese la coordenada y2: "))

# Calcular la distancia usando la fórmula
distancia = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

# Imprimir el resultado
print(f"La distancia entre los puntos es: {distancia}")
