import pandas as pd
from sqlalchemy import create_engine

# 1. Conexión a la base con SQLAlchemy
engine = create_engine("postgresql+psycopg2://Andres:javy1997@localhost:5432/bd_neuronas")

# 2. Crear un DataFrame con los nuevos datos
data = {
    "nombre": ["Sofía", "Mateo", "Camila"],
    "edad": [27, 32, 24]
}
df = pd.DataFrame(data)

# 3. Insertar datos en la tabla "usuarios"
df.to_sql("usuarios", engine, if_exists="append", index=False)

print("Datos insertados con pandas 🚀")
