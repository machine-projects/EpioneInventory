from django.shortcuts import render
from grupo.forms import GroupForm
from grupo.handler import GrupoHandler
from django.views.decorators.http import require_http_methods

from django.contrib import messages

# API 
@require_http_methods(["GET"])
def rest_get(request):
    handler = GrupoHandler()
    result = handler.get_paginate(request)
    return result.response()

@require_http_methods(["POST"])
def rest_add(request):
    handler = GrupoHandler()
    result = handler.add(request)
    return result.response()

@require_http_methods(["POST"])
def add_user(request):
    handler = GrupoHandler()
    result = handler.add_user(request)
    return result.response()

@require_http_methods(["POST"])
def rest_update(request):
    handler = GrupoHandler()
    result = handler.update(request)
    return result.response()

@require_http_methods(["POST"])
def rest_delete(request):
    handler = GrupoHandler()
    result = handler.delete(request)
    return result.response()

# RENDER

def get(request):
    handler = GrupoHandler()
    result = handler.get_paginate(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    form = GroupForm()
    return render(request, 'group_form.html', {'grupo': result.result['data'], 'form': form})
        
@require_http_methods(["POST"])
def add(request):
    handler = GrupoHandler()
    result = handler.add(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'produto': result.result['data']})

@require_http_methods(["POST"])
def update(request):
    handler = GrupoHandler()
    result = handler.update(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'produto': result.result['data']})

@require_http_methods(["POST"])
def delete(request):
    handler = GrupoHandler()
    result = handler.delete(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'produto': result.result['data']})

