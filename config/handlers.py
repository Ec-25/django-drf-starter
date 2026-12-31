from django.conf import settings
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render


def _is_api_request(request):
    api_prefix = f"/{settings.API_PREFIX}"
    return request.path.startswith(api_prefix)


def _error_response(request, status_code, code, message, template_name):
    if _is_api_request(request):
        return JsonResponse(
            {
                "success": False,
                "errors": {
                    "code": code,
                    "message": message,
                },
            },
            status=status_code,
        )

    if settings.ENABLE_ERROR_TEMPLATES:
        return render(
            request,
            template_name,
            status=status_code,
        )

    return HttpResponse(
        f"<h1>{status_code} - {message}</h1>",
        status=status_code,
        content_type="text/html; charset=utf-8",
    )


def bad_request(request, exception=None):
    return _error_response(
        request,
        400,
        "bad_request",
        "The request could not be understood.",
        "errors/400.html",
    )


def permission_denied(request, exception=None):
    return _error_response(
        request,
        403,
        "permission_denied",
        "You do not have permission to access this resource.",
        "errors/403.html",
    )


def page_not_found(request, exception=None):
    return _error_response(
        request,
        404,
        "not_found",
        "The requested resource was not found.",
        "errors/404.html",
    )


def server_error(request):
    return _error_response(
        request,
        500,
        "internal_server_error",
        "An unexpected error occurred.",
        "errors/500.html",
    )
