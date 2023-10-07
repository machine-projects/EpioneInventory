from django.urls import path
from django.views.decorators.csrf import csrf_exempt
from . import views

app_name = "fornecedores"
urlpatterns = [
    path("", views.index, name="index"),
    path("add", csrf_exempt(views.add), name="add"),
    path("delete", csrf_exempt(views.delete), name="delete"),
    # path("<int:question_id>/results/", views.results, name="results"),
    # path("<int:question_id>/vote/", views.vote, name="vote"),
]