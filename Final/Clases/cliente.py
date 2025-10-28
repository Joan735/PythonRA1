from datetime import date, datetime

class Cliente:
    # Constructor de Cliente
    def __init__(self, id_cliente, nombre, fecha_registro, email):
        self.id = id_cliente
        self.nombre = nombre
        self.fecha_registro = datetime.strptime(fecha_registro, "%Y-%m-%d").date()
        self.email = email
    
    # Metodo para devolver la antiguedad en un numero entero
    def antiguedad_dias(self):
        return (date.today() - self.fecha_registro).days
    
    # Metodo para modificar la representacion de Cliente
    def __str__(self):
        return f"{self.id} - {self.nombre} ({self.email}) - Antiguedad: {self.antiguedad_dias()} dias"