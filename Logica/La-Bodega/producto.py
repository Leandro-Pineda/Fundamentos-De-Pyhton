class Producto:
    __costo_articulo: float
    
    def __init__(self, costo_articulo:float):
        self.__costo_articulo = costo_articulo
        
    @property
    def costo_articulo(self) -> float:
        return self.__costo_articulo
    @costo_articulo.setter
    def costo_arcticulo(self, costo_articulo:float):
        self.__costo_articulo = costo_articulo
        
    def ganancia(self) -> float:
        return (self.costo_arcticulo * 0.5)    