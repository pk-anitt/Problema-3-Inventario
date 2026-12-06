# Matriz de inventario
inventario = [
    ["A001", "Arroz", 8, 15],
    ["A002", "Aceite", 20, 10],
    ["A003", "Azucar", 5, 12],
    ["A004", "Cafe", 10, 10],
    ["A005", "Leche", 3, 8]
]

# Funcion para calcular la cantidad a pedir
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Recorrer el inventario y generar el informe
print("INFORME DE REABASTECIMIENTO")
print("============================")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_cantidad_pedir(
        stock_actual, stock_minimo
    )

    print(f"Codigo: {codigo}")
    print(f"Articulo: {nombre}")
    print(f"Cantidad a solicitar: {cantidad_pedir} unidades")
    print("-----------------------------")
