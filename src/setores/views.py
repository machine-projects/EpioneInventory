from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from setores.handler import SetoresHandler
from .models import Setores
from django.core.paginator import Paginator
from django.views.decorators.http import require_http_methods
from setores.forms import SetoresForm

from django.contrib import messages

# API 
@require_http_methods(["GET"])
def rest_get(request):
    handler = SetoresHandler()
    result = handler.get_paginate(request)
    return result.response()

@require_http_methods(["POST"])
def rest_add(request):
    handler = SetoresHandler()
    result = handler.add(request)
    return result.response()

@require_http_methods(["POST"])
def rest_update(request):
    handler = SetoresHandler()
    result = handler.update(request)
    return result.response()

@require_http_methods(["POST"])
def rest_delete(request):
    handler = SetoresHandler()
    result = handler.delete(request)
    return result.response()

# RENDER

def get(request):
    handler = SetoresHandler()
    result = handler.get_paginate(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'setores.html', {'setor': result})
        
@require_http_methods(["POST", "GET"])
def add(request):
    handler = SetoresHandler()
    result = handler.add(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    form = SetoresForm()
    return render(request, 'setores.form.html', {'setor': result.result['data'], 'form': form})

@require_http_methods(["POST"])
def update(request):
    handler = SetoresHandler()
    result = handler.update(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'setor': result.result['data']})

@require_http_methods(["POST"])
def delete(request):
    handler = SetoresHandler()
    result = handler.delete(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    return render(request, 'index.html', {'setor': result.result['data']})
