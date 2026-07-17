from datetime import timedelta

from django.urls import reverse
from django.utils import timezone

from rest_framework.test import APITestCase

from employees.models import Employee, Department
from .models import ServiceRequest, RequestStatus


class ServiceRequestAPITestCase(APITestCase):
    """
    Тесты API заявок: получение списка, создание, обновление, проверка бизнес-правил, отчеты.
    """

    def setUp(self):
        """
        Создает тестовые данные перед каждым тестом.
        """
        self.department = Department.objects.create(
            name="IT",
        )

        self.author = Employee.objects.create(
            full_name="Ivan Ivanov",
            position="Developer",
            department=self.department,
        )

        self.executor = Employee.objects.create(
            full_name="Petr Petrov",
            position="Tester",
            department=self.department,
        )

        self.request = ServiceRequest.objects.create(
            number="REQ-001",
            author=self.author,
            executor=self.executor,
            description="Test request",
            deadline=timezone.now() + timedelta(days=1),
            status=RequestStatus.NEW,
        )

    def test_request_list(self):
        """
        Проверяет успешное получение списка заявок.
        Ожидает статус 200 и наличие созданной заявки в ответе.
        """

        url = reverse("request-list")
        response = self.client.get(url)

        self.assertEqual(response.status_code,200)

        self.assertEqual(len(response.data),1)

    def test_create_request(self):
        """
        Проверяет создание новой заявки через API.
        Ожидает успешный ответ 201 и создание записи в базе.
        """

        url = reverse("request-create")

        data = {
            "number": "REQ-002",
            "author": self.author.id,
            "executor": self.executor.id,
            "description": "New request",
            "deadline": (timezone.now() + timedelta(days=2)),
            "status": RequestStatus.NEW,
        }

        response = self.client.post(url, data, format="json")

        self.assertEqual(response.status_code,201)

        self.assertEqual(ServiceRequest.objects.count(), 2)

    def test_create_request_status_is_new_by_default(self):
        """
        Проверяет, что новая заявка создается со статусом NEW независимо от входных данных.
        """

        url = reverse("request-create")

        data = {
            "number": "REQ-002",
            "description": "Test",
            "deadline": timezone.now() + timedelta(days=1),
            "author": self.author.id,
            "executor": self.executor.id,
            "status": RequestStatus.DONE,
        }

        response = self.client.post(
            url,
            data,
            format="json",
        )

        self.assertEqual(response.status_code, 201)

        request = ServiceRequest.objects.get(number="REQ-002")

        self.assertEqual(request.status,RequestStatus.NEW)

    def test_create_request_with_invalid_employee(self):
        """
        Проверяет невозможность создания заявки с несуществующим автором или исполнителем.
        """

        url = reverse("request-create")

        data = {
            "number": "REQ-002",
            "author": 999999,
            "executor": 999999,
            "description": "Invalid request",
            "deadline": timezone.now() + timedelta(days=1),
        }

        response = self.client.post(url, data, format="json")

        self.assertEqual(response.status_code, 400)

    def test_get_nonexistent_request(self):
        """
        Проверяет получение несуществующей заявки.
        """

        url = reverse("request-detail", kwargs={"pk": 999999})

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)

    def test_update_request(self):
        """
        Проверяет обновление существующей заявки.
        Ожидает успешное изменение данных через PATCH.
        """

        url = reverse(
            "request-update",
            kwargs={
                "pk": self.request.id,
            },
        )

        response = self.client.patch(
            url,
            {
                "description": "Updated description",
            },
            format="json"
        )

        self.assertEqual(response.status_code, 200)
        self.request.refresh_from_db()
        self.assertEqual(self.request.description, "Updated description")

    def test_cannot_update_request_number(self):
        """
        Проверяет, что номер заявки нельзя изменить.
        """

        url = reverse("request-update", kwargs={"pk": self.request.id})

        response = self.client.patch(
            url,
            {
                "number": "REQ-999",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("number",response.data)

    def test_update_nonexistent_request(self):
        """
        Проверяет обновление заявки, которой нет в базе.
        """

        url = reverse("request-update", kwargs={"pk": 999999})

        response = self.client.patch(
            url,
            {
                "description": "test",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 404)

    def test_requests_by_status_report(self):
        """
        Проверяет отчет по количеству заявок в разрезе статусов.
        """

        url = reverse("report-statuses")

        response = self.client.get(url)

        self.assertEqual(response.status_code,200)

        self.assertIn("status", response.data[0])

        self.assertIn( "status_count", response.data[0])

    def test_overdue_count_report(self):
        """
        Проверяет отчет с количеством просроченных заявок.
        """

        url = reverse("report-overdue-count")

        response = self.client.get(url)

        self.assertEqual(response.status_code,200)
        self.assertIn("overdue_count", response.data)

    def test_completed_requests_by_executor_report(self):
        """
        Проверяет отчет по количеству выполненных заявок для каждого исполнителя.
        """

        url = reverse("report-completed-by-executors")

        response = self.client.get(url)

        self.assertEqual(response.status_code,200)

    def test_overdue_report_invalid_executor(self):
        """
        Проверяет отчет для несуществующего исполнителя.
        """

        url = reverse(
            "report-overdue-by-executor",
            kwargs={
                "executor_id": 999999,
            },
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code,404)

    def test_filter_requests_by_status(self):
        """
        Проверяет фильтрацию заявок по статусу.
        """

        url = reverse("request-list")

        response = self.client.get(url, {"status": RequestStatus.IN_PROGRESS})

        self.assertEqual(response.status_code, 200)

        for request in response.data:
            self.assertEqual(
                request["status"],
                RequestStatus.IN_PROGRESS,
            )

    def test_filter_requests_by_executor(self):
        """
        Проверяет фильтрацию заявок по исполнителю.
        """

        url = reverse("request-list")

        response = self.client.get(url, {"executor": self.executor.id})

        self.assertEqual(response.status_code, 200)

        for request in response.data:
            self.assertEqual(
                request["executor"],
                self.executor.id,
            )

    def test_filter_requests_by_department(self):
        """
        Проверяет фильтрацию заявок по подразделению исполнителя.
        """

        url = reverse("request-list")

        response = self.client.get(url, {"department": self.department.id})

        self.assertEqual(response.status_code, 200)

        for request in response.data:
            executor = Employee.objects.get(id=request["executor"])

            self.assertEqual(executor.department.id,self.department.id)

    def test_filter_overdue_requests(self):
        """
        Проверяет фильтрацию просроченных заявок.
        """

        url = reverse("request-list")

        response = self.client.get(
            url,
            {
                "overdue": True,
            },
        )

        self.assertEqual(response.status_code, 200)

        now = timezone.now()

        for request in response.data:
            self.assertLess(request["deadline"], now)


