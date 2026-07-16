from django.urls import path

from .views import (
    ServiceRequestCreateAPIView,
    ServiceRequestListAPIView,
    ServiceRequestDetailAPIView,
    ServiceRequestStatusUpdateAPIView,
    ServiceRequestUpdateAPIView,
)


urlpatterns = [
    path("", ServiceRequestCreateAPIView.as_view(), name="request-create"),
    path("list/", ServiceRequestListAPIView.as_view(), name="request-list"),
    path("<int:pk>/", ServiceRequestDetailAPIView.as_view(), name="request-detail"),
    path("<int:pk>/update/", ServiceRequestUpdateAPIView.as_view(), name="request-update"),
    path("<int:pk>/update-status/", ServiceRequestStatusUpdateAPIView.as_view(), name="request-status-update"),
]