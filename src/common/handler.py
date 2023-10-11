from django.conf import settings
from django.shortcuts import get_object_or_404
import os
from django.http import FileResponse

class CommonHandler():
    def __init__(self):
        pass

    def getFile(self, path):
        full_path = os.path.join(settings.BASE_DIR, path)
        get_object_or_404(os.path.exists(full_path))
        return FileResponse(open(full_path, "rb"))
        
