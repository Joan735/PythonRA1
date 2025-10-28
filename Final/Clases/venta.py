from datetime import datetime

class Venta:
    # Constructor de Venta
    def __init__(self, id_venta, id_cliente, id_evento, fecha, cantidad):
        self.id = id_venta
        self.id_cliente = id_cliente
        self.id_evento = id_evento
        self.fecha = datetime.strptime(fecha, "%Y-%m-%d").date()
        self.cantidad = int(cantidad)
        
    # Metodo para modificar la representacion de Venta
    def __str__(self):
        return f"{self.id} - ID Cliente: {self.id_cliente}, ID Evento: {self.id_evento}, Cantidad: {self.cantidad}, Fecha: {self.fecha}"