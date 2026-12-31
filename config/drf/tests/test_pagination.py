import json

from django.test import SimpleTestCase
from rest_framework.request import Request
from rest_framework.test import APIRequestFactory

from config.drf.pagination import StandardPageNumberPagination
from config.drf.renderers import EnvelopeJSONRenderer


class PaginationTests(SimpleTestCase):
    def setUp(self):
        self.factory = APIRequestFactory()
        self.items = [{"id": i} for i in range(1, 151)]

    def paginate(self, query_params=""):
        django_request = self.factory.get(f"/test/?{query_params}")
        request = Request(django_request)

        paginator = StandardPageNumberPagination()
        page = paginator.paginate_queryset(self.items, request)

        return paginator, page

    def test_default_page_size_is_20(self):
        paginator, page = self.paginate()

        self.assertEqual(len(page), 20)
        self.assertEqual(paginator.page.number, 1)

    def test_page_size_can_be_configured(self):
        _, page = self.paginate("page_size=50")

        self.assertEqual(len(page), 50)

    def test_page_size_respects_maximum_limit(self):
        _, page = self.paginate("page_size=150")

        self.assertEqual(len(page), 100)

    def test_paginated_response_uses_standard_envelope(self):
        paginator, page = self.paginate()

        response = paginator.get_paginated_response(page)

        response.accepted_renderer = EnvelopeJSONRenderer()
        response.accepted_media_type = "application/json"
        response.renderer_context = {
            "view": type(
                "MockView",
                (),
                {"paginator": paginator},
            )()
        }

        response.render()

        rendered_data = json.loads(response.content)

        self.assertEqual(rendered_data["success"], True)
        self.assertEqual(len(rendered_data["data"]), 20)
        self.assertEqual(
            rendered_data["meta"]["pagination"]["count"],
            150,
        )

    def test_pagination_navigation(self):
        paginator, _ = self.paginate("page=2")

        response = paginator.get_paginated_response([])

        self.assertEqual(paginator.page.number, 2)
        self.assertIsNotNone(response.data["meta"]["pagination"]["next"])
        self.assertIsNotNone(response.data["meta"]["pagination"]["previous"])
