from django.shortcuts import render
from .forms import GeneradorForm
from .utils import ejercicio_exponencial, ejercicio_polinomico

def index(request):
    form = GeneradorForm(request.GET or None)
    ejercicios = []

    if form.is_valid():
        tipo = form.cleaned_data["tipo"]
        cantidad = form.cleaned_data["cantidad"]
        mostrar = form.cleaned_data["mostrar"]

        for _ in range(cantidad):
            if tipo == "exp":
                ejercicios.append(ejercicio_exponencial())
            else:
                ejercicios.append(ejercicio_polinomico())
    else:
        mostrar = False

    return render(request, "generador/index.html", {
        "form": form,
        "ejercicios": ejercicios,
        "mostrar": mostrar
    })
