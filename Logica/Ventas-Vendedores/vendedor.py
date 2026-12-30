from venta import Venta
class Vendedor:
    ac_monto_total: float
    cnt_venta_menor_100: int
    cnt_venta_mayor_100: int
    max_venta:int
    min_venta:int
    
    def __init__(self)-> None:
        self.cnt_venta_menor_100 = 0
        self.cnt_venta_mayor_100 = 0
        self.ac_monto_total = 0.00
        
    def procesar_venta(self, venta: Venta )-> None:
        self.ac_monto_total += venta.monto_total()
        if venta.tipo_venta() <= 100:
            self.cnt_venta_menor_100 += 1
        elif venta.tipo_venta() >100:
            self.cnt_venta_mayor_100 += 1
    
    def venta_min_100(self)-> int:
        return self.cnt_venta_menor_100
    
    def venta_max_100(self)-> int:
            return self.cnt_venta_mayor_100
    
    def monto_total_ventas(self)->float:
        return self.ac_monto_total

    def __str__(self)-> str:
        return (f"Cantidad de ventas que fueron por 100$ o menos: {self.venta_min_100()}\n" 
                f"Cantidad de ventas mayores a 100$: {self.venta_max_100()}\n"
                f"Monto total de la ventas: {self.monto_total_ventas() }$")