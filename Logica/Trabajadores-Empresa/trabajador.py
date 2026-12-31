class Trabajador: 
    __nombre: str
    __hora_regular: int
    __hora_extra: int
    
    def __init__(self,nombre:str,hora_regular:int,hora_extra:int)-> None:
        self.__nombre = nombre
        self.__hora_regular = hora_regular
        self.__hora_extra = hora_extra
        
    @property
    def nombre(self)->str:
        return self.__nombre
    @nombre.setter
    def nombre(self,nombre)-> int:
        self.__nombre = nombre
    
    @property
    def hora_extra(self)->int:
        return self.__hora_extra
    @hora_extra.setter
    def hora_extra(self,hora_extra)-> int:
        self.__hora_extra = hora_extra

    @property
    def hora_regular(self)->int:
        return self.__hora_regular
    @hora_regular.setter
    def hora_regular(self,hora_regular)-> int:
        self.__hora_regular = hora_regular
        
    def monto_hora_regular(self)->float:
        return (self.hora_regular * 10)
    
    def monto_hora_extra(self)->float:
        return (self.hora_extra * 25)
    
    def monto_total(self)-> float:
        return (self.monto_hora_extra() + self.monto_hora_regular())
    
    def __str__(self):
        return (f"El trabajador {self.nombre} tiene un salario de: {self.monto_total()}$")
                        
            