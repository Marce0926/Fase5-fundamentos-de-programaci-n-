def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte_reabastecimiento(inventario: list) -> None:
    print("=" * 62)
    print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 62)

    for item in inventario:
        codigo, nombre, stock_actual, stock_minimo = item
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre:<20} | Código: {codigo} | Pedir: {cantidad_pedir}")

    print("=" * 62)


def main() -> None:
    inventario = [
        ["ART-001", "Cable UTP Cat6", 12, 20],
        ["ART-002", "Mouse óptico USB", 35, 25],
        ["ART-003", "Teclado mecánico", 8, 15],
        ["ART-004", "Memoria USB 32GB", 30, 30],
        ["ART-005", "Adaptador HDMI", 4, 10],
    ]

    generar_reporte_reabastecimiento(inventario)


if __name__ == "__main__":
    main()