mensaje = "Voy a repasar Python por lo menos 1 hora diaria."
contador_a = 0
contador_n = 0

for i in mensaje:
    if i == "a":
        contador_a = contador_a + 1
    elif i == "n":
        contador_n = contador_n + 1

print("===ANALIZADOR SINTÁCTICO DE TEXTO (STRING PARSER)===")
print(" ")
print(f"Texto analizado: '{mensaje}'")
print(50*"-")
print(f"Frecuencia detectada para la vocal 'a': {contador_a} veces.")
print(f"Frecuencia detectada para la letra 'n': {contador_n} veces.")
print(50*"-")