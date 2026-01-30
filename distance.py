import scipy.stats as stats

# Parametros
sigma = 3
r = 5

# Valor critico para la chi-cuadrada
x = (r / sigma) ** 2

# Probabilidad P(R > 5)
prob = 1 - stats.chi2.cdf(x, df=3)

print("P(R > 5) =", prob)
