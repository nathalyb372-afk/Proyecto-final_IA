
from collections import Counter 
from dataclasses import dataclass

# Los 10 rangos del 40, EN ORDEN 
RANGOS = ("A", "2", "3", "4", "5", "6", "7", "J", "Q", "K")

# Valor de cada rango: A=1, 2=2, ...
ORDEN = {r: i + 1 for i, r in enumerate(RANGOS)}
POR_ORDEN = {v: r for r, v in ORDEN.items()}

# Solo de A a 7 pueden SUMAR 
VALOR_SUMA = {r: ORDEN[r] for r in RANGOS[:7]}

# 4 copias de cada rango= 40 cartas
COPIAS_POR_RANGO = 4

# Formas alternativas de escribir una carta 
_ALIAS = {"1": "A", "AS": "A", "SOTA": "J", "JOTA": "J",
          "QUINA": "Q", "REY": "K"}


def normalizar(carta) -> str:
    """Convierte una entrada del usuario ('a', 1, 'rey') a un rango válido."""
    c = str(carta).strip().upper()
    c = _ALIAS.get(c, c)
    if c not in ORDEN:
        raise ValueError(f"Carta inválida: {carta!r}. Use {', '.join(RANGOS)}")
    return c

def ordenar(cartas) -> tuple:
    """Devuelve las cartas como tupla ordenada por su valor (A primero, K último)."""
    return tuple(sorted((normalizar(c) for c in cartas), key=ORDEN.__getitem__))

def quitar(multiconjunto: tuple, cartas) -> tuple:
    """Quita UNA copia de cada carta indicada; da error si alguna no está."""
    resto = list(multiconjunto)
    for c in cartas:
        resto.remove(c)            # error si la carta no existe
    return tuple(resto)

def _escalera(mesa_restante: tuple, desde: str) -> tuple:
    """Cartas consecutivas ascendentes a partir de `desde` que están en la mesa."""
    disponibles = Counter(mesa_restante)     #Asume que ya se campturo la carta de la mesa y empieza a ver las cartas consecutivas para llevarlas. 
    tomadas = []
    sig = ORDEN[desde] + 1
    while sig in POR_ORDEN and disponibles[POR_ORDEN[sig]] > 0:
        tomadas.append(POR_ORDEN[sig])
        disponibles[POR_ORDEN[sig]] -= 1
        sig += 1
    return tuple(tomadas)



@dataclass(frozen=True)
class Jugada:
    """Una acción: lanzar `carta` y, si aplica, levantar cartas de la mesa."""
    carta: str
    tipo: str = "lanzar"          # 'igualacion' | 'suma' | 'lanzar' (sin captura)
    base: tuple = ()              # la(s) carta(s) de mesa que capturé directamente
    escalera: tuple = ()          # cartas consecutivas levantadas después
    caida: bool = False
    limpia: bool = False


def capturas_posibles(carta: str, mesa: tuple, ultima: str = None) -> list:
    carta = normalizar(carta)
    opciones = []

    # --- BLOQUE 1: IGUALACIÓN ---
    if carta in mesa:
        resto = quitar(mesa, [carta])          # saco la carta igualada
        esc = _escalera(resto, carta)          # ¿qué consecutivas siguen?
        resto = quitar(resto, esc)             # saco también la escalera
        opciones.append(Jugada(carta, "igualacion", (carta,), esc,
                               caida=(ultima == carta), limpia=not resto))

    return opciones or [Jugada(carta)]   # si no hubo captura, solo "lanzar"