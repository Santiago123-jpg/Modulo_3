import json
import os

# Nombre del archivo JSON
ARCHIVO = "usuarios.json"

# Función para cargar los datos desde el archivo
def cargar_datos():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

# Función para guardar los datos en el archivo
def guardar_datos(datos):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

# Crear usuario
def crear_usuario():
    print("\n--- Crear usuario ---")
    nombre = input("Nombre: ")
    apellidos = input("Apellidos: ")
    direccion = input("Dirección: ")
    telefono = input("Teléfono: ")
    ficha = input("Ficha: ")

    nuevo_usuario = {
        "nombre": nombre,
        "apellidos": apellidos,
        "direccion": direccion,
        "telefono": telefono,
        "ficha": ficha
    }

    datos = cargar_datos()
    datos.append(nuevo_usuario)
    guardar_datos(datos)
    print(" Usuario agregado correctamente.\n")

# Leer usuarios
def leer_usuarios():
    print("\n--- Lista de usuarios ---")
    datos = cargar_datos()
    if not datos:
        print("No hay usuarios registrados.")
        return
    for i, usuario in enumerate(datos, start=1):
        print(f"\nUsuario #{i}")
        for clave, valor in usuario.items():
            print(f"{clave.capitalize()}: {valor}")
    print()

# Actualizar usuario
def actualizar_usuario():
    print("\n--- Actualizar usuario ---")
    datos = cargar_datos()
    if not datos:
        print(" No hay usuarios para actualizar.")
        return

    leer_usuarios()
    indice = int(input("Ingrese el número del usuario a actualizar: ")) - 1

    if 0 <= indice < len(datos):
        print("Deja en blanco si no quieres cambiar el campo.\n")
        usuario = datos[indice]

        nombre = input(f"Nuevo nombre ({usuario['nombre']}): ") or usuario['nombre']
        apellidos = input(f"Nuevos apellidos ({usuario['apellidos']}): ") or usuario['apellidos']
        direccion = input(f"Nueva dirección ({usuario['direccion']}): ") or usuario['direccion']
        telefono = input(f"Nuevo teléfono ({usuario['telefono']}): ") or usuario['telefono']
        ficha = input(f"Nueva ficha ({usuario['ficha']}): ") or usuario['ficha']

        datos[indice] = {
            "nombre": nombre,
            "apellidos": apellidos,
            "direccion": direccion,
            "telefono": telefono,
            "ficha": ficha
        }

        guardar_datos(datos)
        print("Usuario actualizado correctamente.\n")
    else:
        print("Número inválido.\n")

# Eliminar usuario
def eliminar_usuario():
    print("\n--- Eliminar usuario ---")
    datos = cargar_datos()
    if not datos:
        print("No hay usuarios para eliminar.")
        return

    leer_usuarios()
    indice = int(input("Ingrese el número del usuario a eliminar: ")) - 1

    if 0 <= indice < len(datos):
        eliminado = datos.pop(indice)
        guardar_datos(datos)
        print(f" Usuario '{eliminado['nombre']} {eliminado['apellidos']}' eliminado.\n")
    else:
        print(" Número inválido.\n")

# Menú principal
def menu():
    while True:
        print("===== MENÚ PRINCIPAL =====")
        print("1. Crear usuario")
        print("2. Actualizar usuario")
        print("3. Leer usuarios")
        print("4. Eliminar usuario")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            crear_usuario()
        elif opcion == "2":
            actualizar_usuario()
        elif opcion == "3":
            leer_usuarios()
        elif opcion == "4":
            eliminar_usuario()
        elif opcion == "5":
            print(" Saliendo del programa...")
            break
        else:
            print("Opción inválida, intenta de nuevo.\n")

# Ejecución
if __name__ == "__main__":
    menu()