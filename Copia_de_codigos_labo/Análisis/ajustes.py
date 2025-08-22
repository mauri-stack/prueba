import numpy as np
import pandas as pd
from scipy.optimize import curve_fit



#(idealmente arrays creo)
mediciones_x = []
mediciones_y = []

errores_x = []
errores_y = []

#------Ajuste curvfit---- siempre cambiar el nombre de los popt (ctrl + H o ctrl + F) y los pcov por si quiero graficar varios ajustes a la vez (o guardar los parámetros sin que se vayan reescribiendo) (como también de las listas de los datos discretos y de sus errores)
# es mejor nombres cortos, ej x_fit_VL_3k, que contengan solo la info de el barrido/ parámetro variado y poco más

def ajuste_funcion(x, q, p, s):
  y =  f(x,q,p,s)
  return y

param_iniciales = [qo, po, so]

popt_n, pcov_n = curve_fit(ajuste_funcion, mediciones_x, mediciones_y, p0=param_iniciales, sigma = errores_y, absolute_sigma=True)
incertidumbre_n = np.sqrt(np.diag(pcov_n))


tabla = pd.DataFrame({
        'Los parametros optimos son': popt_n,
        'Los errores de los parametros son': incertidumbre,
        })

print(tabla)






