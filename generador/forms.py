from django import forms

class GeneradorForm(forms.Form):
    OPCIONES = [
        ('exp', 'Crecimiento / Decrecimiento Exponencial'),
        ('pol', 'Ejercicios Polinómicos'),
    ]

    tipo = forms.ChoiceField(choices=OPCIONES)
    cantidad = forms.IntegerField(min_value=1, max_value=10, initial=5)
    mostrar = forms.BooleanField(required=False, label="Mostrar respuestas")
