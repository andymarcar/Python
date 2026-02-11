productos = {
    1: ["Manzanas", 5000.0, 25],
    2: ["Limones", 2300.0, 15],
    3: ["Peras", 2700.0, 33],
    4: ["Arandanos", 9300.0, 5],
    5: ["Tomates", 2100.0, 42],
    6: ["Fresas", 4100.0, 3],
    7: ["Helado", 4500.0, 41],
    8: ["Galletas", 500.0, 8],
    9: ["Chocolates", 3500.0, 80],
    10: ["Jamon", 15000.0, 10]
}
def agregar(codigo, nombre, precio, inventario):
    if codigo in productos:
        return "ERROR"
    productos[codigo] = [nombre, precio, inventario]
    return calcular_estadisticas()
def actualizar(codigo, nombre, precio, inventario):
    if codigo not in productos:
        return "ERROR"
    productos[codigo] = [nombre, precio, inventario]
    return calcular_estadisticas()
def borrar(codigo, nombre, precio, inventario):
    if codigo not in productos:
        return "ERROR"
    del productos[codigo]
    return calcular_estadisticas()
def calcular_estadisticas():
    if not productos:
        return "ERROR"
    
    pm = max(productos.values(), key=lambda x: x[1])
    pmn = min(productos.values(), key=lambda x: x[1])
    pp = sum(producto[1] for producto in productos.values()) / len(productos)
    vi = sum(producto[1] * producto[2] for producto in productos.values())
    
    return f"{pm[0]} {pmn[0]} {pp:.1f} {vi:.1f}"

operacion = input().strip()
codigo, nombre, precio, inventario = input().strip().split()
codigo = int(codigo)
precio = float(precio)
inventario = int(inventario)

if operacion == "AGREGAR":
    print(agregar(codigo, nombre, precio, inventario))
elif operacion == "ACTUALIZAR":
    print(actualizar(codigo, nombre, precio, inventario))
elif operacion == "BORRAR":
    print(borrar(codigo, nombre, precio, inventario))
else:
    print("ERROR")