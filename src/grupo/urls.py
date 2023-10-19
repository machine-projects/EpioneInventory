from django.urls import path
from django.views.decorators.csrf import csrf_exempt
from . import views

app_name = "grupo"
urlpatterns = [

    path("", csrf_exempt(views.get), name="index"),
    path("add", csrf_exempt(views.add), name="add"),
    path("update", csrf_exempt(views.update), name="update"),
    path("delete", csrf_exempt(views.delete), name="delete"),
    
    
    path("api/get", csrf_exempt(views.rest_get), name="get"),
    path("api/add", csrf_exempt(views.rest_add), name="add"),
    path("api/update", csrf_exempt(views.rest_update), name="update"),
    path("api/delete", csrf_exempt(views.rest_delete), name="delete"),
    path("api/add_user", csrf_exempt(views.add_user), name="add_user"),

]