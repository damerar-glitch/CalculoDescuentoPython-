def calcular_descuento(monto_total, porcentaje_descuento=15):
    """
    Calcula el descuento aplicado a un monto total de compra.

    Args:
        monto_total (float): El monto total de la compra
        porcentaje_descuento (float, optional): Porcentaje de descuento. Default es 15%

    Returns:
        float: El monto del descuento calculado
    """
    descuento = monto_total * (porcentaje_descuento / 100)
    return descuento


def main():
    """
    Función principal que demuestra el uso de la función calcular_descuento
    """
    print("=== CALCULADORA DE DESCUENTOS ===")
    print()

    # Primera llamada: usando el porcentaje de descuento predeterminado (15%)
    compra1 = 500.00
    descuento1 = calcular_descuento(compra1)
    total_pagar1 = compra1 - descuento1

    print(f"Compra 1: ${compra1:.2f}")
    print(f"Descuento aplicado ({15}%): ${descuento1:.2f}")
    print(f"Total a pagar: ${total_pagar1:.2f}")
    print("-" * 40)

    # Segunda llamada: especificando un porcentaje de descuento diferente
    compra2 = 1200.00
    porcentaje_descuento2 = 15
    descuento2 = calcular_descuento(compra2, porcentaje_descuento2)
    total_pagar2 = compra2 - descuento2

    print(f"Compra 2: ${compra2:.2f}")
    print(f"Descuento aplicado ({porcentaje_descuento2}%): ${descuento2:.2f}")
    print(f"Total a pagar: ${total_pagar2:.2f}")
    print("-" * 40)

    # Tercera llamada: otro ejemplo con diferente porcentaje
    compra3 = 750.50
    porcentaje_descuento3 = 20
    descuento3 = calcular_descuento(compra3, porcentaje_descuento3)
    total_pagar3 = compra3 - descuento3

    print(f"Compra 3: ${compra3:.2f}")
    print(f"Descuento aplicado ({porcentaje_descuento3}%): ${descuento3:.2f}")
    print(f"Total a pagar: ${total_pagar3:.2f}")


if __name__ == "__main__":
    main()