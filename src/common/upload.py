from django.utils import timezone
from uuid import uuid4
from django.db.models import FileField, ImageField
from django import forms


class MultipleFileInputForm(forms.ClearableFileInput):
    allow_multiple_selected = True


def custom_upload_to(instance, filename):
    module_name = instance.__class__.__name__.lower()
    ext = filename.split('.')[-1]
    unique_filename = f'{uuid4().hex}.{ext}'
    path = f'{module_name}/{timezone.now().strftime("%Y/%m")}/{unique_filename}'
    return path


class MultipleFileFieldForm(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInputForm())
        kwargs['upload_to'] = kwargs.get('upload_to', custom_upload_to)
        kwargs['blank'] = True  # O campo pode ser em branco
        kwargs['null'] = True  # O campo pode ser nulo
        super().__init__(*args, **kwargs)
    
    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = single_file_clean(data, initial)
        return result


class CustomFileField(FileField):
    def __init__(self, *args, **kwargs):
        kwargs['upload_to'] = kwargs.get('upload_to', custom_upload_to)
        kwargs['blank'] = True  # O campo pode ser em branco
        kwargs['null'] = True  # O campo pode ser nulo
        super().__init__(*args, **kwargs)

class CustomImageField(ImageField):
    def __init__(self, *args, **kwargs):
        kwargs['upload_to'] = kwargs.get('upload_to', custom_upload_to)
        kwargs['blank'] = True  # O campo pode ser em branco
        kwargs['null'] = True  # O campo pode ser nulo
        super().__init__(*args, **kwargs)
