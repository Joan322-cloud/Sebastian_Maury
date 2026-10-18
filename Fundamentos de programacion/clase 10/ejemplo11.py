# Operator Difference =  A - B
conjunto_estudiantes = {'luis', 'juan', 'miguel', 'antonio',
                     'gustavo', 'jose','angel','alfredo'}
estudiante_contratados= ['antonio','luis', 'gustavo']
estudiantes_sin_trabajo = set(conjunto_estudiantes) - set (estudiante_contratados)
print('Estudiantes aún por conseguir trabajo:\n ', estudiantes_sin_trabajo)