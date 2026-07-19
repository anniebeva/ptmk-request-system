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
    """
    API для получения списка подразделений и создания нового подразделения
    """

    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


@extend_schema(
    tags=["Отделы"],
    summary="Управление отделом",
)
class DepartmentDetailAPIView(RetrieveUpdateDestroyAPIView):
    """
    API для получения, изменения и удаления подразделения
    """

    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


@extend_schema(
    tags=["Сотрудники"],
    summary="Список и создание сотрудников",
)
class EmployeeListCreateAPIView(ListCreateAPIView):
    """
    API для получения списка и создания нового сотрудника
    """

    queryset = Employee.objects.select_related("department")
    serializer_class = EmployeeSerializer


@extend_schema(
    tags=["Сотрудники"],
    summary="Управление сотрудником",
)
class EmployeeDetailAPIView(RetrieveUpdateDestroyAPIView):
    """
    API для получения, изменения и удаления сотрудника.
    """

    queryset = Employee.objects.select_related("department")
    serializer_class = EmployeeSerializer