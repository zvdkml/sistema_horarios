import pandas as pd

def cargar_excel(archivo):
    try:
        archivo.seek(0)
        df = pd.read_excel(archivo, engine="openpyxl")

        df.columns = df.columns.str.strip()

        print(df.head())  # 🔥 debug para ver si carga

        return df

    except Exception as e:
        print("ERROR REAL:", e)
        return None