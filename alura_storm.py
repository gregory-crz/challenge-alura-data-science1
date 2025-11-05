import pandas as pd  # importar pandas

# --- 1. Definir las rutas  ---
path1 = "./base-de-datos-challenge1-latam/tienda_1 .csv"
path2 = "./base-de-datos-challenge1-latam/tienda_2.csv"
path3 = "./base-de-datos-challenge1-latam/tienda_3.csv"
path4 = "./base-de-datos-challenge1-latam/tienda_4.csv"

# --- 2. Cargar los archivos en DataFrames ---

print("Paso 1: Cargando archivos...")
try:
    df1 = pd.read_csv(path1)
    df2 = pd.read_csv(path2)
    df3 = pd.read_csv(path3)
    df4 = pd.read_csv(path4)
    print("¡Archivos cargados!")
except FileNotFoundError as e:
    print(f"--- ERROR --- No se encontró el archivo: {e.filename}")
    exit()  # Detiene el script si no encuentra un archivo

# --- 3. Agregar ID y Unir ---

print("\nPaso 2: Agregando IDs y uniendo tablas...")
df1['tienda_id'] = 'Tienda 1'
df2['tienda_id'] = 'Tienda 2'
df3['tienda_id'] = 'Tienda 3'
df4['tienda_id'] = 'Tienda 4'

# Unir los 4 DataFrames en uno solo, llamado 'df'
df = pd.concat([df1, df2, df3, df4])

# --- 4. Limpiar los Datos ---

# crear las columnas 'precio_limpio', 'categoria', etc.
print("\nPaso 3: Limpiando los datos...")

# Usar los nombres reales de las columnas
df['precio_limpio'] = pd.to_numeric(
    df['Precio'].astype(str).str.replace('$', '').str.replace('.', ''),
    errors='coerce'
)
df['envio_limpio'] = pd.to_numeric(
    df['Costo de envío'].astype(str).str.replace(
        'Gratis', '0', case=False).str.replace('$', '').str.replace('.', ''),
    errors='coerce'
)
df['calificacion_limpia'] = pd.to_numeric(df['Calificación'], errors='coerce')

# Crear las columnas 'categoria' y 'producto'
df['categoria'] = df['Categoría del Producto'].fillna('Sin Categoría')
df['producto'] = df['Producto'].fillna('Producto Desconocido')

# Rellenar envíos vacíos con 0
df['envio_limpio'] = df['envio_limpio'].fillna(0)


# --- 5. Análisis ---


print("\n--- 📊 RESULTADOS DEL ANÁLISIS 📊 ---")

# 1. Análisis de facturación (SUMAR precios por tienda)
print("\n##  Facturación por Tienda:")
facturacion = df.groupby('tienda_id')['precio_limpio'].sum()
print(facturacion.to_string(float_format='${:,.0f}'))

# 2. Ventas por categoría (SUMAR precios por categoría)
print("\n##  Ventas por Categoría (Top 5):")
ventas_categoria = df.groupby(
    'categoria')['precio_limpio'].sum().sort_values(ascending=False)
print(ventas_categoria.head(5).to_string(float_format='${:,.0f}'))

# 3. Calificación promedio de la tienda

print("\n## Calificación Promedio por Tienda:")
calif_validas = df[df['calificacion_limpia'] > 0]
calif_promedio = calif_validas.groupby(
    'tienda_id')['calificacion_limpia'].mean()
# Formatear los números antes de imprimirlos
calif_formateada = calif_promedio.apply(lambda x: f"{x:.2f} estrellas")
print(calif_formateada)

# 4. Productos más y menos vendidos
print("\n## Productos Más Vendidos (Top 5):")
conteo_productos = df['producto'].value_counts()
print(conteo_productos.head(5))

print("\n## Productos Menos Vendidos (Top 5):")
print(conteo_productos.tail(5))

# 5. Envío promedio por tienda
print("\n## Envío Promedio por Tienda:")
envio_promedio = df.groupby('tienda_id')['envio_limpio'].mean()

# Formatear los números
envio_formateado = envio_promedio.apply(lambda x: f"${x:,.0f}")
print(envio_formateado)
