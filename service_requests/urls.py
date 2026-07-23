from django.urls import path

from .views import (
    ServiceRequestCreateAPIView,
    ServiceRequestListAPIView,
    ServiceRequestDetailAPIView,
    ServiceRequestStatusUpdateAPIView,
    ServiceRequestUpdateAPIView,
    RequestByStatusReportAPIView,
    OverdueRequestsCountReportAPIView,
    CompletedRequestsByExecutorReportAPIView,
    ExecutorOverdueRequestsReportAPIView,
)

urlpatterns = [
    path("", ServiceRequestCreateAPIView.as_view(), name="request-create"),
    path("list/", ServiceRequestListAPIView.as_view(), name="request-list"),
    path("<int:pk>/", ServiceRequestDetailAPIView.as_view(), name="request-detail"),
    path(
        "<int:pk>/update/", ServiceRequestUpdateAPIView.as_view(), name="request-update"
    ),
    path(
        "<int:pk>/update-status/",
        ServiceRequestStatusUpdateAPIView.as_view(),
        name="request-status-update",
    ),
    path(
        "reports/statuses/",
        RequestByStatusReportAPIView.as_view(),
        name="report-statuses",
    ),
    path(
        "reports/overdue-count/",
        OverdueRequestsCountReportAPIView.as_view(),
        name="report-overdue-count",
    ),
    path(
        "reports/completed-by-executors/",
        CompletedRequestsByExecutorReportAPIView.as_view(),
        name="report-completed-by-executors",
    ),
    path(
        "reports/executors/<int:executor_id>/overdue/",
        ExecutorOverdueRequestsReportAPIView.as_view(),
        name="report-overdue-by-executor",
    ),
]
