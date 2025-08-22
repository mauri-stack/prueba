import numpy as np
import matplotlib.pyplot as plt


señal = []
tiempos = [] #(en segundos)
#(arrays)



plt.plot(tiempos, señal, '.', color = 'lightseagreen', label= 'señal')

plt.xlabel('Tiempo (s)')
plt.ylabel('Voltaje (V)')

plt.grid()
plt.show()




fft_señal = np.fft.fft(señal) #hace la fft, devuelve los coeficientes complejos

largo = len(tiempos)
d_tiempo = np.mean(np.diff(tiempos))
frecuencias = np.fft.fftfreq(largo,d_tiempo) #creamos una lista de frecuencias, con esta función asociamos a cada índice de los coefs de la fft su frecuencia correspondiente (en las unidades en las que esté tiempos)

fft_abs_señal = np.abs(fft_señal) # le tomamos el valor absoluto a la transformada, o sea los módulos de los coeficientes, ya que en este caso vamos a ver lo que aporta en total cada componente y no las fases de estas; si se quiere, no distingue si la componente de esa frecuencia es de un seno o un coseno


frecuencias = frecuencias[np.arange(largo//2)] #Como la fft te devuelve los coeficientes duplicados, solo tomamos los positivos, el // te divide y redondea a un número entero
fft_abs_señal = fft_abs_señal[np.arange(largo//2)]

plt.figure()
plt.title('Respuesta al impulso en el espacio de frecuencias')
plt.xlabel('Frecuencia (Hz)')
plt.ylabel('Amplitud')
plt.plot(frecuencias, fft_abs_señal, '.', color = 'mediumblue', label='FFT')
plt.legend()
plt.xlim(0, 100)
plt.grid(True)
#plt.savefig("transformada.pdf") # descomentar si se quiere almacenar la figura
plt.show()




#Señal y su transformada en un mismo gráfico

fig1, (ax1, ax2) = plt.subplots(nrows = 2, ncols =1)

ax1.plot(tiempos, señal, '.', color = 'lightseagreen', label='señal')

ax2.plot(frecuencias, fft_abs_señal, '.', color = 'mediumblue', label='FFT señal')
ax2.vlines(frecuencias, ymin=0, ymax=fft_abs_señal, color='mediumblue')
#ax2.plot(x, y, label='Otro plot')

ax1.legend(loc="upper right", frameon=True)
#ax1.set_title('')
ax1.set_ylabel('Amplitud (V)')
ax1.set_xlabel('Tiempo (s)')
ax1.set_xlim(0,0.25)
#ax1.set_ylim(0,100)


ax2.legend(loc="upper right", frameon=True)
#ax2.set_title('')
ax2.set_xlabel('Frecuencia (Hz)')
ax2.set_ylabel('Módulo coeficientes')
ax2.set_xlim(0,100)
#ax2.set_ylim(0,100)

fig1.subplots_adjust(hspace=0.3)
#plt.tight_layout()

plt.show()


