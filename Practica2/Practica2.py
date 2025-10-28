import json

"""
horarios = {
    "María": ("08:00", "16:00"),
    "Juan": ("09:00", "17:00"),
    "Lucía": ("07:00", "15:00"),
    "Diego": ("10:00", "18:00"),
    "Ana": ("08:00", "14:00"),
    "Raúl": ("12:00", "20:00"),
    
    "Joan": ("09:00", "17:00"),
    "Marc": ("11:00", "19:00")
}
"""

horarios = {}

def menu():
    """
    Menú principal repetitivo (bucle while) para elegir acciones:
      1) Mostrar registros
      2) Contar entradas
      3) Salir
    """
    while True:
        print("========== MENÚ ==========")
        print("1) Mostrar registros")
        print("2) Contar entradas")
        print("3) Salir")
        opcion = input("Elige una opción (1-3): ").strip()
        print()
 
        if opcion == '1':
            mostrar_registros()
        elif opcion == '2':
            contar_entradas()
        elif opcion == '3':
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.\n")

def mostrar_registros():
    print("1. Mostrar registros")
    for i, (nombre, (hora_entrada, hora_salida)) in enumerate(horarios.items(), start=0):
        print(f" {i}.{nombre} ({hora_entrada}h-{hora_salida}h)")
    print()

def contar_entradas():
    print("2. Contar entradas")
    contador = 0
    while True:
        try:
            hora = input(" Introduzca un hora de entrada (0:00-23:00): ")
            if validar_hora(hora):
                break
            else:
                print("Formato de hora incorrecta.")
        except:
            print("Formato de hora incorrecta.")
    partes_hora = hora.split(":")
    minutos_hora = int(partes_hora[0]) * 60 + int(partes_hora[1])
    for hora_entrada, hora_salida in horarios.values():
        partes_entrada = hora_entrada.split(":")
        minutos_entrada = int(partes_entrada[0]) * 60 + int(partes_entrada[1])
        if minutos_entrada <= minutos_hora:
            contador += 1
    print(f"Hay {contador} empleados que han entrado a las {hora}h o antes.")
    print()

def validar_hora(hora):
    try:
        partes = hora.split(":")
        if int(partes[0]) >= 0 and int(partes[0]) <= 23 and int(partes[1]) >= 0 and int(partes[1]) < 60:
            return True
        else:
            return False
    except:
        return False

def cargar_horario():
    with open("Practica2/Horario.json", "r", encoding="utf-8") as archivo:
        horarios_json = json.load(archivo)
        for horario in horarios_json:
            partes_horario = horario["horario"].split(", ")
            horarios[horario["nombre"]] = (partes_horario[0], partes_horario[1])

# ---------------------------------------------------------------------------
# 4) Punto de entrada
# ---------------------------------------------------------------------------
if __name__ == '__main__':
    # Consejo de depuración: descomenta las dos líneas siguientes para pausar en este punto
    # import debugpy
    # debugpy.breakpoint()
    
    cargar_horario()
    
    menu()