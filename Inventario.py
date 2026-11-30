#Curso: Fundamentos de Programación (Código: 213022)
#Fase 5 - Evaluacion de Aprendizaje - Proyecto Final
#Problema 3: Reposición de Inventario 
#Estudiante: Cristian Andres Aguirre Gomez


# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz de inventario
inventario = [
    ["A001", "Pintura para cabello", 15, 20],
    ["A002", "Skincare Coreano", 30, 25],
    ["A003", "Kits de maquillaje", 5, 15],
    ["A004", "Tonico facial", 10, 10],
    ["A005", "Crema hidratante", 8, 12]
]

print("LISTA DE REABASTECIMIENTO")
print("-" * 35)

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(
        stock_actual,
        stock_minimo
    )

    print(f"{nombre}: solicitar {cantidad_pedir} unidades")
