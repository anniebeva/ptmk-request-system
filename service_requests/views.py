from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView, UpdateAPIView

from drf_spectacular.utils import extend_schema

from .models import ServiceRequest
from .serializers import ServiceRequestSerializer


@extend_schema(
    tags=["Заявки"],
    summary="Создание заявки",
    description="Создание новой заявки в системе",
)
class ServiceRequestCreateAPIView(CreateAPIView):
    queryset = ServiceRequest.objects.all()
    serializer_class = ServiceRequestSerializer


@extend_schema(
    tags=["Заявки"],
    summary="Список заявок",
    description="Получение списка всех заявок",
)
class ServiceRequestListAPIView(ListAPIView):
    serializer_class = ServiceRequestSerializer

    def get_queryset(self):
        return (
            ServiceRequest.objects
            .select_related(
                "author",
                "executor",
            )
            .order_by("-created_at")
        )


@extend_schema(
    tags=["Заявки"],
    summary="Детали заявки",
    description="Получение информации о конкретной заявке",
)
class ServiceRequestDetailAPIView(RetrieveAPIView):
    serializer_class = ServiceRequestSerializer

    def get_queryset(self):
        return (
            ServiceRequest.objects
            .select_related(
                "author",
                "executor",
            )
        )


@extend_schema(
    tags=["Заявки"],
    summary="Изменение статуса заявки",
    description="Обновление статуса заявки",
)
class ServiceRequestStatusUpdateAPIView(UpdateAPIView):
    queryset = ServiceRequest.objects.all()
    serializer_class = ServiceRequestSerializer
