import random

def ejercicio_exponencial():
    tipo = random.choice(["crecimiento", "decrecimiento"])
    P0 = random.choice([50, 100, 200, 500, 1000])
    r = random.choice([5, 10, 15, 20]) / 100
    t = random.choice([2, 3, 5])

    if tipo == "crecimiento":
        resultado = P0 * (1 + r) ** t
        formula = f"{P0}(1+{r})^{t}"
    else:
        resultado = P0 * (1 - r) ** t
        formula = f"{P0}(1-{r})^{t}"

    return {
        "enunciado": f"Un valor inicial de {P0} presenta un {tipo} del {int(r*100)}% durante {t} periodos. Calcula el valor final.",
        "resultado": round(resultado, 2),
        "formula": formula,
        "tipo": "Exponencial"
    }


def ejercicio_polinomico():
    a = random.randint(1, 5)
    b = random.randint(-5, 5)
    c = random.randint(-10, 10)
    x = random.randint(-3, 3)

    resultado = a*x**2 + b*x + c

    return {
        "enunciado": f"Dado el polinomio p(x) = {a}x² + {b}x + {c}, calcula p({x}).",
        "resultado": resultado,
        "formula": f"{a}({x})² + {b}({x}) + {c}",
        "tipo": "Polinomio"
    }
