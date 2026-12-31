from unittest.mock import patch

from django.db import DatabaseError
from rest_framework import status
from rest_framework.test import APITestCase


class ReadinessCheckTests(APITestCase):
    @patch("apps.health.views.connection.ensure_connection")
    def test_readiness_returns_200_when_database_is_available(self, mock_connection):
        response = self.client.get("/api/v1/health/ready/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.data,
            {
                "status": "ok",
                "database": "ok",
            },
        )

        mock_connection.assert_called_once()

    @patch("apps.health.views.connection.ensure_connection")
    def test_readiness_returns_503_when_database_is_unavailable(self, mock_connection):
        mock_connection.side_effect = DatabaseError("Database unavailable")

        response = self.client.get("/api/v1/health/ready/")

        self.assertEqual(
            response.status_code,
            status.HTTP_503_SERVICE_UNAVAILABLE,
        )
        self.assertEqual(
            response.data,
            {
                "status": "unavailable",
                "database": "unavailable",
            },
        )
