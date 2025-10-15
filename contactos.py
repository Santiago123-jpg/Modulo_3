import csv, os

ARCHIVO = "usuarios.csv"
CAMPOS = ["nombre", "apellidos", "direccion", "telefono", "ficha"]

def cargar():
    if not os.path.exists(ARCHIVO):
        return []
    with open(ARCHIVO, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def guardar(datos):
    with open(ARCHIVO, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(datos)

def crear():
    datos = cargar()
    usuario = {c: input(f"{c.capitalize()}: ") for c in CAMPOS}
    datos.append(usuario)
    guardar(datos)
    print("Usuario agregado.\n")

def leer():
    datos = cargar()
    if not datos:
        print("No hay usuarios.\n"); return
    for i, u in enumerate(datos, 1):
        print(f"\nUsuario {i}:")
        for k, v in u.items():
            print(f"  {k.capitalize()}: {v}")
    print()

def actualizar():
    datos = cargar()
    leer()
    try:
        i = int(input("Número de usuario a actualizar: ")) - 1
        u = datos[i]
        for c in CAMPOS:
            nuevo = input(f"{c.capitalize()} ({u[c]}): ")
            if nuevo: u[c] = nuevo
        guardar(datos)
        print("Usuario actualizado.\n")
    except:
        print("Opción inválida.\n")

def eliminar():
    datos = cargar()
    leer()
    try:
        i = int(input("Número de usuario a eliminar: ")) - 1
        elim = datos.pop(i)
        guardar(datos)
        print(f" Usuario '{elim['nombre']} {elim['apellidos']}' eliminado.\n")
    except:
        print("Opción inválida.\n")

def menu():
    while True:
        print("1. Crear\n2. Actualizar\n3. Leer\n4. Eliminar\n5. Salir")
        op = input("Elige una opción: ")
        if op == "1": crear()
        elif op == "2": actualizar()
        elif op == "3": leer()
        elif op == "4": eliminar()
        elif op == "5": break
        else: print(" Opción inválida.\n")

if _name_ == "_main_":
    menu()