import time

from django.core.management.base import BaseCommand
from django.db import connection

from service_requests.reports import get_executor_overdue_requests


class Command(BaseCommand):
    help = "Measure report execution time"

    def handle(self, *args, **options):
        executor_id = 1412
        measurements = []

        for _ in range(5):
            start_time = time.perf_counter()

            result = list(get_executor_overdue_requests(executor_id))

            duration = time.perf_counter() - start_time
            measurements.append(duration)

        average_time = sum(measurements) / len(measurements)

        self.stdout.write(f"Requests found: {len(result)}")
        self.stdout.write(f"Measurements: {measurements}")
        self.stdout.write(f"Average execution time: {average_time:.6f} seconds")
        self.stdout.write(f"SQL query:{connection.queries[-1]['sql']}")
