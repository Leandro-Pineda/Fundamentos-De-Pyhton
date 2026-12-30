class Venta:
    __nombre: str
    __monto_venta:float
    
    def __init__(self,nombre:str, montoVenta:float):
        self.__monto_venta = montoVenta
        self.__nombre = nombre
    
    @property
    def nombre(self)-> str:
        return self.__nombre
    @nombre.setter
    def nombre(self,nombre:str)-> None:
        self.__nombre = nombre
    @property
    def monto_venta(self)-> int:
        return self.__monto_venta
    @monto_venta.setter
    def monto_venta(self, monto_venta:int)->None:
        self.__monto_venta - monto_venta
    
    def tipo_venta(self)->int:
        if self.monto_venta <= 100:
            return self.monto_venta
        elif self.monto_venta > 100:
            return self.monto_venta
    def monto_total(self)-> float:
        return self.tipo_venta()                 
    