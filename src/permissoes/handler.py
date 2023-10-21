import os
from django.core.paginator import Paginator
from common.handler_result import HandlerResult
from django.contrib.auth.models import Permission
# from .forms import  AddUserToPermissionForm, PermissionForm, PermissionChangeForm
from django.contrib.auth.models import Permission

class PermissoesHandler():
    def __init__(self):
        pass
    def _permissao_dict(self, formdata):  
        permissao_dict ={
            'id': formdata.id,
            'name': formdata.name,
            
        }
        return permissao_dict

    def get_paginate(self, request):
        get_by_id = request.GET.get("id", False)
        get_by_name = request.GET.get("name", False)
        per_page = int(request.GET.get("per_page", 50))
        if get_by_id:
             permissao = Permission.objects.filter(id=get_by_id)
        elif get_by_name:
            permissao = Permission.objects.filter(name__icontains=get_by_name)
        else:
            permissao = Permission.objects.all()
        
        page_number = request.GET.get("page", 1)
        paginator = Paginator(permissao, per_page)
        page_obj = paginator.get_page(page_number)
        permissaos = [
            self._permissao_dict(permissao)
            for permissao in page_obj
        ]
 
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=permissaos,
                             pagination=paginator)

 