
from django.http import JsonResponse


class HandlerResult:
    def __init__(self, message, data=None, error=False, exception=None, pagination=None, status_code=200):
        self.error=error
        self.message=message
        self.result = {
            'error': error,
            'message': message,
            'data': data,
            'exception': exception,
        }
        if pagination:
            page_obj = pagination.get_page(pagination.per_page)
            self.result['pagination'] = {
                'page_number': page_obj.number,
                'num_pages': pagination.num_pages,
                'has_next': page_obj.has_next(),
                'has_prev': page_obj.has_previous()
            }

        self.status_code = status_code

    def response(self):
        return JsonResponse(self.result, status=self.status_code)
