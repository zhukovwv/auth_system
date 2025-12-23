from rest_framework.views import APIView
from rest_framework.response import Response
from core.access.permissions import HasRBACPermission
from drf_spectacular.utils import extend_schema


class DocumentListView(APIView):
    permission_classes = [HasRBACPermission]

    resource = "documents"
    action_name = "read"

    @extend_schema(
        tags=["Documents"],
        responses={
            200: {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "integer"},
                        "title": {"type": "string"},
                    },
                },
            },
            401: None,
            403: None,
        },
    )
    def get(self, request):
        return Response([
            {"id": 1, "title": "Internal document"},
            {"id": 2, "title": "Finance report"},
        ])

class DocumentCreateView(APIView):
    permission_classes = [HasRBACPermission]

    resource = "documents"
    action_name = "create"

    @extend_schema(
        tags=["Documents"],
        request={
            "application/json": {
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                },
                "required": ["title"],
            }
        },
        responses={201: None, 401: None, 403: None},
    )
    def post(self, request):
        return Response(status=201)
