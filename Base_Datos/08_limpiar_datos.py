import pandas as pd
from sqlalchemy import create_engine

# 1. Conexión a PostgreSQL
engine = create_engine("postgresql+psycopg2://Andres:javy1997@localhost:5432/bd_neuronas")

# 2. Leer la tabla completa
df = pd.read_sql('SELECT * FROM "Informacion_Neuronas"', engine)

print("=== Antes de limpiar ===")
print(df)

# 3. Eliminar duplicados (ej: mismos nombre + edad)
df_limpio = df.drop_duplicates(subset=["Pesos","sesgo","umbral"], keep="first")

print("\n=== Después de limpiar ===")
print(df_limpio)

# 4. Sobrescribir la tabla limpia en PostgreSQL
df_limpio.to_sql("Informacion_Neuronas", engine, if_exists="replace", index=False)

print("\nTabla 'Informacion_Neuronas' limpiada y actualizada en PostgreSQL 🚀")
