 #Este programa calcula la ley de Ohm
print("Ley de Ohm")
print("Selecciona la opción")
opcion = int(input("1=Voltaje, 2=Corriente, 3=Resistencia: "))

try:
	if opcion == 1:
		# Calcular voltaje: V = I * R
		corriente = float(input("Ingresa la corriente (A): "))
		resistencia = float(input("Ingresa la resistencia (Ohms): "))
		voltaje = corriente * resistencia
		print(f"El voltaje es: {voltaje} V")
	elif opcion == 2:
		# Calcular corriente: I = V / R
		voltaje = float(input("Ingresa el voltaje (V): "))
		resistencia = float(input("Ingresa la resistencia (Ohms): "))
		if resistencia == 0:
			print("Error: La resistencia no puede ser cero.")
		else:
			corriente = voltaje / resistencia
			print(f"La corriente es: {corriente} A")
	elif opcion == 3:
		# Calcular resistencia: R = V / I
		voltaje = float(input("Ingresa el voltaje (V): "))
		corriente = float(input("Ingresa la corriente (A): "))
		if corriente == 0:
			print("Error: La corriente no puede ser cero.")
		else:
			resistencia = voltaje / corriente
			print(f"La resistencia es: {resistencia} Ohms")
	else:
		print("Opción no válida.")
except ValueError:
	print("Error: Ingresa valores numéricos válidos.")
