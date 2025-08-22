
from scipy.interpolate import UnivariateSpline


# Ver de si hay una manera mejor de interpolar, igual esta es bastante goodd




spline_B_t = UnivariateSpline(t_H, B, s=0) # calculo la interpolación
spline_H_t = UnivariateSpline(t_H, H, s=0)

x_fit = np.linspace(0.0001, t_H[-1], 5000)

H_interp = spline_H_t(x_fit)
B_interp = spline_B_t(x_fit)

