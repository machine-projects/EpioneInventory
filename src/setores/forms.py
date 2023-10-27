from django import forms
from .models import Setores

class SetoresForm(forms.ModelForm):
    nome = forms.CharField(max_length=50, required=True, label='Nome')
    descricao = forms.CharField(max_length=200, required=False, label='Descrição')
    class Meta:
        model = Setores
        fields = [ "nome", "descricao"]
