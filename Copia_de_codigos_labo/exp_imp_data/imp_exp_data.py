import pandas as pd
import numpy as np
#Exportar e importar data en diferentes formatos, (usando pandas, etc)


#Pasar de array a un csv, de csv a array, a dataframe, separar dataframe yn varios arrays según la columna
#Armar bien los dataframes con columnas y con títulos, etc


# Leer un csv y convertirlo a DataFrame
df = pd.read_csv("ruta/del/archivo.csv")



#dataframe a arrays unidimensionales

#columna n-ésima → array unidim
columna_n = df.iloc[:, n].to_numpy()     # array 1D de la columna n
columna_n_flat = df.iloc[:, n].to_numpy().flatten()  # aplanado, acá no hace falta igual


# fila m-ésima → array unidim
fila_m = df.iloc[m, :].to_numpy()        # array 1D de la fila m
fila_m_flat = df.iloc[m, :].to_numpy().flatten()



#columna n → array unidim salteando la fila i
columna_n = df.drop(index=i).iloc[:, n].to_numpy()
# Si conoces el nombre de la columna
columna_nom = df.drop(index=i)['B'].to_numpy()


#fila m → array unidim salteando la columna j
fila_m = df.drop(columns=df.columns[j]).iloc[m, :].to_numpy()
# Si conoces el nombre de la columna a saltar
fila_m_nom = df.drop(columns='C').iloc[m, :].to_numpy()












#pasar de arrays a dataframe 

#poner arrays en columnas (en otro array pero de otra dim)
arrays = [arr1, arr2, arr3]
nombres_columnas = ['A', 'B', 'C']  # títulos deseados

df = pd.DataFrame({nombre: arr for nombre, arr in zip(nombres_columnas, arrays)})




#pasar de dataframe a csv

df.to_csv("/ruta/completa/a/carpeta/archivo_salida.csv", index=False)
#index=False evita que la primera columna sea el índice de pandas.



# Si querés guardar con separador distinto (por ejemplo punto y coma)
df.to_csv("archivo_salida.csv", sep=';', index=False)






#Transponer dataframe (con los títulos y todo)
df_T = df.T

