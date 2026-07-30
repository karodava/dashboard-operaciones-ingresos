import pandas as pd

print("Iniciando análisis de optimización de ingresos...")
print("-" * 60)

# 1. Cargar los datos generados
try:
    df = pd.read_csv("datos_operaciones.csv")
    print("Base de datos operativa cargada con éxito.")
except FileNotFoundError:
    print("Error: No se encontró el archivo 'datos_operaciones.csv'. Ejecuta primero el paso 1.")
    exit()

# ---------------------------------------------------------
#  CÁLCULO DE MÉTRICAS FINANCIERAS
# ---------------------------------------------------------

# 2. Calcular la Utilidad Neta (Ingresos menos Costos Operativos)
df['Utilidad_Neta'] = df['Ingreso_Total'] - df['Costo_Operativo']

# 3. Calcular el Margen de Ganancia Porcentual
# Multiplicamos por 100 para tener el valor en formato de porcentaje (ej: 45.5%)
df['Margen_Ganancia_Porcentaje'] = round((df['Utilidad_Neta'] / df['Ingreso_Total']) * 100, 2)

print("Columnas de optimización ('Utilidad_Neta' y 'Margen_Ganancia_Porcentaje') calculadas.")
print("-" * 60)

# ---------------------------------------------------------
#  EXTRACCIÓN DE INSIGHTS PARA EL NEGOCIO
# ---------------------------------------------------------
print("RESUMEN EJECUTIVO PRELIMINAR:")

# Agrupamos por producto para ver cuál es el más rentable en promedio
resumen_productos = df.groupby('Producto')[['Ingreso_Total', 'Utilidad_Neta', 'Margen_Ganancia_Porcentaje']].mean()
print("\n Rendimiento promedio por Producto:")
print(resumen_productos.round(2))

# Agrupamos por canal de venta para ver la eficiencia logística
resumen_canales = df.groupby('Canal_Venta')[['Costo_Operativo', 'Utilidad_Neta']].sum()
print("\n Totales acumulados por Canal de Venta:")
print(resumen_canales.round(2))
print("-" * 60)

# 4. Guardamos el nuevo archivo enriquecido para usarlo en la interfaz visual
df.to_csv("datos_operaciones_procesados.csv", index=False, encoding='utf-8-sig')
print("Archivo 'datos_operaciones_procesados.csv' guardado y listo para el Dashboard.")
print("=" * 60)