import json

from django.test import SimpleTestCase
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework.test import APIRequestFactory

from config.drf.pagination import StandardPageNumberPagination


class TestListView(ListAPIView):
    pagination_class = StandardPageNumberPagination

    def get_queryset(self):
        return [{"id": i} for i in range(1, 151)]

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        page = self.paginate_queryset(queryset)

        if page is not None:
            return self.get_paginated_response(page)

        return Response(queryset)


class PaginationIntegrationTests(SimpleTestCase):
    def setUp(self):
        self.factory = APIRequestFactory()

    def test_paginated_response_through_real_view(self):
        request = self.factory.get("/test/")

        response = TestListView.as_view()(request)
        response.render()

        rendered_data = json.loads(response.content)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(rendered_data["success"], True)
        self.assertEqual(rendered_data["data"][0], {"id": 1})
        self.assertEqual(len(rendered_data["data"]), 20)

        self.assertEqual(
            rendered_data["meta"]["pagination"]["count"],
            150,
        )
