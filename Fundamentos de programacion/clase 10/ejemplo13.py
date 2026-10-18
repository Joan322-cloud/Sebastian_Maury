# Detectar coincidencias
datos_A = {'Juan', 'Ana', 'Luis'}
datos_B = {'Ana', 'Pedro', 'Luis'}
print('Detectar Coincidencias: ' , datos_A & datos_B)
#---------------------------------------------------------
#Usamos comprensión de conjuntos para aplicar .lower() elemento por elemento
datos_A_min = {nombre.lower() for nombre in datos_A}
datos_B_min = {nombre.lower() for nombre in datos_B}

# Ahora que todos los strings están homogeneizados, cruzamos los datos
coincidencias = datos_A_min & datos_B_min

print('Detectar Coincidencias (Minusculas): ', coincidencias)