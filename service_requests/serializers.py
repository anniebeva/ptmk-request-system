from rest_framework import serializers

from .models import ServiceRequest


class ServiceRequestSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(
        source="author.full_name",
        read_only=True,
    )

    executor_name = serializers.CharField(
        source="executor.full_name",
        read_only=True,
    )

    class Meta:
        model = ServiceRequest
        fields = (
            "id",
            "number",
            "description",
            "status",
            "deadline",
            "author",
            "author_name",
            "executor",
            "executor_name",
            "created_at",
        )