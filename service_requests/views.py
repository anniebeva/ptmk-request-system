from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView, UpdateAPIView


from .models import ServiceRequest
from .serializers import ServiceRequestSerializer


class ServiceRequestCreateAPIView(CreateAPIView):
    queryset = ServiceRequest.objects.all()
    serializer_class = ServiceRequestSerializer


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

class ServiceRequestStatusUpdateAPIView(UpdateAPIView):
    queryset = ServiceRequest.objects.all()
    serializer_class = ServiceRequestSerializer
