from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)

from .models import Department, Employee
from .serializers import (
    DepartmentSerializer,
    EmployeeSerializer,
)


class DepartmentListCreateAPIView(ListCreateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class DepartmentDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class EmployeeListCreateAPIView(ListCreateAPIView):
    queryset = Employee.objects.select_related("department")
    serializer_class = EmployeeSerializer


class EmployeeDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.select_related("department")
    serializer_class = EmployeeSerializer