from django.shortcuts import get_object_or_404

from rest_framework.generics import (
    CreateAPIView,
    ListAPIView,
    RetrieveAPIView,
    UpdateAPIView,
)
from rest_framework.response import Response
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend

from drf_spectacular.utils import extend_schema

from .models import ServiceRequest
from .reports import get_requests_by_status, get_overdue_requests_count, get_completed_requests_by_executor, \
    get_executor_overdue_requests
from .serializers import (
    ServiceRequestSerializer,
    RequestStatusUpdateSerializer,
    RequestByStatusReportSerializer,
    OverdueRequestsCountReportSerializer,
    CompletedRequestsByExecutorReportSerializer,
    ExecutorOverdueRequestsReportSerializer,
)
from .services import update_request_status
from .filters import ServiceRequestFilter


@extend_schema(
    tags=["Заявки"],
    summary="Создание заявки",
    description="Создание новой заявки в системе",
)
class ServiceRequestCreateAPIView(CreateAPIView):
    """
    API для созданию новой заявки
    """

    serializer_class = ServiceRequestSerializer


@extend_schema(
    tags=["Заявки"],
    summary="Список заявок",
    description="Получение списка всех заявок",
)
class ServiceRequestListAPIView(ListAPIView):
    """
    API для получения списка заявок
    Поддерживает фильтрацию по статусу, исполнителю, подразделению, просроченным заявкам
    """

    serializer_class = ServiceRequestSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = ServiceRequestFilter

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
    """
    API для получения списка заявок
    Поддерживает фильтрацию по статусу, исполнителю, подразделению, просроченным заявкам
    """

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
    """
    API для обновления данных заявки.
    Изменение номера и автора заявки запрещено, для выполненных заявок запрещена смена исполнителя
    """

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
    """
    API для изменения статуса заявки
    """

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


@extend_schema(
    tags=["Отчеты"],
    summary="Кол-во заявок по статусу",
    description="Возвращает кол-во заявок по каждому статусу",
    responses=RequestByStatusReportSerializer,
)
class RequestByStatusReportAPIView(APIView):
    """
    Возвращает количество заявок в каждом статусе
    """

    def get(self, request):
        report = get_requests_by_status()

        serializer = RequestByStatusReportSerializer(
            report,
            many=True
        )

        return Response(serializer.data)


@extend_schema(
    tags=["Отчеты"],
    summary="Кол-во просроченных заявок",
    description="Возвращает кол-во просроченных заявок",
    responses=OverdueRequestsCountReportSerializer,
)
class OverdueRequestsCountReportAPIView(APIView):
    """
    Возвращает количество просроченных заявок
    """

    def get(self, request):
        report = {"overdue_count": get_overdue_requests_count()}

        serializer = OverdueRequestsCountReportSerializer(report)

        return Response(serializer.data)


@extend_schema(
    tags=["Отчеты"],
    summary="Кол-во выполненных заявок по исполнителям",
    description="Возвращает кол-во выполненных заявок по исполнителям",
    responses=CompletedRequestsByExecutorReportSerializer,
)
class CompletedRequestsByExecutorReportAPIView(APIView):
    """
    Возвращает количество выполненных заявок для каждого исполнителя
    """

    def get(self, request):
        report = get_completed_requests_by_executor()

        serializer = CompletedRequestsByExecutorReportSerializer(
            report,
            many=True
        )

        return Response(serializer.data)


@extend_schema(
    tags=["Отчеты"],
    summary="Просроченные заявки исполнителя в статусе «В работе»",
    description="Возвращает просроченные заявки исполнителя, находящиеся в статусе «В работе».",
    responses=ExecutorOverdueRequestsReportSerializer(many=True),
)
class ExecutorOverdueRequestsReportAPIView(APIView):
    """
    Возвращает просроченные заявки конкретного исполнителя в статусе IN_PROGRESS
    """

    def get(self, request, executor_id):
        report = get_executor_overdue_requests(executor_id)

        serializer = ExecutorOverdueRequestsReportSerializer(
            report,
            many=True,
        )

        return Response(serializer.data)