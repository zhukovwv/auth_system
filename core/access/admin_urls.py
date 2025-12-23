from django.urls import path
from core.access.admin_views import (
    RoleCreateView,
    PermissionCreateView,
    AssignPermissionToRoleView,
    AssignRoleToUserView, RoleListView,
)

urlpatterns = [
    path("roles/", RoleListView.as_view()),
    path("roles/create/", RoleCreateView.as_view()),
    path("permissions/", PermissionCreateView.as_view()),
    path("roles/assign-permission/", AssignPermissionToRoleView.as_view()),
    path("users/assign-role/", AssignRoleToUserView.as_view()),
]
