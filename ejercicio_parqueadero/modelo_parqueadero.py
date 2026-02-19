from datetime import datetime
class Parqueadero:
    def __init__(self, usuario, carro, puesto):
        self.usuario = usuario
        self.carro = carro
        self.puesto = puesto
        self.fecha = datetime.now().date()
        self.hora_entrada = datetime.now().strftime("%H:%M")
        self.hora_salida = None
        self.estado = "Entrada"

    def get_puesto(self):
        return self.puesto

    def set_puesto(self, puesto):
        self.puesto = puesto

    def get_fecha(self):
        return self.fecha

    def set_fecha(self, fecha):
        self.fecha = fecha

    def get_hora_entrada(self):
        return self.hora_entrada

    def set_hora_entrada(self, hora_entrada):
        self.hora_entrada = hora_entrada

    def get_hora_salida(self):
        return self.hora_salida

    def set_hora_salida(self, hora_salida):
        self.hora_salida = hora_salida

    def get_estado(self):
        return self.estado

    def set_estado(self, estado):
        self.estado = estado
        
    def mostrar_info(self):
        print(f"puesto: {self.puesto} fecha: {self.fecha} hora_entrada: {self.hora_entrada} hora_salida: {self.hora_salida} estado: {self.estado}")