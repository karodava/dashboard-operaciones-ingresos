import pandas as pd
import random
from datetime import datetime, timedelta

print("Generando base de datos operativa simulada...")

# Configuramos parámetros iniciales
productos = ['Arroz', 'Lentejas', 'Frijoles', 'Aceite', 'Azúcar']
categorias = ['GRANOS', 'GRANOS', 'GRANOS', 'VÍVERES', 'VÍVERES'] # Manteniendo la clasificación correcta
canales = ['Físico', 'Digital']

datos = []
fecha_inicio = datetime(2026, 1, 1)

# Generamos 100 registros de ventas simuladas
for i in range(1, 101):
    idx_prod = random.randint(0, len(productos) - 1)
    producto = productos[idx_prod]
    categoria = categorias[idx_prod]
    
    cantidad = random.randint(10, 50)
    precio_venta_unitario = round(random.uniform(5.0, 15.0), 2)
    ingreso_total = round(cantidad * precio_venta_unitario, 2)
    
    # El costo operativo simula la logística y almacenamiento (un porcentaje del ingreso)
    costo_operativo = round(ingreso_total * random.uniform(0.4, 0.6), 2)
    
    fecha = fecha_inicio + timedelta(days=random.randint(0, 180))
    canal = random.choice(canales)
    
    datos.append({
        "ID_Transaccion": f"TRX-{i:03d}",
        "Fecha": fecha.strftime("%Y-%m-%d"),
        "Producto": producto,
        "Categoria": categoria,
        "Cantidad": cantidad,
        "Ingreso_Total": ingreso_total,
        "Costo_Operativo": costo_operativo,
        "Canal_Venta": canal
    })

# Creamos el DataFrame y lo exportamos
df_operaciones = pd.DataFrame(datos)
df_operaciones.to_csv("datos_operaciones.csv", index=False, encoding='utf-8-sig')

print("Archivo 'datos_operaciones.csv' creado con 100 registros realistas.")