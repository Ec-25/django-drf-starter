from django.core.exceptions import PermissionDenied, SuspiciousOperation
from django.http import Http404
from django.test import SimpleTestCase, override_settings
from django.urls import path
from rest_framework.decorators import api_view
from rest_framework.exceptions import ValidationError


def trigger_bad_request(request):
    raise SuspiciousOperation("Sensitive bad request information")


def trigger_permission_denied(request):
    raise PermissionDenied("Sensitive permission information")


def trigger_not_found(request):
    raise Http404("Sensitive resource information")


def trigger_server_error(request):
    raise RuntimeError("Sensitive internal information")


@api_view(["GET"])
def trigger_drf_server_error(request):
    raise RuntimeError("Sensitive internal information")


@api_view(["GET"])
def trigger_drf_validation_error(request):
    raise ValidationError({"email": ["Invalid email address."]})


urlpatterns = [
    path("bad-request/", trigger_bad_request),
    path("forbidden/", trigger_permission_denied),
    path("not-found/", trigger_not_found),
    path("server-error/", trigger_server_error),
    path("api/test-bad-request/", trigger_bad_request),
    path("api/test-forbidden/", trigger_permission_denied),
    path("api/test-error/", trigger_server_error),
    path(
        "api/drf-test-error/",
        trigger_drf_server_error,
    ),
    path(
        "api/drf-validation-error/",
        trigger_drf_validation_error,
    ),
]

handler400 = "config.handlers.bad_request"
handler403 = "config.handlers.permission_denied"
handler404 = "config.handlers.page_not_found"
handler500 = "config.handlers.server_error"


@override_settings(
    DEBUG=False,
    ROOT_URLCONF=__name__,
    API_PREFIX="api/",
)
class ErrorHandlerTests(SimpleTestCase):
    def setUp(self):
        self.client.raise_request_exception = False

    def get_templates(self, status_code):
        return [
            {
                "BACKEND": "django.template.backends.django.DjangoTemplates",
                "DIRS": [],
                "APP_DIRS": False,
                "OPTIONS": {
                    "loaders": [
                        (
                            "django.template.loaders.locmem.Loader",
                            {
                                f"errors/{status_code}.html": (
                                    f"<h1>Custom {status_code} page</h1>"
                                )
                            },
                        )
                    ],
                },
            }
        ]

    def test_server_error_returns_json(self):
        response = self.client.get("/api/test-error/")

        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json()["errors"]["code"], "internal_server_error")

    def test_bad_request_returns_json(self):
        response = self.client.get("/api/test-bad-request/")

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["errors"]["code"], "bad_request")

    def test_permission_denied_returns_json(self):
        response = self.client.get("/api/test-forbidden/")

        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.json()["errors"]["code"], "permission_denied")

    def test_not_found_returns_json(self):
        response = self.client.get("/api/nonexistent/")

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json()["errors"]["code"], "not_found")

    def assert_minimal_html_response(self, url, status_code):
        response = self.client.get(url)

        self.assertEqual(response.status_code, status_code)
        self.assertEqual(
            response["Content-Type"],
            "text/html; charset=utf-8",
        )
        self.assertIn(
            str(status_code),
            response.content.decode(),
        )

    def assert_custom_template_response(self, url, status_code):
        with override_settings(
            ENABLE_ERROR_TEMPLATES=True,
            TEMPLATES=self.get_templates(status_code),
        ):
            response = self.client.get(url)

        self.assertEqual(response.status_code, status_code)
        self.assertContains(
            response,
            f"Custom {status_code} page",
            status_code=status_code,
        )

    def test_html_400_uses_minimal_fallback(self):
        self.assert_minimal_html_response("/bad-request/", 400)

    def test_html_403_uses_minimal_fallback(self):
        self.assert_minimal_html_response("/forbidden/", 403)

    def test_html_404_uses_minimal_fallback(self):
        self.assert_minimal_html_response("/not-found/", 404)

    def test_html_500_uses_minimal_fallback(self):
        self.assert_minimal_html_response("/server-error/", 500)

    def test_html_400_uses_custom_template(self):
        self.assert_custom_template_response("/bad-request/", 400)

    def test_html_403_uses_custom_template(self):
        self.assert_custom_template_response("/forbidden/", 403)

    def test_html_404_uses_custom_template(self):
        self.assert_custom_template_response("/not-found/", 404)

    def test_html_500_uses_custom_template(self):
        self.assert_custom_template_response("/server-error/", 500)

    def test_drf_unhandled_exception_returns_json(self):
        response = self.client.get("/api/drf-test-error/")

        self.assertEqual(response.status_code, 500)
        self.assertEqual(
            response["Content-Type"],
            "application/json",
        )
        self.assertNotIn(
            "Sensitive internal information",
            response.content.decode(),
        )

    def test_drf_validation_error_returns_standard_format(self):
        response = self.client.get("/api/drf-validation-error/")

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json(),
            {
                "success": False,
                "errors": {
                    "email": ["Invalid email address."],
                },
            },
        )
