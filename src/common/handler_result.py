
from django.http import JsonResponse


class HandlerResult():
    def __init__(self, result: dict, status_code: int):
        self.result = result
        self.status_code = status_code
    
    
    def response(self) -> JsonResponse:
        return JsonResponse(self.result, status=self.status_code)