
# Los 10 rangos del 40, EN ORDEN 
RANGOS = ("A", "2", "3", "4", "5", "6", "7", "J", "Q", "K")

# Valor de cada rango: A=1, 2=2, ...
ORDEN = {r: i + 1 for i, r in enumerate(RANGOS)}

# Solo de A a 7 pueden SUMAR 
VALOR_SUMA = {r: ORDEN[r] for r in RANGOS[:7]}

# 4 copias de cada rango= 40 cartas
COPIAS_POR_RANGO = 4