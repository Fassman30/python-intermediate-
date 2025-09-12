import pandas as pd 
from sqlalchemy import create_engine

# 1. Conexión a la base de datos
engine = create_engine("postgresql+psycopg2://Andres:javy1997@localhost:5432/bd_neuronas")

# 2. Insertar datos
data = {
    "nombre": ["Andy", "Javier", "Oscar", "Shiro"],
    "edad": [30, 25, 40, 21],
    "parejas": ["Mateo", "Emanuel", "Porito", "Cami"]
}

df = pd.DataFrame(data)

# Esto crea la tabla Parejas_Muchachos si no existe, y agrega los datos
df.to_sql("Parejas_Muchachos", engine, if_exists="append", index=False)

# 3. Leer datos de esa tabla
df_resultado = pd.read_sql('SELECT * FROM "Parejas_Muchachos"', engine)
print(df_resultado)
