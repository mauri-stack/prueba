import numpy as np

np.random.seed(14)

#devuelven un array con m realizaciones de la v.a.

#Binomial
from scipy.stats import binom
muestras = binom.rvs(n, p0, size=m)

#Probabilidad acumulada entre dos valores (P(a ≤ X ≤ b))
prob_intervalo = binom.cdf(b, n, p0) - binom.cdf(a - 1, n, p0)
#Es a-1 para que no incluya la prob de obtener a
#Y así, la resta sí incluye al valor de a
#En las continuas no hace falta porque la prob de valer a exacto es 0

#Pmf (pdf discreta) en x 
pmf_valor = binom.pmf(x, n, p0)

#cdf - acumulada hasta x (inclusive)
cdf_valor = binom.cdf(x, n, p0)




#Poisson
from scipy.stats import poisson
muestras = poisson.rvs(mu=lam, size=m) #lam = tasa (lambda)
prob_intervalo = poisson.cdf(b, lam) - poisson.cdf(a-1, lam)
pmf_valor = poisson.pmf(x, lam)
cdf_valor = poisson.cdf(x, lam)




#Chi 2 con n g.l. (df = n)
from scipy.stats import chi2

muestras = chi2.rvs(df, size=m)
prob_intervalo = chi2.cdf(b, df) - chi2.cdf(a, df)
pdf_valor = chi2.pdf(x, df)
cdf_valor = chi2.cdf(x, df)




#Uniforme (entre a y b)
from scipy.stats import uniform
muestras = uniform.rvs(loc=a, scale=b-a, size=m)
prob_intervalo = uniform.cdf(x2, loc=a, scale=b-a) - uniform.cdf(x1, loc=a, scale=b-a)
#intervalo entre x1 y x2
pdf_valor = uniform.pdf(x, loc=a, scale=b-a)
cdf_valor = uniform.cdf(x, loc=a, scale=b-a)




#Exponencial
from scipy.stats import expon
#lam (lambda es el coef que multiplica en el exponente, λ.e^{-λ x})

muestras = expon.rvs(scale=1/lam, size=m)
prob_intervalo = expon.cdf(b, scale=1/lam) - expon.cdf(a, scale=1/lam)
pdf_valor = expon.pdf(x, scale=1/lam)
cdf_valor = expon.cdf(x, scale=1/lam)













#Binomial negativa

from scipy.stats import nbinom
#k  # número de éxitos deseados
#p  # probabilidad de éxito

#voy a usar como v.a. a la cantidad de intentos n
#pero la funcion de scipy usa como v.a. f = n-k,
#la cantidad de fracasos (hasta llegar a k éxitos)
#para esto simplemente uso n-k en el argumento (checkearr igual)

muestras = nbinom.rvs(k, p, size=m)
prob_intervalo = nbinom.cdf(b - k, k, p) - nbinom.cdf((a-k)-1, k, p)
pmf_valor = nbinom.pmf(x - k, k, p)
cdf_valor = nbinom.cdf(x - k, k, p)





#Hipergeométrica
from scipy.stats import hypergeom
#k(v.a.) cantidad de éxitos de la muestra de n elementos

muestras = hypergeom.rvs(N, K, n, size=m)
prob_intervalo = hypergeom.cdf(b, N, K, n) - hypergeom.cdf(a-1, N, K, n)
pmf_valor = hypergeom.pmf(x, N, K, n)
cdf_valor = hypergeom.cdf(x, N, K, n)


