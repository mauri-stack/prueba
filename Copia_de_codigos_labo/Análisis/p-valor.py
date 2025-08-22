import scipy.stats as stats

#A partir de un set de mediciones, propioniendo una rel funcional con sus parámetros estimados (mediante cuadrados mínimos)
#utilizar el estimador S para ver si se rechaza o no la hipótesis nula
#asumiendo que el error en la variable x es nulo y que cada y sigue una distribución gaussiana con mu el valor
#de f evaluado en cada x


popt, pcov = curve_fit(f, xdata, ydata, p0=None, sigma=None)
# pcov es la matriz de covarianza de los parámetros ajustados
incertidumbre= np.sqrt(np.diag(pcov_n))

puntos = len(med_x)
params = len(popt)
y_modelo = lineal(med_x,popt[0],popt[1]) #reemplazar por la función del modelo
gl = puntos - 1 - params #grados de libertad (df)

#estimador S ("chi cuadrado"...)
S_medido = np.sum(((y-y_modelo)/yerr)**2)
p_valor = stats.chi2.sf(S_medido, puntos - 1 - params)
#desp ver por qué el -1!

#Chi cuadrado reducido
chi2_red = S_medido / gl







#Test de hipótesis
#Definiendo un estimador T, conociendo su distribución, y
# estableciendo un T_crítico, podemos ver los errores tipo I y II

# Error tipo I: rechazar H0 cuando H0 es cierta
error_tipo_I = np.mean(T_0true > T_critico)

# Error tipo II: No rechazar H0 cuando H1 es cierta
error_tipo_II = np.mean(T_1true <= T_critico)





