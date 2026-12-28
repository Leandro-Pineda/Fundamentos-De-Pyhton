from producto import Producto
from bodega import Bodega

bodega = Bodega()

prod1 = Producto(10)
prod2 = Producto(20)
prod3 = Producto(14)
prod4 = Producto(6)
prod5 = Producto(4)

bodega.procesar_producto(prod1)
bodega.procesar_producto(prod2)
bodega.procesar_producto(prod3)
bodega.procesar_producto(prod4)
bodega.procesar_producto(prod5)

print(bodega)