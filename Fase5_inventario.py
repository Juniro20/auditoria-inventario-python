# -----------------------------------------------------
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final
# Problema 3 - Auditoría de Inventario
# Estudiante: Rufino Viveros Rodallega
# -----------------------------------------------------

# Función que calcula la cantidad de productos a solicitar
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Matriz del inventario
inventario = [

    [101, "Teclado", 8, 10],
    [102, "Mouse", 15, 10],
    [103, "Monitor", 3, 8],
    [104, "Impresora", 5, 5],
    [105, "Memoria USB", 2, 6]

]

print("=" * 55)
print("        REPORTE DE REABASTECIMIENTO")
print("=" * 55)

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"Código: {codigo}")
    print(f"Artículo: {nombre}")
    print(f"Stock actual: {stock_actual}")
    print(f"Stock mínimo: {stock_minimo}")
    print(f"Cantidad a solicitar: {cantidad_pedir}")
    print("-" * 55)

print("Proceso terminado.")
