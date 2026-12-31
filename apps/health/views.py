from django.db import DatabaseError, connection
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def health_check(request):
    return Response(
        {
            "status": "ok",
        },
        status=status.HTTP_200_OK,
    )


@api_view(["GET"])
def readiness_check(request):
    try:
        connection.ensure_connection()
    except DatabaseError:
        return Response(
            {
                "status": "unavailable",
                "database": "unavailable",
            },
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    return Response(
        {
            "status": "ok",
            "database": "ok",
        },
        status=status.HTTP_200_OK,
    )
