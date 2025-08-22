
#pasar de array a lista, flatten a etc, dataframe a arrays unidimensionales

# poner en un string una variable, .f{jdnknf} y lo del redondeo

# lista → array unidimensional
array = np.array(lista)

# array unidimensional → lista
lista = array.tolist()



#array que tiene forma (n,1) y querés pasarlo a (n,)
arr = np.arange(4).reshape(-1,1)  # shape (4,1)
flat = arr.flatten()              # shape (4,)

arr.ravel() # shape (4,) igual, pero devuelve vista si es posible

#vista: cambia los datos, no genera una copia! Es más eficiente pero no tenés el array original de (n,1)
#flatten se diferencia de reshape y de ravel en que genera una copia


#array → array unidim con una col que son las filas concatenadas
sub_df = df.iloc[:, 0:2].to_numpy()   # shape (n_filas, 2) por ej, si el array viene de un df
flat = sub_df.flatten()               # shape (2*n_filas,)






# .reshape - no se cómo funciona bien y creo que no hay tanto control,
#capaz después lo agrego