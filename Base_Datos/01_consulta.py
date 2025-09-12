import psycopg2
import pandas as pd

# 1. Conexión
conexion = psycopg2.connect(
    host="localhost",
    port="5432",
    database="bd_neuronas",
    user="Andres",
    password="javy1997"
)

# 2. Usar pandas para leer directamente
df = pd.read_sql("SELECT * FROM usuarios", conexion)

# 3. Mostrar como tabla
print(df)

# 4. Cerrar conexión
conexion.close()
