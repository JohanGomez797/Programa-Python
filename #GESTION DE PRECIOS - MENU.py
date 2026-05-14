#GESTION DE PRECIOS - MENU

menu = [["Nombre del producto", "Categoria", "Precio Base"]
        ,["Lomo al vino", "Plato fuerte", 38000]
        ,["Ceviche de camarones", "Entrada", 28000]
        ,["Pechuga a la plancha", "Plato fuerte", 32000]
        ,["Pescado al horno", "Plato fuerte", 28000]
        ,["Ensalada de frutas", "Postre", 15000]
        ,["Coca Cola", "Bebida", 8000]]

# Imprimir el menú
print(f"Menú del Restaurante:\n {menu[0][0]:<25} {menu[0][1]:<15} {menu[0][2]:>10}\n {menu[1][0]:<25} {menu[1][1]:<15} ${menu[1][2]:>10.2f}\n {menu[2][0]:<25} {menu[2][1]:<15} ${menu[2][2]:>10.2f}\n {menu[3][0]:<25} {menu[3][1]:<15} ${menu[3][2]:>10.2f}\n {menu[4][0]:<25} {menu[4][1]:<15} ${menu[4][2]:>10.2f}\n {menu[5][0]:<25} {menu[5][1]:<15} ${menu[5][2]:>10.2f}\n {menu[6][0]:<25} {menu[6][1]:<15} ${menu[6][2]:>10.2f}")

#Calcula el precio final

def calcular_precio_final(producto, categoria_objetivo, umbral):
    nombre,categoria,precio_base = producto
    descuento = 0.15
    if categoria == categoria_objetivo and precio_base >= umbral:
        return round (precio_base * (1 - descuento), 2)
    return precio_base

categoria_objetivo = "Plato fuerte"
umbral = 25000
        

print(f"\nPromocion: 15% en {categoria_objetivo} por compras superiores a ${umbral}\n")
print(f"-"*85)
print(f"{'Producto':<25} {'Categoria':<15} {'Precio Final':>10}")
print(f"-"*85)
for producto in menu:
    nombre, categoria, precio_base = producto
    precio_final = calcular_precio_final(producto, categoria_objetivo, umbral)
    descuento = calcular_precio_final(producto, categoria_objetivo, umbral)
    if precio_final < precio_base:
        print(f"{nombre:<25} {categoria:<15} ${precio_final:>10.2f} (Total de descuento: ${precio_base - precio_final:.2f})")
        
    else: 
        print("")
print(f"."*85)