from django.conf import settings
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path(
        f"{settings.API_PREFIX}v1/",
        include(("config.api.v1.urls", "api"), namespace="v1"),
    ),
]

handler400 = "config.handlers.bad_request"
handler403 = "config.handlers.permission_denied"
handler404 = "config.handlers.page_not_found"
handler500 = "config.handlers.server_error"

if settings.ENABLE_ADMIN:
    urlpatterns.append(
        path("admin/", admin.site.urls),
    )

if settings.ENABLE_API_DOCS:
    from drf_spectacular.views import (
        SpectacularAPIView,
        SpectacularRedocView,
        SpectacularSwaggerView,
    )

    urlpatterns += [
        path(
            f"{settings.API_PREFIX}docs/schema/",
            SpectacularAPIView.as_view(),
            name="schema",
        ),
        path(
            f"{settings.API_PREFIX}docs/swagger/",
            SpectacularSwaggerView.as_view(url_name="schema"),
            name="swagger-ui",
        ),
        path(
            f"{settings.API_PREFIX}docs/redoc/",
            SpectacularRedocView.as_view(url_name="schema"),
            name="redoc",
        ),
    ]
