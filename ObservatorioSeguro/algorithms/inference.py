"""Punto 5. Inferencia mediante encadenamiento hacia adelante."""
from models.logic import match_premises, substitute


def forward_chain(kb):
    """Retorna una tupla con los hechos originales y derivados, sin duplicados.

    Cada ronda usa los hechos disponibles al comenzarla. La base de entrada
    debe conservarse.
    kb.facts contiene objetos Atom; kb.rules contiene objetos Rule con los
    atributos premises y conclusion. Los hechos se comparan directamente.

    Tips:
    - match_premises(regla.premises, hechos) genera (sustitución, hechos usados).
      Si no hay coincidencias, no genera resultados. La sustitución es un
      diccionario, por ejemplo {'?p': 'ana'}.
    - substitute(regla.conclusion, sustitución) retorna un nuevo objeto Atom
      con las variables reemplazadas por los valores de la sustitución.
    """
    # TODO: Add your code here

    # copiamos los hechos iniciales para no modificar la base original
    hechos = list(kb.facts)
    hubo_cambios = True

    while hubo_cambios:
        hubo_cambios = False
        nuevos_ronda = []

        # en cada ronda solo evaluamos con los hechos que ya estaban al inicio de la ronda
        for regla in kb.rules:
            for sustitucion, _ in match_premises(regla.premises, hechos):
                conclusion = substitute(regla.conclusion, sustitucion)

                # evitamos meter duplicados ni de rondas pasadas ni de la ronda actual
                if conclusion not in hechos and conclusion not in nuevos_ronda:
                    nuevos_ronda.append(conclusion)

        if nuevos_ronda:
            hechos.extend(nuevos_ronda)
            hubo_cambios = True

    return tuple(hechos)
    # FIN DEL BLOQUE DEL ESTUDIANTE
