import random

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from faker import Faker

from employees.models import Department, Employee
from service_requests.models import ServiceRequest, RequestStatus


class Command(BaseCommand):
    help = "Generate test data"

    def handle(self, *args, **options):
        fake = Faker()

        self.create_departments()
        self.create_employees(fake)
        self.create_requests(fake)

        self.stdout.write(
            self.style.SUCCESS(
                "Test data generated successfully"
            )
        )

    @transaction.atomic
    def create_departments(self):
        if Department.objects.exists():
            self.stdout.write(
                "Departments already exist"
            )
            return

        department_names = [
            "IT",
            "Support",
            "Finance",
            "HR",
            "Sales",
            "Security",
            "Marketing",
            "Analytics",
            "Development",
            "Administration",
        ]

        departments = []

        for name in department_names:
            departments.append(
                Department(
                    name=name,
                )
            )

        Department.objects.bulk_create(
            departments,
            batch_size=100,
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"{len(departments)} departments created"
            )
        )

    @transaction.atomic
    def create_employees(self, fake):
        if Employee.objects.exists():
            self.stdout.write(
                "Employees already exist"
            )
            return

        departments = list(
            Department.objects.all()
        )

        positions = [
            "Backend Developer",
            "Frontend Developer",
            "QA Engineer",
            "DevOps Engineer",
            "Project Manager",
            "Business Analyst",
            "Support Specialist",
            "System Administrator",
        ]

        employees = []

        for _ in range(1000):
            employees.append(
                Employee(
                    full_name=fake.name(),
                    department=random.choice(
                        departments
                    ),
                    position=random.choice(positions),
                )
            )

        Employee.objects.bulk_create(
            employees,
            batch_size=500,
        )

        self.stdout.write(
            self.style.SUCCESS(
                "1000 employees created"
            )
        )

    @transaction.atomic
    def create_requests(self, fake):
        if ServiceRequest.objects.exists():
            self.stdout.write("Requests already exist")
            return

        employees = list(Employee.objects.all())

        requests = []

        total_requests = 1_000_000
        batch_size = 5000

        statuses = [
            RequestStatus.NEW,
            RequestStatus.IN_PROGRESS,
            RequestStatus.DONE,
        ]

        for i in range(1, total_requests + 1):
            status = random.choices(statuses, weights=[40, 35, 25], k=1)[0]

            if status == RequestStatus.IN_PROGRESS:
                deadline = fake.date_time_between(
                    start_date="-30d",
                    end_date="+10d",
                    tzinfo=timezone.get_current_timezone(),
                )
            else:
                deadline = fake.date_time_between(
                    start_date="-30d",
                    end_date="+30d",
                    tzinfo=timezone.get_current_timezone(),
                )

            requests.append(
                ServiceRequest(
                    number=f"REQ-{i:07}",
                    description=fake.text(max_nb_chars=100),
                    status=status,
                    deadline=deadline,
                    author=random.choice(employees),
                    executor=random.choice(employees),
                )
            )

            if len(requests) >= batch_size:
                ServiceRequest.objects.bulk_create(
                    requests,
                    batch_size=batch_size,
                )

                requests = []

                self.stdout.write(f"{i} requests created")

        if requests:
            ServiceRequest.objects.bulk_create(
                requests,
                batch_size=batch_size,
            )

        self.stdout.write(
            self.style.SUCCESS(f"{total_requests} requests created"))
