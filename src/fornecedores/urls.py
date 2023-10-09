from django.urls import path
from django.views.decorators.csrf import csrf_exempt
from . import views

app_name = "fornecedores"
urlpatterns = [
    path("", csrf_exempt(views.index), name="index"),
    path("rest", csrf_exempt(views.rest), name="rest"),
    # path("add", csrf_exempt(views.add), name="add"),
]