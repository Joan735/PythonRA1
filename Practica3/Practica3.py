import csv

registros = []

class RegistroHorario:
    # Constructor de RegistroHorario
    def __init__(self, empleado: str, dia: str, entrada: str, salida: str):
        self.empleado = empleado
        self.dia = dia
        self.entrada = entrada
        self.salida = salida

    # Metodo para obtener la duracion en tipo "HH:MM"
    def duracion(self) -> str:
        """Devuelve la cantidad de horas trabajadas en este registro"""
        partes_hora_entrada = self.entrada.split(":")
        partes_hora_salida = self.salida.split(":")
        
        minutos_entrada = (int(partes_hora_entrada[0]) * 60) + int(partes_hora_entrada[1])
        minutos_salida = (int(partes_hora_salida[0]) * 60) + int(partes_hora_salida[1])
        
        if minutos_salida < minutos_entrada:
            minutos_salida += 24 * 60

        total_minutos = minutos_salida - minutos_entrada
        horas = total_minutos // 60
        minutos = total_minutos % 60
        
        duracion = f"{horas:02d}:{minutos:02d}"
        return duracion

# Lee el archivo csv para guardar los empleados con sus datos en registros
try:    
    with open('Practica3/horarios.csv', newline='', encoding='utf-8') as f:
        lector = csv.reader(f, delimiter=';', quotechar='"')
        next(lector)
        for fila in lector:
            # Cada fila es una lista de cadenas: [nombre, dia, entrada, salida]
            nombre, dia, h_entrada, h_salida = fila
            registro = RegistroHorario(nombre, dia, h_entrada, h_salida)
            registros.append(registro)
        print(f"--- Se han leído {len(registros)} registros ---")
except FileNotFoundError:
    print("--- No existe el archivo csv de los empleados ---")
    exit()
print("")

# Ejemplos de la pagina

# Guarda por dia los empleados que trabajan ese dia los enseña por terminal y se opera con ellos
"""
empleados_por_dia = {}
for registro in registros:
    # Creamos el conjunto para el día si no existe
    if registro.dia not in empleados_por_dia:
        empleados_por_dia[registro.dia] = set()
    # Añadimos el empleado al conjunto del día
    empleados_por_dia[registro.dia].add(registro.empleado)

# Mostrar empleados por día
print("- Empleados por dia")
for dia, empleados in empleados_por_dia.items():
    print(f"{dia}: {empleados}")
print("")

print("- Empleado que solo ha trabajado Miercoles o Sabado pero no los dos")
print(empleados_por_dia['Miercoles'] - empleados_por_dia['Sabado'])
print("")
"""

# Mostrar empleados que han tenido turnos largos
"""
empleados_turno_largo = {
    r.empleado
    for r in registros
    if int(r.duracion().split(':')[0]) >= 8
}
print("- Empleados que trabajan en turnos largos (igual o mas a 8h)")
print(empleados_turno_largo)
print("")
"""

# Calcular horas totales por empleado
"""
horas_totales = {}
minutos_totales = {}

for registro in registros:
    horas_totales.setdefault(registro.empleado, "00:00")
    
    # Inicializa los minutos del empleado si no existe
    if registro.empleado not in minutos_totales:
        minutos_totales[registro.empleado] = 0

    # Convierte la duración a minutos y la suma
    horas, mins = map(int, registro.duracion().split(":"))
    minutos_totales[registro.empleado] += horas * 60 + mins

    # Calcula la duración total para ese empleado
    total_minutos = minutos_totales[registro.empleado]
    horas = total_minutos // 60
    minutos = total_minutos % 60
    duracion = f"{horas:02d}:{minutos:02d}"
    
    horas_totales[registro.empleado] = duracion
print("Horas totales de cada empleado")
print(horas_totales)    
print("")
"""

# Escribir un resumen de los horarios en un nuevo CSV
"""
with open('Practica3/resumen_horarios.csv', 'w', newline='', encoding='utf-8') as f:
    escritor = csv.writer(f, delimiter=';', quotechar='"', quoting=csv.QUOTE_MINIMAL)
    # Cabecera
    escritor.writerow(['Empleado', 'Horas totales'])
    # Filas con los datos acumulados
    for empleado, total in horas_totales.items():
        escritor.writerow([empleado, total])

print("Se ha generado el archivo resumen_horarios.csv")
print("")
"""

# 1. Empleados madrugradores
print("1. Empleados madrugadores (Hora referencia: 08:00)")
hora_referencia = "08:00"
empleados_madrugadores = {}
# Se guardan los empleados madrugradores
for registro in registros:
    if (int(registro.entrada.split(":")[0]) == 8):
        if (int(registro.entrada.split(":")[1]) == 0):
            empleados_madrugadores[registro.empleado] = registro.entrada
    if (int(registro.entrada.split(":")[0]) < 8):
        empleados_madrugadores[registro.empleado] = registro.entrada

# Escribir los empleados y las horas de entrada en un archivo
with open('Practica3/madrugadores.csv', 'w', newline='', encoding='utf-8') as f:
    escritor = csv.writer(f, delimiter=';', quotechar='"', quoting=csv.QUOTE_MINIMAL)
    # Cabecera
    escritor.writerow(['Empleado', 'Hora entrada'])
    # Filas con los datos acumulados
    for empleado, h_entrada in empleados_madrugadores.items():
        escritor.writerow([empleado, h_entrada])
print("- Se ha generado el archivo madrugadores.csv")
print("")
        
        
# 2. Interseccion de dias
print("2. Interseccion de dias (Empleados que trabajan los lunes y viernes)")
# Guarda por dia los empleados que trabajan ese dia
empleados_por_dia = {}
for registro in registros:
    # Creamos el conjunto para el día si no existe
    if registro.dia not in empleados_por_dia:
        empleados_por_dia[registro.dia] = set()
    # Añadimos el empleado al conjunto del día
    empleados_por_dia[registro.dia].add(registro.empleado)

print("- Empleados que han trabajado Lunes y Viernes")
print(empleados_por_dia['Lunes'] & empleados_por_dia['Viernes'])

# Escribir los empleados que han trabajado los lunes y los viernes
with open('Practica3/en_dos_dias.csv', 'w', newline='', encoding='utf-8') as f:
    escritor = csv.writer(f, delimiter=';', quotechar='"', quoting=csv.QUOTE_MINIMAL)
    # Cabecera
    escritor.writerow(['Empleados que trabajan lunes y viernes'])
    escritor.writerow([empleados_por_dia['Lunes'] & empleados_por_dia['Viernes']])
print("- Se ha generado el archivo en_dos_dias.csv")
print("")


# 3. Empleados exclusivos
print("3. Empleados exclusivos (Empleados que trabajan los sabados pero no los domingos)")
print("- Empleados que han trabajado Sabados pero no Domingos")
print(empleados_por_dia['Sabado'] - empleados_por_dia['Domingo'])
print("- Se utiliza el (-) que es la diferencia, empleados que trabajan en un dia pero no en el otro.")
print("")


# 4. Resumen semanal
print("4. Resumen semanal (Genera archivo con empleado, sus horas totales y el numero de dias trabajados)")
# Inicializa los sets
horas_totales = {}
minutos_totales = {}
dias_trabajados = {}

# Bucle para obtener las horas totales y dias trabajados de cada empleado
for registro in registros:
    horas_totales.setdefault(registro.empleado, "00:00")
    
    # Inicializa los minutos del empleado si no existe
    if registro.empleado not in minutos_totales:
        minutos_totales[registro.empleado] = 0

    # Convierte la duración a minutos y la suma
    horas, mins = map(int, registro.duracion().split(":"))
    minutos_totales[registro.empleado] += horas * 60 + mins

    # Calcula la duración total en formato "hh:mm" para ese empleado y los guarda
    total_minutos = minutos_totales[registro.empleado]
    horas = total_minutos // 60
    minutos = total_minutos % 60
    duracion = f"{horas:02d}:{minutos:02d}"
    
    horas_totales[registro.empleado] = duracion
    
    # Inicializa el numero de dias del empleado si no existe
    if registro.empleado not in dias_trabajados:
        dias_trabajados[registro.empleado] = 0
    
    # Guarda el numero de dias trabajados de cada empleado
    dias_trabajados[registro.empleado] += 1
    
with open('Practica3/resumen_semanal.csv', 'w', newline='', encoding='utf-8') as f:
    escritor = csv.writer(f, delimiter=';', quotechar='"', quoting=csv.QUOTE_MINIMAL)
    # Cabecera
    escritor.writerow(['Empleado', 'Numero dias trabajados', 'Horas totales'])
    # Filas con los datos acumulados
    for empleado, total in horas_totales.items():
        escritor.writerow([empleado, dias_trabajados[empleado], total])

print("- Se ha generado el archivo resumen_semanal.csv")
print("")

# 5. Filtrado por duracion
print("5. Filtrado por duracion (Empleados que han trabajado almenos 6 horas en todas las jornadas)")
# Itera sobre la lista de hora totales, lo separa por sus elementos y compara la parte de hora, para guardar los empleados que han trabajado mas de 6 horas
empleados_filtrados = {empleado for empleado, total in horas_totales.items() if int(total.split(":")[0]) >= 6}
print("Empleados que han trabajado mas de 6 horas")
print(empleados_filtrados)
print("")

# 6. Diseñar clases para empleados y gestión
print("6. Diseñar clases para empleados y gestión")
# Clase empleado
class Empleado:
    # Constructor de Empleado
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.registros = []
    
    # Metodo para añadir registro
    def agregar_registro (self, registro: RegistroHorario):
        self.registros.append(registro)
    
    # Metodo para calcular horas totales
    def horas_totales(self):
        # Calcula el total de las horas trabajadas de todos los registros
        minutos_totales = 0
        for registro in self.registros:
            horas, mins = map(int, registro.duracion().split(":"))
            minutos_totales += horas * 60 + mins

        horas = minutos_totales // 60
        minutos = minutos_totales % 60
        return f"{horas:02d}:{minutos:02d}"
    
    
    # Metodo para obtener el numero de dias trabajados
    def dias_trabajados(self):
        dias = {registro.dia for registro in self.registros}
        return len(dias) 
    
    # Metodo para devolver una fila para el CSV del resumen
    def fila_csv(self):
        return [self.nombre, self.dias_trabajados(), self.horas_totales()]

# Clase gestor horario 
class GestorHorario: 
    # Constructor de GestorHorario
    def __init__(self):
        self.empleados = {}

    def agrupar_registros(self):
        # Lee el archivo de entrada y agrupa los registros por empleado.
        try:
            with open('Practica3/horarios.csv', "r", newline='', encoding='utf-8') as f:
                lector = csv.reader(f, delimiter=';', quotechar='"')
                next(lector)  
                for nombre, dia, entrada, salida in lector:
                    registro = RegistroHorario(nombre, dia, entrada, salida)
                    if nombre not in self.empleados:
                        self.empleados[nombre] = Empleado(nombre)
                    self.empleados[nombre].agregar_registro(registro)
            print(f"- Se han leído los registros de los empleados")
        except FileNotFoundError:
            print("--- No existe el archivo csv de los empleados ---")
            exit()

    def escribir_resumen(self):
        # Genera el archivo CSV resumen con nombre empleado, dias trabajados y horas totales
        with open('Practica3/resumen_clases.csv', 'w', newline='', encoding='utf-8') as f:
            escritor = csv.writer(f, delimiter=';', quotechar='"', quoting=csv.QUOTE_MINIMAL)
            escritor.writerow(["Empleado", "Numero dias trabajados", "Horas totales"])
            for empleado in self.empleados.values():
                escritor.writerow(empleado.fila_csv())
        print("- Se ha generado el archivo resumen_clases.csv")

# Uso de las nuevas clases para general el archivo CSV resumen
gestor = GestorHorario()
gestor.agrupar_registros()
gestor.escribir_resumen()