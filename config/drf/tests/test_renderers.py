import json

from django.test import SimpleTestCase
from rest_framework.response import Response
from rest_framework.test import APIRequestFactory
from rest_framework.views import APIView


class TestResponseView(APIView):
    def get(self, request):
        return Response(
            {"id": 1, "name": "Producto A"},
            status=200,
        )


class TestCreatedResponseView(APIView):
    def post(self, request):
        return Response(
            {"id": 1, "name": "Producto A"},
            status=201,
        )


class TestNoContentResponseView(APIView):
    def delete(self, request):
        return Response(status=204)


class RendererTests(SimpleTestCase):
    def setUp(self):
        self.factory = APIRequestFactory()

    def test_successful_response_uses_standard_envelope(self):
        request = self.factory.get("/test/")
        response = TestResponseView.as_view()(request)
        response.render()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data,
            {
                "id": 1,
                "name": "Producto A",
            },
        )
        self.assertEqual(
            json.loads(response.content),
            {
                "success": True,
                "data": {
                    "id": 1,
                    "name": "Producto A",
                },
            },
        )

    def test_created_response_uses_standard_envelope(self):
        request = self.factory.post("/test/")
        response = TestCreatedResponseView.as_view()(request)
        response.render()

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            json.loads(response.content),
            {
                "success": True,
                "data": {
                    "id": 1,
                    "name": "Producto A",
                },
            },
        )

    def test_no_content_response_has_empty_body(self):
        request = self.factory.delete("/test/")
        response = TestNoContentResponseView.as_view()(request)
        response.render()

        self.assertEqual(response.status_code, 204)
        self.assertEqual(response.content, b"")
