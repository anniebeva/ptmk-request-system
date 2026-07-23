from rest_framework import serializers

from .models import Department, Employee


class DepartmentSerializer(serializers.ModelSerializer):
    """
    Сериализатор для создания и отображения подразделений
    """

    class Meta:
        model = Department
        fields = ("id", "name")


class EmployeeSerializer(serializers.ModelSerializer):
    """
    Сериализатор для создания и отображения сотрудников
    """

    department_name = serializers.CharField(
        source="department.name",
        read_only=True,
    )

    class Meta:
        model = Employee
        fields = (
            "id",
            "full_name",
            "department",
            "department_name",
            "position",
        )
