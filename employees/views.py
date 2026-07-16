from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)

from drf_spectacular.utils import extend_schema

from .models import Department, Employee
from .serializers import (
    DepartmentSerializer,
    EmployeeSerializer,
)


@extend_schema(
    tags=["Отделы"],
    summary="Список и создание отделов",
)
class DepartmentListCreateAPIView(ListCreateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


@extend_schema(
    tags=["Отделы"],
    summary="Управление отделом",
)
class DepartmentDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


@extend_schema(
    tags=["Сотрудники"],
    summary="Список и создание сотрудников",
)
class EmployeeListCreateAPIView(ListCreateAPIView):
    queryset = Employee.objects.select_related("department")
    serializer_class = EmployeeSerializer


@extend_schema(
    tags=["Сотрудники"],
    summary="Управление сотрудником",
)
class EmployeeDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.select_related("department")
    serializer_class = EmployeeSerializer