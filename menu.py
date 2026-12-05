# Proyecto de ejemplo de un menú interactivo en Python
# Asignatura: Fundamentos de Programación

# Matriz de productos: cada fila es [nombre, categoria, precio_base]
productos = [
    ["Bandeja Paisa", "Plato Especial", 25000],
    ["Arroz con Pollo", "Plato Especial", 20000],
    ["Trucha a la Plancha", "Plato Especial", 30000],
    ["Ensalada de Frutas", "Postre", 15000],
    ["Helado de Vainilla", "Postre", 10000],
    ["Café", "Bebida", 2000],
    ["Jugo Natural", "Bebida", 3000],
    ["Agua", "Bebida", 1000]
]


def mostrar_menu():
    print("\n=== Menú Principal ===")
    for numero, producto in enumerate(productos, start=1):
        print(f"{numero}. {producto[0]} - {producto[1]} - {producto[2]:,.0f}")
    print("9. Salir")
    
# parametros de la promocion: descuento del 15% en platos especiales

categoria_promocion = "Plato Especial"
umbral = 20000

def calcular_precio_final(precio_base, categoria):
    if categoria == categoria_promocion and precio_base > umbral:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return precio_final


def mostrar_resumen(pedido):
    print("\n=== Resumen del pedido ===")
    total = 0
    for nombre, precio_final in pedido:
        print(f"- {nombre}: ${precio_final:,.0f}")
        total += precio_final
    print(f"Total a pagar: ${total:,.0f}")


# Mostrar el menú y calcular el precio final de varios productos
def main():
    pedido = []
    while True:
        mostrar_menu()
        opciones = input("Seleccione uno o varios productos separados por comas (1-9): ")

        if opciones.strip() == "9":
            mostrar_resumen(pedido)
            print("Gracias por su visita. ¡Hasta luego!")
            break

        seleccionados = [opcion.strip() for opcion in opciones.split(",")]
        opcion_valida = True
        numeros = []

        for opcion in seleccionados:
            if not opcion.isdigit():
                opcion_valida = False
                break

            numero = int(opcion)
            if numero < 1 or numero > len(productos):
                opcion_valida = False
                break
            numeros.append(numero)

        if not opcion_valida:
            print("Opción inválida. Seleccione números del 1 al 8 separados por comas.")
            continue

        for numero in numeros:
            nombre, categoria, precio_base = productos[numero - 1]
            precio_final = calcular_precio_final(precio_base, categoria)
            pedido.append((nombre, precio_final))
            print(f"{nombre} agregado - Precio Final: ${precio_final:,.0f}")
            
if __name__ == "__main__":
    main()
    
## Fin del código del menú interactivo.