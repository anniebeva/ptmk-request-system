from django.shortcuts import get_object_or_404

from rest_framework.generics import (
    CreateAPIView,
    ListAPIView,
    RetrieveAPIView,
    UpdateAPIView,
)
from rest_framework.response import Response
from rest_framework.views import APIView

from drf_spectacular.utils import extend_schema

from .models import ServiceRequest
from .serializers import (
    ServiceRequestSerializer,
    RequestStatusUpdateSerializer,
)
from .services import update_request_status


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
                "executor"
            )
        )


@extend_schema(
    tags=["Заявки"],
    summary="Обновление заявки",
    description="Изменение данных заявки",
)
class ServiceRequestUpdateAPIView(UpdateAPIView):
    queryset = ServiceRequest.objects.all()
    serializer_class = ServiceRequestSerializer


@extend_schema(
    tags=["Заявки"],
    summary="Изменение статуса заявки",
    description="Изменяет статус существующей заявки",
    request=RequestStatusUpdateSerializer,
    responses=ServiceRequestSerializer,
)
class ServiceRequestStatusUpdateAPIView(APIView):

    def patch(self, request, pk):
        service_request = get_object_or_404(
            ServiceRequest,
            pk=pk,
        )

        serializer = RequestStatusUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        update_request_status(
            service_request,
            serializer.validated_data["status"]
        )

        return Response(
            ServiceRequestSerializer(
                service_request,
            ).data
        )
