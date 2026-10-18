print(50*'*')
usuarios = set() # Crear un conjunto (set) vacío

print("--- SISTEMA DE REGISTRO INTERACTIVO ---")
print("El sistema no se detendrá hasta tener 4 usuarios ÚNICOS.\n")

while len(usuarios) < 4: # Mientras el conjunto tenga menos de 4 usuarios
    nuevo_usuario = input(f"Ingresar nombre de usuario ({len(usuarios)}/4): ")

    if nuevo_usuario in usuarios:    # Verificar si el usuario ya existe en el conjunto
        print(f"⚠️ Error de Duplicado: '{nuevo_usuario}' ya existe.")
        print("Saltando al siguiente intento...\n")
        continue  # Interrumpe la vuelta actual y vuelve al inicio del 'while'
        
    usuarios.add(nuevo_usuario)  # Si el usuario no existe, agregarlo al conjunto
    print(f"✅ Éxito: Usuario '{nuevo_usuario}' guardado.\n")

print("--- REGISTRO FINAL EN MEMORIA ---")
print("Conjunto final de 4 usuarios únicos:", usuarios)
print(50*'*')