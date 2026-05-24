# Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 3: Auditoría de Inventario
# Auditoria: Propia

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Módulo (función) para determinar la cantidad exacta a pedir para un artículo.
    Aplica la lógica de negocio requerida en la guía.
    """
    # Si el Stock Actual es menor al Stock Mínimo, se pide la diferencia
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    # Si el Stock Actual es suficiente, la cantidad a pedir es cero
    else:
        return 0

def generar_informe_inventario(inventario):
    """
    Recorre la matriz de inventario, procesa cada artículo
    e imprime el reporte final solicitado.
    """
    print("\n=========================================")
    print("      INFORME DE PEDIDOS Y REABASTECIMIENTO")
    print("=========================================")
    print(f"{'Artículo':<20} | {'Cantidad a Pedir':<15}")
    print("-" * 42)
    
    for articulo in inventario:
        # Extraemos los datos de la fila según las posiciones de la matriz
        # [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        # Llamado al módulo de lógica de negocio
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        
        # Salida en pantalla
        print(f"{nombre:<20} | {cantidad_pedir:<15}")
    print("=========================================\n")

def main():
    # Matriz con los datos iniciales (Mínimo 5 artículos)
    # Formato: [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
    inventario_matriz = [
        ["ART01", "Teclado Mecánico", 15, 10],  # No requiere pedido (15 >= 10)
        ["ART02", "Mouse Óptico",      3,  8],  # Requiere pedir 5 (8 - 3)
        ["ART03", "Monitor 24'",       2,  5],  # Requiere pedir 3 (5 - 2)
        ["ART04", "Auriculares",      12, 12],  # No requiere pedido (12 >= 12)
        ["ART05", "Cable HDMI",        4, 15]   # Requiere pedir 11 (15 - 4)
    ]
    
    # Ejecutar el informe pasando la matriz como argumento
    generar_informe_inventario(inventario_matriz)

if __name__ == "__main__":
    main()