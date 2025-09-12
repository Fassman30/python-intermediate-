import pandas as pd
from sqlalchemy import create_engine
#conexcion a la base de datos
engine = create_engine("postgresql+psycopg2://Andres:javy1997@localhost:5432/bd_neuronas")
#crear data freame con nuevo datros
data =  {
    "Pesos": [0.7],
    "sesgo": [0.8],
    "umbral": [0.5]
}
df = pd.DataFrame(data)
# 3. Insertar datos en la tabla "usuarios"
df.to_sql("Informacion_Neuronas", engine, if_exists="append", index=False)

print("Datos insertados con pandas 🚀")