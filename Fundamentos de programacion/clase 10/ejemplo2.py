#Elementos del mismo tipo
mi_conjunto={1, 2, 3}
print(mi_conjunto)

#Elementos de distintos tipos
my_set={1.0,'Hello', (1, 2, 3)}
print(my_set)

# Conjunto no puede contener listas
#mi_conjunto_list1={[1, 2, 3]}
#print(mi_conjunto_list1)

# Convertir a conjunto
mi_conjunto_list1 = set([1, 2, 3])
print(type(mi_conjunto_list1))
print(mi_conjunto_list1)
print(len(mi_conjunto_list1))