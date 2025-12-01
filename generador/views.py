from django.shortcuts import render
from .forms import GeneradorForm
from .utils import ejercicio_exponencial, ejercicio_polinomico

def index(request):
    ejercicios = request.session.get("ejercicios", [])
    mostrar = request.session.get("mostrar", False)
    form = GeneradorForm()

    # Generar nuevos ejercicios
    if request.method == "GET" and "generar" in request.GET:
        form = GeneradorForm(request.GET)
        if form.is_valid():
            tipo = form.cleaned_data["tipo"]
            cantidad = form.cleaned_data["cantidad"]

            ejercicios = []
            for _ in range(cantidad):
                if tipo == "exp":
                    ejercicios.append(ejercicio_exponencial())
                else:
                    ejercicios.append(ejercicio_polinomico())

            request.session["ejercicios"] = ejercicios
            request.session["mostrar"] = False
            mostrar = False

    # Mostrar respuestas sin regenerar
    if request.method == "POST" and "mostrar_respuestas" in request.POST:
        mostrar = True
        request.session["mostrar"] = True

    return render(request, "generador/index.html", {
        "form": form,
        "ejercicios": ejercicios,
        "mostrar": mostrar
    })
