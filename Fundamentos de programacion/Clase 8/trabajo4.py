contador_par = 0
contador_impar = 0

for i in range(15, 101):
    if i % 2 == 0:
        contador_par = contador_par + 1
        print(f"-> {i} es PAR")
    else:
        contador_impar = contador_impar + 1
        print(f"-> {i} es IMPAR")
    if contador_par == 10 and contador_impar == 10:
        break

print(50 * "-")
print(f"Total de números impares encontrados: {contador_impar}")
print(f"Total de números pares encontrados: {contador_par}")
print("Programa terminado correctamente.")
print(50 * "-")