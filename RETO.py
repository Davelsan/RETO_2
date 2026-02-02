
from abc import ABC, abstractmethod
from typing import List

class Conductor:
    def __init__(self, nombre: str, documento: str, licencia: str):
        self._nombre = nombre
        self._documento = documento
        self._licencia = licencia 
        
        if isinstance(documento, str) and documento.strip():
            self._documento = documento.strip()
        else:
            raise ValueError("Su documento no puede estar vacio")
        
        if isinstance(nombre, str) and nombre.strip():
            self._nombre = nombre.strip().title()
        else:
            raise ValueError("Su nombre no puede estar vacio")

        if isinstance(licencia, str) and licencia.strip():
            self._licencia = licencia.strip()  
        else:
            raise ValueError("Su licencia no puede estar vacia")
        
    def mostrar_info(self):
        print(f"Nombre: {self._nombre}")
        print(f"Documento: {self._documento}")
        print(f"Licencia: {self._licencia}")
        

            
        
        
class Motor:
    def __init__(self, tipo):
        self.tipo = tipo
        
class Movible(ABC):
    @abstractmethod
    def mover(self):
        pass
    
class Vehiculo(ABC):
    def __init__(self, placa, motor):
        self.placa = placa
        self.motor = motor
        self.conductor = None
        
    def asignar_conductor(self, conductor):
        self.conductor = conductor
        
    @abstractmethod
    def iniciar_jornada(self):
        pass

class Moto(Vehiculo, Movible):
    def __init__(self, placa, motor, casco):
        super().__init__(placa, motor)
        self.__casco = casco

    def iniciar_jornada(self):
        if self.__casco:
            print(" -Moto inicia jornada con casco")
        else:
            print(" -La moto no puede iniciar jornada: no tiene casco puesto")

    def mover(self):
        if self.__casco:
            print(" -La moto se mueve a su destino para entragar su domicilio")

class Carro(Vehiculo, Movible):
    def __init__(self, placa, motor, revision):
        super().__init__(placa, motor)
        self.__revision = revision

    def iniciar_jornada(self):
        if self.__revision:
            print(" -Carro inicia jornada.")

        else:
            print(" -El carro no puede iniciar jornada: No ha hecho la revision")

    def mover(self):
        if self.__revision:
            print(" -El carro se dirige a su trabajo")
        

class Camion(Vehiculo, Movible):
    def __init__(self, placa, motor, planilla, peso):
        super().__init__(placa, motor)
        self.__planilla = planilla
        self.__peso = peso

    def iniciar_jornada(self):
        if self.__planilla and self.__peso <= 10000:
            print(f" -El camion inicia la jornada. Peso actual: {self.__peso}")
        if not self.__planilla:
            print(" -El camion no puede iniciar jornada: No tiene planilla lista.")
        if self.__peso > 10000:
            print(" -No puede iniciar jornada: Tiene mas peso que el peso permitido.")

    def mover(self):
        if self.__planilla and self.__peso <= 10000:
            print(" -El camión toma la ruta a la bodega")
    
    
def main():
    print("\n ***TRANSPORTE SEGURO S.A*** \n")
    

    conductor1 = Conductor("", "12129898", "B1")
    conductor2 = Conductor("Daniela", "483972432", "A2")
    conductor3 = Conductor("Alex", "300123432", "C2")

    carro = Carro("VLZ545", "Motor de combustion", revision = True)
    moto =  Moto("DAP254", "Motor monocilíndrico", casco = True)
    camion = Camion("LQK789", "Diésel", planilla=True, peso=9000)

    moto.asignar_conductor(conductor2)
    carro.asignar_conductor(conductor1)
    camion.asignar_conductor(conductor3)
    
    print("\nINFORMACION DE LOS CONDUCTORES \n ")
    
    conductor1.mostrar_info()
    print("----")
    conductor2.mostrar_info()
    print("----")
    conductor3.mostrar_info()
    
    print("\nJORNADA DE LOS CONDUCTORES\n")
    
    moto.iniciar_jornada()
    moto.mover()
    print("\n-------")
    carro.iniciar_jornada()
    carro.mover()
    print("\n-------")
    camion.iniciar_jornada()
    camion.mover()
    
    print("\n ***PROGRAMA FINALIZADO***")

if __name__ == "__main__":
    main()