"""1) Hacer un programa que gestiones datos para una escuela. El programa tiene que ser capaz de:
a) Llevar un registro de todos los datos de alumnos de la escuela (Nombre, Apellido,
fecha de nacimiento, DNI, Nombre de Tutor, registro de todas las notas, cantidad de
faltas, cantidad de amonestaciones recibidas.
b) Mostrar los datos de cada alumno
c) Modificar los datos de los alumnos
d) Agregar alumnos
e) Expulsar alumnos
f) Dar Persistencia a los Datos del programa mediante la implementación Archivos"""


import os

FILENAME = "alumnos.txt"

def cargar_alumnos():
    alumnos = {}
    if not os.path.exists(FILENAME):
        return alumnos
    with open(FILENAME, "r", encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue
            partes = linea.split("|")
            # asegurar que tenga todas las partes
            if len(partes) < 9:
                continue
            id_, nombre, apellido, fecha_nac, dni, tutor, notas_s, faltas, amon = partes[:9]
            notas = [float(n) for n in notas_s.split(";") if n.strip()] if notas_s else []
            alumnos[id_] = {
                "nombre": nombre,
                "apellido": apellido,
                "fecha_nac": fecha_nac,
                "dni": dni,
                "tutor": tutor,
                "notas": notas,
                "faltas": int(faltas),
                "amonestaciones": int(amon)
            }
    return alumnos

def guardar_alumnos(alumnos):
    with open(FILENAME, "w", encoding="utf-8") as f:
        for id_, a in alumnos.items():
            notas_s = ";".join(str(n) for n in a["notas"])
            linea = "|".join([id_, a["nombre"], a["apellido"], a["fecha_nac"],
                            a["dni"], a["tutor"], notas_s, str(a["faltas"]), str(a["amonestaciones"])])
            f.write(linea + "\n")

def mostrar_alumno(id_, a):
    print(f"ID: {id_}")
    print(f"  Nombre: {a['nombre']} {a['apellido']}")
    print(f"  Fecha Nac.: {a['fecha_nac']}")
    print(f"  DNI: {a['dni']}")
    print(f"  Tutor: {a['tutor']}")
    print(f"  Notas: {a['notas']}")
    print(f"  Faltas: {a['faltas']}")
    print(f"  Amonestaciones: {a['amonestaciones']}")
    print("-" * 30)

def listar_alumnos(alumnos):
    if not alumnos:
        print("No hay alumnos registrados.")
        return
    for id_, a in alumnos.items():
        mostrar_alumno(id_, a)

def pedir_datos_basicos():
    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    fecha_nac = input("Fecha de nacimiento (DD/MM/AAAA): ").strip()
    dni = input("DNI: ").strip()
    tutor = input("Nombre del tutor: ").strip()
    notas_input = input("Notas separadas por comas (ej: 8,7.5,10) o dejar vacío: ").strip()
    notas = []
    if notas_input:
        for x in notas_input.replace(",", ".").split(","):
            try:
                notas.append(float(x))
            except:
                pass
    faltas = input("Cantidad de faltas (enter para 0): ").strip()
    faltas = int(faltas) if faltas.isdigit() else 0
    amon = input("Amonestaciones recibidas (enter para 0): ").strip()
    amon = int(amon) if amon.isdigit() else 0
    return nombre, apellido, fecha_nac, dni, tutor, notas, faltas, amon

def agregar_alumno(alumnos):
    # Generar un id simple (numérico incremental)
    ultimo = max([int(i) for i in alumnos.keys()] or [0])
    nuevo_id = str(ultimo + 1)
    print("Ingrese datos del nuevo alumno:")
    nombre, apellido, fecha_nac, dni, tutor, notas, faltas, amon = pedir_datos_basicos()
    alumnos[nuevo_id] = {
        "nombre": nombre,
        "apellido": apellido,
        "fecha_nac": fecha_nac,
        "dni": dni,
        "tutor": tutor,
        "notas": notas,
        "faltas": faltas,
        "amonestaciones": amon
    }
    guardar_alumnos(alumnos)
    print(f"Alumno agregado con ID {nuevo_id}.")

def modificar_alumno(alumnos):
    id_ = input("ID del alumno a modificar: ").strip()
    if id_ not in alumnos:
        print("ID no encontrado.")
        return
    a = alumnos[id_]
    print("Datos actuales:")
    mostrar_alumno(id_, a)
    print("Dejar vacío para mantener valor actual.")
    nombre = input(f"Nombre [{a['nombre']}]: ").strip() or a['nombre']
    apellido = input(f"Apellido [{a['apellido']}]: ").strip() or a['apellido']
    fecha_nac = input(f"Fecha Nac [{a['fecha_nac']}]: ").strip() or a['fecha_nac']
    dni = input(f"DNI [{a['dni']}]: ").strip() or a['dni']
    tutor = input(f"Tutor [{a['tutor']}]: ").strip() or a['tutor']
    notas_input = input(f"Notas actuales {a['notas']}. Nuevas (coma separadas) o vacío para mantener: ").strip()
    if notas_input:
        notas = []
        for x in notas_input.replace(",", ".").split(","):
            try:
                notas.append(float(x))
            except:
                pass
    else:
        notas = a['notas']
    faltas = input(f"Faltas [{a['faltas']}]: ").strip()
    faltas = int(faltas) if faltas.isdigit() else a['faltas']
    amon = input(f"Amonestaciones [{a['amonestaciones']}]: ").strip()
    amon = int(amon) if amon.isdigit() else a['amonestaciones']

    alumnos[id_] = {
        "nombre": nombre,
        "apellido": apellido,
        "fecha_nac": fecha_nac,
        "dni": dni,
        "tutor": tutor,
        "notas": notas,
        "faltas": faltas,
        "amonestaciones": amon
    }
    guardar_alumnos(alumnos)
    print("Alumno modificado y guardado.")

def expulsar_alumno(alumnos):
    id_ = input("ID del alumno a expulsar (eliminar): ").strip()
    if id_ not in alumnos:
        print("ID no encontrado.")
        return
    confirmar = input(f"Confirma expulsar a {alumnos[id_]['nombre']} {alumnos[id_]['apellido']}? (s/n): ").strip().lower()
    if confirmar == "s":
        del alumnos[id_]
        guardar_alumnos(alumnos)
        print("Alumno expulsado (eliminado).")
    else:
        print("Operación cancelada.")

def mostrar_menu():
    print("\n--- GESTIÓN ESCOLAR ---")
    print("1 - Listar todos los alumnos")
    print("2 - Mostrar datos de un alumno por ID")
    print("3 - Agregar alumno")
    print("4 - Modificar alumno")
    print("5 - Expulsar alumno")
    print("6 - Guardar (persistir) manualmente")
    print("0 - Salir")

def main():
    alumnos = cargar_alumnos()
    while True:
        mostrar_menu()
        op = input("Opción: ").strip()
        if op == "1":
            listar_alumnos(alumnos)
        elif op == "2":
            id_ = input("ID del alumno: ").strip()
            if id_ in alumnos:
                mostrar_alumno(id_, alumnos[id_])
            else:
                print("ID no encontrado.")
        elif op == "3":
            agregar_alumno(alumnos)
        elif op == "4":
            modificar_alumno(alumnos)
        elif op == "5":
            expulsar_alumno(alumnos)
        elif op == "6":
            guardar_alumnos(alumnos)
            print("Datos guardados.")
        elif op == "0":
            print("Guardando y saliendo...")
            guardar_alumnos(alumnos)
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()