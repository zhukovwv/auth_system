from django.urls import path
from core.mock_documents.views import (
    DocumentListView,
    DocumentCreateView,
)

urlpatterns = [
    path("", DocumentListView.as_view()),
    path("create/", DocumentCreateView.as_view()),
]
