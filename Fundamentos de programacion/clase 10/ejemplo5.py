conjunto = {1, 2, 3, 4, 5}
# Elimina un elemento
conjunto.remove(2)
print(conjunto)

conjunto = {1, 2, 3, 4, 5}
# Elimina un elemento ( sin error si no existe)
conjunto.discard(3)
print(conjunto)
