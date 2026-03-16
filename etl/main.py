import pandas as pd
from extract_data import read_data
from transform_data import drop_columns,fill_data_null,standardize_data_rows,change_name_columns
from load_data import load_data

file_path = '../source/SuicidiosBogota.csv'
output_path = '../output/reporte_suicidios_bogota.xlsx'

def run(FileInput,FileOutput):
    df = read_data(FileInput)
    df_copy = df.copy()
    df_copy = drop_columns(df_copy, ['nombre_upz', 'ciclovital','codigo_localidadresidencia','_id'])
    df_copy = fill_data_null(df_copy,'poblacion_diferencial')
    df_copy = change_name_columns(df_copy,'esc_educ','problemas academicos')
    df_copy = standardize_data_rows(df_copy,['poblacion_diferencial','niveleducativo',
    'localidad_residencia', 'clasificaciondelaconducta', 'sexo'])
    df_copy['ano_notificacion'] = pd.to_numeric(df_copy['ano_notificacion'], errors='coerce')

    load_data(df_copy, FileOutput)



if __name__ == "__main__":
    run(file_path,output_path)