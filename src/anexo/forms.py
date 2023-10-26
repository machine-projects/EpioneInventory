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


class anexoForm(forms.Form):
    arquivo = MultipleFileField(required=False)
    instacia = forms.CharField(max_length=50, required=False)
    id_operacao = forms.IntegerField(required=False)
    class Meta:
        model = Anexo
        fields = ['id_operacao', "instacia", "arquivo"]
    def clean(self):
        cleaned_data = super().clean()

        # Verifica se pelo menos um arquivo foi fornecido
        arquivo = cleaned_data.get('arquivo')
        if arquivo:
            # Se pelo menos um arquivo foi fornecido, então os outros campos são requeridos
            instacia = cleaned_data.get('instacia')
            id_operacao = cleaned_data.get('id_operacao')

            if not instacia:
                self.add_error('instacia', 'Este campo é obrigatório quando um arquivo é fornecido.')

            if not id_operacao:
                self.add_error('id_operacao', 'Este campo é obrigatório quando um arquivo é fornecido.')

        return cleaned_data
