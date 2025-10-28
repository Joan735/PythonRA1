from datetime import date, datetime

class Evento:
    # Constructor de Evento
    def __init__(self, id_evento, nombre, fecha, categoria, precio):
        self.id = id_evento
        self.nombre = nombre
        self.fecha = datetime.strptime(fecha, "%Y-%m-%d").date()
        self.categoria = categoria
        self.precio = float(precio)

    # Metodo que devuelve los dias restantes para que empieze el eventeo
    def dias_hasta_evento(self):
        dias = (self.fecha - date.today()).days
        if (dias < 1):
            return "Evento acabado"
        return dias

    # Metodo para modificar la representacion de Evento
    def __str__(self):
        return f"{self.id} - {self.nombre} [{self.categoria}] ${self.precio:.2f} - Dias hasta el evento: {self.dias_hasta_evento()}"