from django.urls import path

from .views import (
    DepartmentListCreateAPIView,
    DepartmentDetailAPIView,
    EmployeeListCreateAPIView,
    EmployeeDetailAPIView,
)

urlpatterns = [
    path(
        "departments/",
        DepartmentListCreateAPIView.as_view(),
        name="department-list-create",
    ),
    path(
        "departments/<int:pk>/",
        DepartmentDetailAPIView.as_view(),
        name="department-detail",
    ),
    path(
        "employees/",
        EmployeeListCreateAPIView.as_view(),
        name="employee-list-create",
    ),
    path(
        "employees/<int:pk>/",
        EmployeeDetailAPIView.as_view(),
        name="employee-detail",
    ),
]
