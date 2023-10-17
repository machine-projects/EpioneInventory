from django.shortcuts import render
from usuario.handler import UsuarioHandler
from django.views.decorators.http import require_http_methods

from django.contrib import messages

# API 
@require_http_methods(["GET"])
def rest_get(request):
    handler = UsuarioHandler()
    result = handler.get_paginate(request)
    return result.response()

@require_http_methods(["POST"])
def rest_add(request):
    handler = UsuarioHandler()
    result = handler.add(request)
    return result.response()

@require_http_methods(["POST"])
def rest_update(request):
    handler = UsuarioHandler()
    result = handler.update(request)
    return result.response()

@require_http_methods(["POST"])
def rest_delete(request):
    handler = UsuarioHandler()
    result = handler.delete(request)
    return result.response()

# RENDER

def get(request):
    handler = UsuarioHandler()
    result = handler.get_paginate(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'produto': result.result['data']})
        
@require_http_methods(["POST"])
def add(request):
    handler = UsuarioHandler()
    result = handler.add(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'produto': result.result['data']})

@require_http_methods(["POST"])
def update(request):
    handler = UsuarioHandler()
    result = handler.update(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'produto': result.result['data']})

@require_http_methods(["POST"])
def delete(request):
    handler = UsuarioHandler()
    result = handler.delete(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'produto': result.result['data']})
