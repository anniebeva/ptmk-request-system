from django.db.models import Count, F

from .models import ServiceRequest, RequestStatus

from django.utils import timezone


def get_requests_by_status():
    return (
        ServiceRequest.objects
        .values("status")
        .annotate(status_count=Count("id"))
        .order_by("status")
    )


def get_overdue_requests_count():
    return (
        ServiceRequest.objects
        .filter(deadline__lt=timezone.now())
        .exclude(status="DONE")
        .count()
    )


def get_completed_requests_by_executor():
    return (
        ServiceRequest.objects
        .filter(status=RequestStatus.DONE)
        .values("executor_id")
        .annotate(
            executor_name=F("executor__full_name"),
            completed_count=Count("id"),
        )
        .order_by("-completed_count")
    )



def get_executor_overdue_requests(executor_id):
    return (
        ServiceRequest.objects
        .filter(
            executor_id=executor_id,
            status=RequestStatus.IN_PROGRESS,
            deadline__lt=timezone.now(),
        )
        .values("executor_id")
        .annotate(
            executor_name=F("executor__full_name"),
            request_id=F("id"),
            request_description=F("description"),
            deadline=F("deadline"),
        )
        .order_by("deadline")
    )