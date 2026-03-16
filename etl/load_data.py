import pandas as pd 

def load_data(df,output_path):
    try:
        df.to_excel(output_path, index=False)
        print(f"Datos cargados exitosamente en {output_path}")
    except Exception as e:
        print(f"Error al generar archivo con los datos limpios: {e}")