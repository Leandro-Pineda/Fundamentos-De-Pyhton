class Partido:
    __ganado_perdido: int
    
    def __init__(self, ganado_perdido: int):
        self.__ganado_perdido = ganado_perdido
        
    @property
    def ganado_perdido(self):
        return self.__ganado_perdido
    
    @ganado_perdido.setter
    def ganado_perdido(self, ganado_perdido: int):
        self.__ganado_perdido = ganado_perdido
    
    def resultado_partido(self) -> int:
        if self.__ganado_perdido == 1:
            return 1
        elif self.__ganado_perdido == 0:
            return 0
        