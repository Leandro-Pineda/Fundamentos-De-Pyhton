from venta import Venta
from vendedor import Vendedor

vendedor = Vendedor()

vent1 = Venta("Mary", 150)
vent2 = Venta("Jose", 135)
vent3 = Venta("Carlos", 160)
vent4 = Venta("Pedro",75)

vendedor.procesar_venta(vent1)
vendedor.procesar_venta(vent2)
vendedor.procesar_venta(vent3)
vendedor.procesar_venta(vent4)

print(vendedor)