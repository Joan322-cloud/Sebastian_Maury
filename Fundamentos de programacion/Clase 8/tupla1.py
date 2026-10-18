

tup1 = ('gato', 'caballo','perro','tigre')
tup2 = (1,2,3,4,5,6,7)
print(20*'_')
print(tup1)
print(tup2)
print(20*'_')


print('tup1[-1]:', tup1[-1])
print('tup1[-2]:', tup1[-2]) # indexación
print('tup1[1]:', tup1[1])
print('tup1[2]:', tup1[2])
print('tup1[0:1]:', tup1[0:1]) # Slicing s[m:n]
print('tup1[0:2]:', tup1[0:2])
print('tup1[0:3]:', tup1[0:3])
print('tup1[0:4]:', tup1[0:4])

print(20*'_')
print(tup2.count(2)) # Cuenta el número de veces que un valor aparece en la tupla
print(tup2.index(5)) # Retorna el indice del primer elemento con el valor especificado
print(20*'_')