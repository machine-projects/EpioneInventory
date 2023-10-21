from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from permissoes.handler import PermissoesHandler
from django.contrib import messages


# Create your views here.
# API 
@require_http_methods(["GET"])
def rest_get(request):
    handler = PermissoesHandler()
    result = handler.get_paginate(request)
    return result.response()



def get(request):
    handler = PermissoesHandler()
    result = handler.get_paginate(request)
    if result.error:
        messages.add_message(request, messages.ERROR, result.message)
    else: 
        messages.add_message(request, messages.SUCCESS, result.message)
    
    return render(request, 'group_form.html', {'grupo': result.result['data'], 'form': None})