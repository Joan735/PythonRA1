import csv
from Clases.cliente import Cliente
from Clases.evento import Evento
from Clases.venta import Venta

# Metodo para cargar los datos de los clientes de un csv
def cargar_csv_clientes(ruta):
    clientes = []
    # Intenta abrir el archivo y guarda la informacion de los clientes en la lista, si hay error lo informa
    try:
        with open(ruta, "r", newline="", encoding="utf-8") as f:
            lector = csv.reader(f, delimiter=';', quotechar='"')
            next(lector)
            for id_cliente, nombre, fecha_registro, email in lector:
                clientes.append(Cliente(id_cliente, nombre, fecha_registro, email))
        print(f"- Se han leído los clientes de {ruta}")
    except FileNotFoundError:
        print(f"--- No existe el archivo {ruta} ---")
    return clientes

# Metodo para cargar los datos de los eventos de un csv
def cargar_csv_eventos(ruta):
    eventos = []
    # Intenta abrir el archivo y guarda la informacion de los eventos en la lista, si hay error lo informa
    try:
        with open(ruta, "r", newline="", encoding="utf-8") as f:
            lector = csv.reader(f, delimiter=';', quotechar='"')
            next(lector)
            for id_evento, nombre, fecha, categoria, precio in lector:
                eventos.append(Evento(id_evento, nombre, fecha, categoria, float(precio)))
        print(f"- Se han leído los eventos de {ruta}")
    except FileNotFoundError:
        print(f"--- No existe el archivo {ruta} ---")
    return eventos

# Metodo para cargar los datos de las ventas de un csv
def cargar_csv_ventas(ruta):
    ventas = []
    # Intenta abrir el archivo y guarda la informacion de las ventas en la lista, si hay error lo informa
    try:
        with open(ruta, "r", newline="", encoding="utf-8") as f:
            lector = csv.reader(f, delimiter=';', quotechar='"')
            next(lector)
            for id_venta, id_cliente, id_evento, fecha, cantidad in lector:
                ventas.append(Venta(id_venta, id_cliente, id_evento, fecha, int(cantidad)))
        print(f"- Se han leído las ventas de {ruta}")
    except FileNotFoundError:
        print(f"--- No existe el archivo {ruta} ---")
    return ventas

# Metodo para añadir un cliente a un archivo
def guardar_cliente(cliente, ruta):
    # Intenta abrir el archivo y añadir al final la informacion de un nuevo cliente, si hay error lo informa
    try:
        with open(ruta, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=';', quotechar='"')
            writer.writerow([cliente.id, cliente.nombre, cliente.fecha_registro, cliente.email])
        print(f"- Cliente {cliente.nombre} guardado en {ruta}")
    except Exception as e:
        print(f"--- Error al guardar el cliente: {e} ---")

# Metodo para exportar un informe csv con el total de ingresos de los eventos
def exportar_informe(eventos, ventas, ruta="Final/informe_resumen.csv"):
    # Guarda el total de ingresos por id de venta
    ingreso_totales = {evento.id: 0 for evento in eventos}
    for venta in ventas:
        if venta.id_evento in ingreso_totales:
            precio = next((evento.precio for evento in eventos if evento.id == venta.id_evento), 0)
            ingreso_totales[venta.id_evento] += precio * venta.cantidad
    # Intenta abrir el archivo y escribe el id y nombre de los eventos con su ingreso total, si hay error lo informa
    try:
        with open(ruta, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=';', quotechar='"')
            writer.writerow(["id_evento", "nombre", "total_ingresos"])
            for evento in eventos:
                writer.writerow([evento.id, evento.nombre, ingreso_totales[evento.id]])
        print(f"- Informe exportado a {ruta}")
    except:
        print("--- Error al exportar informe ---")
