import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker



#Gráfico (también, cabiar nombre del x_fit)

x_fit_n = np.linspace(np.min(mediciones_x), np.max(mediciones_x), 1000, endpoint = True)
plt.errorbar(mediciones_x, mediciones_y, yerr= errores_y, fmt = ".k", ecolor = 'k', label = 'Datos experimentales')
#con errores en x
#plt.errorbar(mediciones_x, mediciones_y, yerr= errores_y, xerr = errores_x, fmt = ".k", ecolor = 'k', label = 'Datos experimentales')

plt.plot(x_fit_n, ajuste_funcion(x_fit_n, *popt_n), ".", color = 'darkslategray', label='Ajuste')

plt.xlabel('Eje x [u]')
plt.ylabel('Eje y [u]')

plt.legend(loc="upper left")
plt.grid(alpha = 0.6)



# funciones gráfico
plt.xlim(-0, 1)
plt.ylim(-0, 1)


plt.axvline(x=3.83999941e-06 , color='cadetblue', linestyle='--', linewidth=1, label="Label vline")
plt.axhspan(-0.0003 * 1000, -0.0002 * 1000, color='darkcyan', alpha=0.4, label='Label hspan')
plt.axvspan(-0.0003 * 1000, -0.0002 * 1000, color='darkcyan', alpha=0.4, label='Label vspan')



plt.xticks(ticks=plt.xticks()[0], labels=np.round(plt.xticks()[0] * 1e3 + 20, 1))

#Para setear cada cuánto son los ticks
plt.gca().xaxis.set_major_locator(ticker.MultipleLocator(3))
plt.gca().yaxis.set_major_locator(ticker.MultipleLocator(0.5))


#Para camnbiar los valores de los ticks, para reescalearo para poner strings
# Supongamos que quiero mostrarlas en milisegundos con un offset de +20 ms
ticks = plt.xticks()[0]   # posiciones de los ticks que se van a dibujar
labels = np.round(ticks * 1000 + 20, 1)  # transformación (seg → ms + offset)


plt.xticks(rotation=45)


plt.xscale('log')


plt.scatter(puntos_x, puntos_y, s=50, c='firebrick', alpha=0.5)

plt.title('')


#para guardar la figura
plt.savefig('dirección', dpi=300)



# ------------------------------------------------------------------------------------
#%% Con axes

# Crear figura y ejes
fig, ax = plt.subplots()

# Gráfico con barras de error
ax.errorbar(mediciones_x, mediciones_y,  yerr=errores_y, fmt=".k", ecolor="k",  label="Datos experimentales")
# Con errores en x también:
# ax.errorbar(mediciones_x, mediciones_y, yerr=errores_y, xerr=errores_x, fmt=".k", ecolor="k",  label="Datos experimentales")

x_fit_n = np.linspace(np.min(mediciones_x), np.max(mediciones_x), 1000, endpoint=True)
ax.plot(x_fit_n, ajuste_funcion(x_fit_n, *popt_n), ".", color="darkslategray", label="Ajuste")


ax.set_xlabel("Eje x [u]")
ax.set_ylabel("Eje y [u]")


ax.legend(loc="upper left")
ax.grid(alpha=0.6)


ax.set_xlim(0, 1)
ax.set_ylim(0, 1)


ax.axvline(x=3.83999941e-06, color="cadetblue", linestyle="--", linewidth=1, label="Label vline")
ax.axhspan(-0.0003*1000, -0.0002*1000, color="darkcyan", alpha=0.4, label="Label hspan")
ax.axvspan(-0.0003*1000, -0.0002*1000, color="darkcyan", alpha=0.4, label="Label vspan")



# Ticks personalizados
ax.set_xticks(ax.get_xticks())  # mantiene posiciones
ax.set_xticklabels(np.round(ax.get_xticks()*1e3 + 20, 1))  # cambia etiquetas

# Frecuencia de ticks
ax.xaxis.set_major_locator(ticker.MultipleLocator(3))
ax.yaxis.set_major_locator(ticker.MultipleLocator(0.5))

# Rotar etiquetas
plt.setp(ax.get_xticklabels(), rotation=45)


ax.set_xscale("log")


# Scatter
ax.scatter(puntos_x, puntos_y, s=50, c="firebrick", alpha=0.5)

ax.set_title("")

# Guardar la figura
fig.savefig("direccion.png", dpi=300)


plt.show()





#gamas de colores que combinan bien









#%% gráfico de a 3


# Crear figura
fig = plt.figure(figsize=(10, 6))

# Ejes (x0, y0, width, height)
ax1 = fig.add_axes([0.05, 0.1, 0.6, 0.8])   # Gráfico principal (más alto)
ax2 = fig.add_axes([0.7, 0.55, 0.25, 0.35]) # Gráfico secundario (arriba derecha)
ax3 = fig.add_axes([0.7, 0.1, 0.25, 0.35])  # Texto o leyenda (abajo derecha)

# Graficar
ax1.plot(spline_H_t(x_fit), spline_B_t(x_fit), ".", color = "darkcyan", label='interpolación')
ax1.plot(H, B, ".k", label='datos')

ax1.axhline(B_mean_pos, color="teal", linestyle="dashed", label=f"M_r: {B_mean_pos:.4f} ± {B_err_pos:.4f}")
ax1.axhspan(B_min_pos, B_max_pos, color='darkcyan', alpha=0.3, label='Banda de incertidumbre')

ax1.axhline(B_mean_neg, color="blueviolet", linestyle="dashed", label=f"M_r: {B_mean_neg:.4f} ± {B_err_neg:.4f}")
ax1.axhspan(B_min_neg, B_max_neg, color='purple', alpha=0.4, label='Banda de incertidumbre')

#ax1.set_xlim(-1, 1)
ax1.set_title("Curva Histéresis")
ax1.set_xlabel("H [A/m]")
ax1.set_ylabel("B[T]")
ax1.grid(alpha = 0.7)
ax1.legend()


ax2.plot(x_fit_1, lineal(x_fit_1, *popt_n), ".k",  label='Ajuste')
ax2.errorbar(vs_rs[::N], v_pt100[::N], yerr=errores_y[::N], fmt=".b", ecolor='lightseagreen', label='Datos experimentales')

ax2.set_title("Resistencia Platino")
ax2.set_xlabel("Vs/Rs")
ax2.set_ylabel("Vp [v]")
ax2.grid(alpha = 0.7)
ax2.legend(fontsize=8, loc='upper left')

# Texto o leyenda
ax3.axis('off')
ax3.text(0, 0.35, 
        f"T = ({T_n:.2f} ± {err_T:.2f})°C \n"
        "\n"
        f"M_r [+] = {B_mean_pos:.2f} ± {B_err_pos:.2f} \n"
        f"M_r [-] = {B_mean_neg:.2f} ± {B_err_neg:.2f} \n"
        f'Análisis número {i}',
        fontsize=13)

# Mostrar
plt.show()












#Gráfico en un for, con un estilo


# Valores de f a evaluar:
f_vals = [0, 0.01, 0.03, 0.05, 0.1, 0.15, 0.2]


cmap = plt.cm.plasma #Esto es sólo para los colores del gráfico
n = len(f_vals)

fig, ax = plt.subplots(figsize=(6, 4))

for i, f in enumerate(f_vals):
    p1 = p0 + f
    grupo_experimental = binom.rvs(n=n_palabras, p=p1, size=n_pruebas)

    log_likelihoods = binom.logpmf(grupo_experimental, n=n_palabras, p=p0)
    suma_acumulada = np.cumsum(log_likelihoods)
    
    color = cmap(i / n)
    
    ax.plot(suma_acumulada, label=f"f = {f:.2f}", color=color)

ax.set_xlabel("Número de pruebas (m)", fontsize=15)
label = ax.set_ylabel("l(p)", rotation=0, labelpad=20, fontsize=15)
label.set_position((-0.1, 0.4))
ax.legend(loc='lower left')
ax.grid(True, alpha=0.5)


plt.show()


