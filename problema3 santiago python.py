# Autor: Santiago Guzmán
# Archivo: problema3 santiago python.py
# Fecha: 2026-12-06
inventario = [
    ["A001", "Cuaderno", 12, 20],
    ["A002", "Lapiz", 50, 30],
    ["A003", "Borrador", 8, 15],
    ["A004", "Regla", 10, 10],
    ["A005", "Marcador", 4, 12],
    ["A006", "Carpeta", 25, 18]
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_informe(matriz_inventario):
    print("\n========== INFORME DE REABASTECIMIENTO ==========")
    print(f"{'Articulo':<18}{'Cantidad a solicitar':>22}")
    print("-" * 40)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        print(f"{nombre:<18}{cantidad:>22}")
        if cantidad > 0:
            print(f"  Codigo: {codigo} | Stock actual: {stock_actual} "
                  f"| Stock minimo: {stock_minimo}")

    print("-" * 40)
    print("Fin del informe.")


def main():
    generar_informe(inventario)


if __name__ == "__main__":
    main()
