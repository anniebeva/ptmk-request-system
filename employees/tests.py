from rest_framework.test import APITestCase

from django.urls import reverse

from .models import Employee, Department


class EmployeeAPITestCase(APITestCase):
    """
    Тесты API сотрудников: получение сотрудников по подразделению, проверка несуществующего подразделения.
    """

    def setUp(self):
        """
        Создает тестовое подразделение и сотрудника.
        """

        self.department = Department.objects.create(
            name="IT",
        )

        self.employee = Employee.objects.create(
            full_name="Ivan Ivanov",
            position="Developer",
            department=self.department,
        )

    def test_create_employee(self):
        """
        Проверяет успешное создание сотрудника с существующим подразделением.
        """

        url = reverse("employee-list-create")

        data = {
            "full_name": "New Employee",
            "position": "Developer",
            "department": self.department.id,
        }

        response = self.client.post(
            url,
            data,
            format="json",
        )

        self.assertEqual(response.status_code, 201)

    def test_get_nonexistent_employee(self):
        """
        Проверяет получение несуществующего сотрудника.
        Ожидает ошибку 404.
        """

        url = reverse(
            "employee-detail",
            kwargs={"pk": 9999},
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)

    def test_get_nonexistent_department(self):
        """
        Проверяет получение несуществующего подразделения.
        Ожидает ошибку 404.
        """

        url = reverse(
            "department-detail",
            kwargs={"pk": 9999},
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)

    def test_create_employee_with_invalid_department(self):
        """
        Проверяет валидацию подразделения при создании сотрудника.
        Нельзя создать сотрудника с несуществующим department.
        """

        url = reverse("employee-list-create")

        data = {
            "full_name": "New Employee",
            "position": "Developer",
            "department": 9999,
        }

        response = self.client.post(
            url,
            data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)
