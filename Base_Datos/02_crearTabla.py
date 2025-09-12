import pandas as pd
from sqlalchemy import create_engine

# ====== 1. Conexión a la base de datos ======
engine = create_engine("postgresql+psycopg2://Andres:javy1997@localhost:5432/bd_neuronas")

# ====== 2. Crear tabla (se crea automáticamente si no existe) ======
# Pandas no crea tablas vacías, pero podemos insertar datos directamente y la tabla se genera.
# Si ya existe, usamos if_exists="append" para no borrarla.

# ====== 3. Insertar datos ======
data = {
    "nombre": ["Andy", "Valentina"],
    "edad": [30, 25]
}
df = pd.DataFrame(data)
df.to_sql("usuarios", engine, if_exists="append", index=False)

# ====== 4. Leer datos ======
df_resultado = pd.read_sql("SELECT * FROM usuarios", engine)
print(df_resultado)

# ====== 5. No hace falta commit ni cerrar ======
# SQLAlchemy se encarga de manejar la conexión.
