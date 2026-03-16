import pandas as pd

def drop_columns(df,column_to_drop):
    try:
        df = df.drop(columns=column_to_drop)
        return df
    except KeyError as e:
        print(f"Error borrando columnas: {e}")
       


def fill_data_null(df,column_to_fillna):
    if column_to_fillna in df.columns:
        df[column_to_fillna] = df[column_to_fillna].fillna('No especificado')
    return df
            

def standardize_data_rows(df,colmns_to_standardize):
    for column in colmns_to_standardize:
        if column in df.columns:
            df[column] = df[column].str.strip().str.normalize('NFKD').str.encode('ascii', errors='ignore').str.decode('utf-8').str.replace(r'^\d+\.\s*', '', regex=True)
    return df


def change_name_columns(df,column_actual,rename_column):
    try:
        df = df.rename(columns={column_actual: rename_column})
        return df
    except KeyError as e:
        print(f"Error renombrando columnas: {e}")



def group_data(df,group_by_column,agg_column):
    try:
        df_grouped = df.groupby(group_by_column)[agg_column].sum().reset_index()
        return df_grouped
    except KeyError as e:
        print(f"Error agrupando datos: {e}")