elementos = ["A", "B", "C", "D"]
for elemento in elementos:
    if elemento == "C":
        print("Encontrado")
        break
    print(elemento, end=" ")




    suma = 0
for i in range(2, 10, 3):
    suma += i
print(suma)



x = 12
y = 18
if x > 10:
    if y % 3 == 0:
        if x + y > 35:
            print("Ruta A")
        else:
            print("Ruta B")
    else:
        print("Ruta C")
else:
    print("Ruta D")



externo = 0
contador_total = 0
while externo < 2:
    externo += 1
    for interno in range(3):
        contador_total += 1
print(contador_total)


mensajes = 0
for num in range(1, 6):
    if num % 2 == 0:
        continue
    mensajes += 1
print(mensajes)