import os
from django.core.paginator import Paginator
from common.handler_result import HandlerResult
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth.models import User
from django.utils import timezone

from usuario.forms import CustomUserCreationForm

class UsuarioHandler():
    def __init__(self):
        pass
    def _usuario_dict(self, formdata):  
        user_dict ={
            'id': formdata.id,
            'username': formdata.username,
            'first_name': formdata.first_name,
            'last_name': formdata.last_name,
            'email': formdata.email,
            'is_active': formdata.is_active,
            'is_superuser': formdata.is_superuser,
            'permissions': [*formdata.get_group_permissions()],
            'groups': list(formdata.groups.values_list('name', flat=True))
        }
        return user_dict

    def get_paginate(self, request):
        get_by_id = request.GET.get("id") or False
        get_by_username = request.GET.get("username") or False
        if get_by_id:
             setor = User.objects.filter(id=get_by_id)
        elif get_by_username:
            setor = User.objects.filter(username__icontains=get_by_username)
        else:
            setor = User.objects.all()
        page_number = request.GET.get("page") or 1
        paginator = Paginator(setor, 10)
        page_obj = paginator.get_page(page_number)
        setor_page = paginator.page(page_number)
        setors = [
            self._usuario_dict(setor)
            for setor in page_obj
        ]
 
        return HandlerResult('Pesquisa realizada com sucesso!',
                             data=setors,
                             pagination=paginator)

    def add(self, request):
        form = CustomUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            # Se o formulário
            novo_setor = form.save()
            return HandlerResult('Usuario Criado com sucesso!',
                                 self._usuario_dict(novo_setor),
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
            setor = User.objects.get(id=_id)
            POST = request.POST
            POST._mutable = True
            POST['date_joined']  = timezone.now()
            form = UserChangeForm(POST, instance=setor)
            if not form.is_valid():
                return HandlerResult('Formulario inválido!', error=True, data=form.errors,
                                    status_code=400)
            data = form.save()
            data = self._usuario_dict(data)
            return HandlerResult('Usuario alterado com sucesso', data=data)
        except Exception as e:
            return HandlerResult('Usuario não encontrado', error=True, status_code=500, data=str(e))

    def delete(self, request):
        _id = request.POST.get("id")
        if not _id or not _id.isnumeric():
            return HandlerResult("ID inválido", error=True, status_code=400)
        _id = int(_id)
        data = dict(id=_id)
        setor = User.objects.filter(id=_id).exists()
        if setor:
            setor = User.objects.filter(id=_id).delete()
            return HandlerResult("Usuario excluído com sucesso", data=data)
        return HandlerResult("Usuario não encontrado", data=data, status_code=404)
