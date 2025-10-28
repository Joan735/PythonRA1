from gestion_csv import cargar_csv_clientes, cargar_csv_eventos, cargar_csv_ventas, guardar_cliente, exportar_informe
from Clases.cliente import Cliente
from datetime import datetime

clientes = []
eventos = []
ventas = []
datos_cargados = False

# 1. Metodo para cargar los datos del los csv
def cargar_datos():
    # Guarda los datos en las variables correspondientes
    global clientes, eventos, ventas, datos_cargados
    clientes = cargar_csv_clientes("Final/data/clientes.csv")
    eventos = cargar_csv_eventos("Final/data/eventos.csv")
    ventas = cargar_csv_ventas("Final/data/ventas.csv")
    # Revisa si se han cargado todos los datos o si hay archivos vacios
    if clientes != [] and eventos != [] and ventas != []:
        datos_cargados = True
        print("--- Datos cargados ---\n")
    else:
        print("--- Faltan datos por cargar o hay archivos sin datos ---")
        print("--- Saliendo del programa ---")
        exit()

# 2/3/4. Metodo para listar la tabla segun el parametro recibido
def listar(tabla):
    # Muestra por terminal la tabla que corresponde
    if tabla == "clientes":
        for cliente in clientes:
            print(cliente)
    elif tabla == "eventos":
        for evento in eventos:
            print(evento)
    elif tabla == "ventas":
        for venta in ventas:
            print(venta)
    else:
        print("--- Tabla no encontrada ---")
    print("")

# 5. Metodo que pide datos para dar de alta a un cliente 
def alta_cliente():
    # Introduccion de datos y creacion de ID
    id_cliente = str(len(clientes) + 1)
    nombre = input("- Nombre: ")
    fecha = input("- Fecha registro (YYYY-MM-DD): ")
    email = input("- Email: ")
    # Validacion de email
    if "@" not in email:
        print("--- Email no valido ---")
        print("--- Volviendo al menu ---\n")
        return
    # Validacion del formato de la fecha
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
    except ValueError:
        print("--- Fecha incorrecta ---")
        print("--- Volviendo al menu ---\n")
        return
    # Se guarda el objeto cliente en la lista y en el archivo clientes.csv
    cliente = Cliente(id_cliente, nombre, fecha, email)
    clientes.append(cliente)
    guardar_cliente(cliente, "Final/data/clientes.csv")
    print("--- Cliente dado de alta ---\n")
    
# 6. Metodo que muestra las ventas filtradas por rango de fecha
def filtrar_ventas_por_rango():
    # Se pide las fechas de inicio y fin
    fecha_inicio = input("- Fecha inicio (YYYY-MM-DD): ")
    fecha_fin = input("- Fecha fin (YYYY-MM-DD): ")
    # Validacion del formato de las fechas
    try:
        inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d").date()
        fin = datetime.strptime(fecha_fin, "%Y-%m-%d").date()
    except ValueError:
        print("--- Formato de fecha incorrecto ---")
        print("--- Volviendo al menu ---\n")
        return
    print("")
    # Valida las fechas
    if (inicio > fin):
        print("--- La fecha de inicio no puede ser mayor que la de fin ---\n")
        return
    # Se muestran las ventas que esten dentro del rango
    print(f"--- Ventas entre {inicio} y {fin} ---")
    for venta in ventas:
        if inicio <= venta.fecha <= fin:
            print(venta)
    print("")

# 7. Metodo que muestra las estadisticas de los eventos
def estadisticas():
    # Creacion de las variables de las estadisticas
    total_ingresos = 0
    ingresos_evento = {}
    categorias = set()
    dias_restantes = []
    precios = []

    # Bucle que guarda por evento el ingreso, categoria, precio, 
    for evento in eventos:
        ingresos_evento[evento.id] = 0
        categorias.add(evento.categoria)
        dias = evento.dias_hasta_evento()
        if dias >= 0:
            dias_restantes.append(dias)
        precios.append(evento.precio)

    # Bucle para obtener el precio total de la venta del evento y el total de ingresos 
    for venta in ventas:
        precio = next((evento.precio for evento in eventos if evento.id == venta.id_evento), 0)
        total_ingresos += precio * venta.cantidad
        ingresos_evento[venta.id_evento] += precio * venta.cantidad

    # Muestra el total de ingresos e ingresos por evento 
    print(f"- Total ingresos: ${total_ingresos:.2f}")
    print("- Ingresos por evento:")
    # Obtiene el nombre del evento por id y su ingreso y los muestra  
    for id, ingreso in ingresos_evento.items():
        nombre = next((evento.nombre for evento in eventos if evento.id == id), "")
        print(f" - {nombre}: ${ingreso:.2f}")
    # Muestra el set de categorias existentes
    print(f"- Categorías existentes: {categorias}")
    # Muestra los dias para el evento mas cercano
    if dias_restantes:
        print(f"- Días hasta el evento más próximo: {min(dias_restantes)}")
    # Muestra un tupla de los precios minimo, maximo y una media
    if precios:
        print(f"- Precios (min, max, media): ({min(precios)}, {max(precios)}, {sum(precios)/len(precios):.2f})")
    print("")

# Menu con sus opciones
def menu():
    while True:
        print("=============== Menu ===============")
        print("1) Cargar datos csv")
        print("2) Listar clientes")
        print("3) Listar eventos")
        print("4) Listar ventas")
        print("5) Alta cliente")
        print("6) Filtrar ventas por rango de fechas")
        print("7) Estadisticas")
        print("8) Exportar informe")
        print("9) Salir")
        opcion = input("- Elija una opción: ").strip()
        print("")
        
        if opcion == "1":
            print("--- 1) Cargar datos csv ---")
            cargar_datos()
        elif opcion == "2" and datos_cargados:
            print("--- 2) Listar clientes ---")
            listar("clientes")
        elif opcion == "3" and datos_cargados:
            print("--- 3) Listar eventos ---")
            listar("eventos")
        elif opcion == "4" and datos_cargados:
            print("--- 4) Listar ventas ---")
            listar("ventas")
        elif opcion == "5" and datos_cargados:
            print("--- 5) Alta cliente ---")
            alta_cliente()
        elif opcion == "6" and datos_cargados:
            print("--- 6) Filtrar ventas por rango de fechas ---")
            filtrar_ventas_por_rango()
        elif opcion == "7" and datos_cargados:
            print("--- 7) Estadisticas ---")
            estadisticas()
        elif opcion == "8" and datos_cargados:
            print("--- 8) Exportar informe ---")
            exportar_informe(eventos, ventas)
            print("")
        elif opcion == "9":
            print("Saliendo...")
            break
        else:
            print("Opción inválida o no se han cargado los datos.\n")

# Inicio del programa
if __name__ == "__main__":
    menu()