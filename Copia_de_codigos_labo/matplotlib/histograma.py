
import matplotlib.pyplot as plt


n = len(muestras)

fig, ax = plt.subplots(1, 1, figsize=(6, 3))
ax.hist(muestras, density=True, bins=np.arange(-0.5, n+1.5, 1), histtype='barstacked', alpha=0.7, color='teal', edgecolor='gray')
#ax.hist(muestras, density=True, bins=np.arange(-0.5, n+1.5, 1), histtype='barstacked', alpha=0.7, color='darkmagenta', edgecolor='indigo')
ax.set_title('Datos Grupo A')
ax.set_xlabel('variable aleatoria', fontsize=13)
#label = ax.set_ylabel('Densidad de\nprobabilidad', rotation=0, labelpad=55, fontsize=13)
#label.set_position((-0.1, 0.38))  # (x, y) en coordenadas relativas del eje
#ax.set_ylabel('Densidad de \nprobabilidad', rotation=0, labelpad=40)
#ax.set_xlim(0, 11.5)
#ax.legend(title=f'$p_0$ = {p0_estimado:.4f} ± {sigma_p0:.4f}', loc='upper left', frameon=True)
plt.show()


#ax.hist(T_0true, density=True, bins= 'auto', histtype='barstacked', alpha=0.7, color='teal', edgecolor='gray')





