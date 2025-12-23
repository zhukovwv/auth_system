from django.urls import path, include
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)

urlpatterns = [
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),

    path("api/auth/", include("core.authjwt.urls")),
    path("api/documents/", include("core.mock_documents.urls")),
    path("api/admin/", include("core.access.admin_urls")),
]
