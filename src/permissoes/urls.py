from django.urls import path
from django.views.decorators.csrf import csrf_exempt
from . import views

app_name = "permissoes"
urlpatterns = [

    path("", csrf_exempt(views.get), name="grupo"),
    path("api/get", csrf_exempt(views.rest_get), name="get"),
]