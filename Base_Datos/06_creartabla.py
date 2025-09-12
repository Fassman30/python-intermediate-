import pandas as pd
from sqlalchemy import create_engine

# Conexión a la base de datos
engine = create_engine("postgresql+psycopg2://Andres:javy1997@localhost:5432/bd_neuronas")

# 2. Inserte datos (listas con igual longitud)
dato = {
    "Pesos": [0.5],
    "sesgo": [0.2],
    "umbral": [0.5]
}
df = pd.DataFrame(dato)

# Insertar en la tabla
df.to_sql("Informacion_Neuronas", engine, if_exists="append", index=False)

# Leer datos de esa tabla
df_resultado = pd.read_sql('SELECT * FROM "Informacion_Neuronas"', engine)
print(df_resultado)
