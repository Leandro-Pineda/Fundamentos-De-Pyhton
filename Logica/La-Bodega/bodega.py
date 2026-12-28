from producto import producto
class Bodega:
    ac_ganancia: float
    
    def __init__(self):
        self.ac_ganancia = 0.0
        
    def procesar_producto(self,producto: producto):
        self.ac_ganancia += producto.ganancia()
        
    def ganancia_acumulada(self)-> float:
        return self.ac_ganancia
    
    def __str__(self):
        return (f"La gancia acumulada es ${self.ganancia_acumulada()}")        