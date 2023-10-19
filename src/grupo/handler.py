import os
from django.core.paginator import Paginator
from common.handler_result import HandlerResult
from django.contrib.auth.models import Group
from .forms import  AddUserToGroupForm, GroupForm, GroupChangeForm
from django.contrib.auth.models import Permission

class GrupoHandler():
    def __init__(self):
        pass
    def _grupo_dict(self, formdata):  
        user_dict ={
            'id': formdata.id,
            'name': formdata.name,
            'permissions': [perm.codename for perm in formdata.permissions.all()],
            'num_usuarios': formdata.user_set.count(),
            'usuarios': [user.username for user in formdata.user_set.all()]
            
        }
        return user_dict

    def get_paginate(self, request):
        get_by_id = request.GET.get("id") or False
        get_by_name = request.GET.get("name") or False
        if get_by_id:
             grupo = Group.objects.filter(id=get_by_id)
        elif get_by_name:
            grupo = Group.objects.filter(name__icontains=get_by_name)
        else:
            grupo = Group.objects.all()
        
        page_number = request.GET.get("page") or 1
        paginator = Paginator(grupo, 10)
        page_obj = paginator.get_page(page_number)
        grupo_page = paginator.page(page_number)
        grupos = [
            self._grupo_dict(grupo)
            for grupo in page_obj
        ]
 
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=grupos,
                             pagination=paginator)

    def add(self, request):
        form = GroupForm(request.POST, request.FILES)
        if form.is_valid():
            # Se o formulário
            novo_grupo = form.save()
            return HandlerResult('Grupo Criado com sucesso!',
                                 self._grupo_dict(novo_grupo),
                                 status_code=201)
        return HandlerResult('Formulario Invalido!',
                             data=dict(form.errors),
                             error=True,
                             status_code=400)
    def add_user(self, request):
        get_by_user_id = request.GET.get("user_id") or False
        get_by_group_id = request.GET.get("group_id") or False
        if (not get_by_user_id or not get_by_group_id):
            return HandlerResult('Parametros Insuficiente!',
                             data=['user_id', 'group_id'],
                             error=True,
                             status_code=400)
            
        form = AddUserToGroupForm(request.POST)
        if form.is_valid():
            if form.is_valid():
                users = form.cleaned_data['users']
                group = form.cleaned_data['group']
            for user in users:
                group.user_set.add(user)
            return HandlerResult('Grupo Criado com sucesso!',
                                 self._grupo_dict(form),
                                 status_code=201)
        return HandlerResult('Formulario Invalido!',
                             data=dict(form.errors),
                             error=True,
                             status_code=400)

    def update(self, request):
        try:
            _id = request.POST.get("id")
            if not _id or not _id.isnumeric():
                return HandlerResult('ID inválido!', error=True,
                                    status_code=400)
            _id = int(_id)
            grupo = Group.objects.get(id=_id)
            form = GroupChangeForm(request.POST, instance=grupo)
            if not form.is_valid():
                return HandlerResult('Formulario inválido!', error=True, data=form.errors,
                                    status_code=400)
            data = form.save()
            data = self._grupo_dict(data)
            return HandlerResult('Grupo alterado com sucesso', data=data)
        except Exception as e:
            return HandlerResult('Grupo não encontrado', error=True, status_code=500, data=str(e))

    def delete(self, request):
        _id = request.POST.get("id")
        if not _id or not _id.isnumeric():
            return HandlerResult("ID inválido", error=True, status_code=400)
        _id = int(_id)
        data = dict(id=_id)
        grupo = Group.objects.filter(id=_id).exists()
        if grupo:
            grupo = Group.objects.filter(id=_id).delete()
            return HandlerResult("Grupo excluído com sucesso", data=data)
        return HandlerResult("Grupo não encontrado", data=data, status_code=404)
