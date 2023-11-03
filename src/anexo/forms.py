from django import forms
from .models import Anexo

class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True

class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = single_file_clean(data, initial)
        return result

class AnexoForm(forms.Form):
    arquivo = MultipleFileField(required=False)
    def __init__(self, *args, **kwargs):
        self.instancia = kwargs.get('instancia', None)
        self.id_operacao = kwargs.get('id_operacao', None)
        kwargs.pop('instancia')
        kwargs.pop('id_operacao')
        super(AnexoForm, self).__init__(*args, **kwargs)
    class Meta:
        model = Anexo
        fields = ["arquivo"]
    
    def clean(self, **kwargs):
        cleaned_data = super().clean()
        arquivo = cleaned_data.get('arquivo')
        if arquivo:
            if not self.instancia:
                self.add_error('instancia', 'Este campo é obrigatório quando um arquivo é fornecido.')
            if not self.id_operacao:
                self.add_error('id_operacao', 'Este campo é obrigatório quando um arquivo é fornecido.')
        return cleaned_data
    def save(self):   
        arquivo = self.cleaned_data['arquivo']
        if arquivo:
            anexo = Anexo(arquivo=arquivo, instacia=self.instancia, id_operacao=self.id_operacao)
            anexo.save()