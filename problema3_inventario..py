# ==============================================================================
# UNAD - Fundamentos de Programación
# Autor: Manuel Alfonso Manjarrez Tordecilla
# Evaluación Final (POA) - Problema 3: Gestión de Inventario
# ==============================================================================

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.
    Lógica de negocio:
    - Si stock_actual < stock_minimo -> Cantidad = stock_minimo - stock_actual
    - Si stock_actual >= stock_minimo -> Cantidad = 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_informe_reabastecimiento(matriz_inventario):
    """
    Procesa la matriz de inventario e imprime el reporte final
    con el nombre de cada artículo y la cantidad exacta requerida.
    """
    print("=" * 60)
    print(f"{'INFORME DE REABASTECIMIENTO DE INVENTARIO':^60}")
    print("=" * 60)
    print(f"{'Código':<10} | {'Artículo':<25} | {'A Pedir':<10}")
    print("-" * 60)

    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        # Llamado al módulo que aplica la lógica de negocio
        cantidad_a_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        print(f"{codigo:<10} | {nombre:<25} | {cantidad_a_pedir:<10}")

    print("=" * 60)


def main():
    # Matriz con los datos iniciales (5 artículos mínimo)
    # Formato por fila: [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]
    matriz_inventario = [
        ["ART-01", "Resistencia 220 Ohm", 15, 50],
        ["ART-02", "Capacitor 100uF", 80, 40],
        ["ART-03", "Transistor 2N2222", 12, 30],
        ["ART-04", "Diodo LED Rojo", 100, 100],
        ["ART-05", "Potenciómetro 10k", 5, 25],
    ]

    # Ejecutar la generación del informe
    generar_informe_reabastecimiento(matriz_inventario)


if __name__ == "__main__":
    main()