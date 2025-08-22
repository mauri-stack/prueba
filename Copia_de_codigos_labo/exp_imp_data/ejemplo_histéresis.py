
#for i in range(1, alpha + 1, 1):


#------Guardado--------

df_temp = pd.DataFrame({
    f'v_pri[{i}]': v_p,
    f'v_sec[{i}]': v_s,
    f'v_pt100[{i}]': v_pt100,
    f'v_shu[{i}]': v_rshunt,
})

if i == 1:
    df_especiales = pd.DataFrame({
        't_v_ppal': tiempos_v_ppal,
        't_v_sec': tiempos_v_sec,
        't_v_pt100': tiempos_v_pt100,
        't_v_shunt': tiempos_v_shu
    })
    df_final = pd.concat([df_especiales, df_temp], axis=1)
else:
    df_final = pd.concat([df_final, df_temp], axis=1)

# Guardar el archivo tras cada iteración
df_final.to_csv(ruta_med_raw, index=False)
print(f"Iteración {i} guardada.")





#------Lectura---------

# Leer el DataFrame completo

df = pd.read_csv(ruta_med)
    
tiempos_v_ppal  = df.iloc[:, 0] #como son los mismos para todas las mediciones, lo hago afuera del for
tiempos_v_sec   = df.iloc[:, 1]
tiempos_v_pt100 = df.iloc[:, 2]# flattearr estos que el el análisis están flat creo (ver)
tiempos_v_shu   = df.iloc[:, 3]


alpha = (df.shape[1] - 4) // 4


#Recorrer los bloques de 4 columnas en un ciclo
for i in range(alpha):
    # Calcular el índice inicial del bloque
    inicio = 4 + i * 4
    v_p      = df.iloc[:, inicio]
    v_s      = df.iloc[:, inicio + 1]
    v_pt100  = df.iloc[:, inicio + 2]
    v_rshunt = df.iloc[:, inicio + 3]

