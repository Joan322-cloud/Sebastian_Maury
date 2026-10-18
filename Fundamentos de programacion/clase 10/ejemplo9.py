conjunto = {1, 2, 3, 4, 5,5, 2}
# Comprobar si un operador pertenece a un conjunto
for numero in conjunto:
    print(numero)

data = 'universidad de ingeniería y tecnología'
unicos = set(data)

data = list(data)
for ele in unicos:
    data.remove(ele)
print('Caracteres repetidos =  ' , set(data))
