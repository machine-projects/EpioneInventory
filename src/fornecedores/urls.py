from django.urls import path
from django.views.decorators.csrf import csrf_exempt
from . import views

app_name = "fornecedores"
urlpatterns = [
    path("", csrf_exempt(views.index), name="index"),
    path("add", csrf_exempt(views.rest_add), name="add"),
    path("update", csrf_exempt(views.rest_update), name="update"),
    path("delete", csrf_exempt(views.rest_delete), name="delete"),

]