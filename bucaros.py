pregunta = input("¿Debió ganar el Bucaros? (si/no): ").strip().lower()

if pregunta == "si":
    print("dale bro")
elif pregunta == "no":
    print("puro incha del Santa Fe")
elif pregunta == "calculadora":
    print("accediendo calculadora....")
    numero1 = int(input("introduce tu primer numero"))
    numero2 = int(input("introduce el segundo numero"))
    resultado = numero1 + numero2 
    print(f"tu numero es {resultado}")
else:
    print("esa respuesta la desconozco we")
