from django.utils import timezone
from uuid import uuid4
from django.db.models import FileField, ImageField


def custom_upload_to(instance, filename):
    module_name = instance.__class__.__name__.lower()
    ext = filename.split('.')[-1]
    unique_filename = f'{uuid4().hex}.{ext}'
    path = f'files/{module_name}/{timezone.now().strftime("%Y/%m")}/{unique_filename}'
    return path

class CustomFileField(FileField):
    def __init__(self, *args, **kwargs):
        kwargs['upload_to'] = kwargs.get('upload_to', custom_upload_to)
        super().__init__(*args, **kwargs)

class CustomImageField(ImageField):
    def __init__(self, *args, **kwargs):
        kwargs['upload_to'] = kwargs.get('upload_to', custom_upload_to)
        super().__init__(*args, **kwargs)
