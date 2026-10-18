# tupla original
tupla_original = (1, 2, 3, 4, 5)
# Índice del elemento a eliminar
indice_a_eliminar = 2
# Crear una nueva tupla excluyendo el elemento en el
# índice especifico
nueva_tupla = tupla_original[:indice_a_eliminar]+tupla_original[indice_a_eliminar+1:]
print(20*'_')
print('Tupla original:', tupla_original)
print('Nueva tupla:', nueva_tupla)
print(20*'_')
print(tupla_original[:2])
print(tupla_original[3:])