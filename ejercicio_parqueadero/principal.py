from modelo_usuario import Usuario
from modelo_parqueadero import Parqueadero
from modelo_carro import Carro

def main():
   
    usuario1 = Usuario("123456789", "Juan Perez", "Residente")
    usuario1.mostrar_info()

    carro1 = Carro("ABC123", "Sedan", "Rojo")
    carro1.mostrar_info()

    parqueadero1 = Parqueadero(usuario1, carro1, "Puesto 1")
    parqueadero1.mostrar_info()

    parqueadero1.set_hora_salida("18:30")
    parqueadero1.set_estado("Salida")
    parqueadero1.mostrar_info()
    
if __name__ == "__main__":
    main()