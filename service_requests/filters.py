import django_filters
from django.utils import timezone

from .models import ServiceRequest, RequestStatus


class ServiceRequestFilter(django_filters.FilterSet):
    """
    Фильтрация списка заявок.
    Поддерживаемые фильтры по статусу, исполнителю, подразделениям, просроченным заявкам
    """

    overdue = django_filters.BooleanFilter(method="filter_overdue")
    department = django_filters.NumberFilter(field_name="executor__department_id")

    class Meta:
        model = ServiceRequest
        fields = [
            "status",
            "executor",
            "department",
            "overdue",
        ]

    def filter_overdue(self, queryset, name, value):
        """
        Возвращает только просроченные заявки.
        """

        if value:
            return queryset.filter(
                deadline__lt=timezone.now()
            ).exclude(
                status=RequestStatus.DONE
            )

        return queryset