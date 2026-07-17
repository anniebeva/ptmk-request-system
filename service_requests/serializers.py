from rest_framework import serializers

from .models import ServiceRequest, RequestStatus


class ServiceRequestSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(
        source="author.full_name",
        read_only=True,
    )

    executor_name = serializers.CharField(
        source="executor.full_name",
        read_only=True,
    )

    status = serializers.ChoiceField(
        choices=RequestStatus.choices,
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

    def validate(self, attrs):
        instance = self.instance

        if instance:
            new_author = attrs.get("author", instance.author)
            new_executor = attrs.get("executor", instance.executor)
            new_number = attrs.get("number", instance.number)

            if new_number != instance.number:
                raise serializers.ValidationError(
                    {"number": "Нельзя изменить номер заявки"}
                )

            if new_author != instance.author:
                raise serializers.ValidationError(
                    {"author": ("Нельзя изменить автора заявки")}
                )

            if (
                    instance.status == RequestStatus.DONE
                    and new_executor != instance.executor
            ):
                raise serializers.ValidationError(
                    {"executor": ("Нельзя изменить исполнителя выполненной заявки")}
                )

        return attrs


class RequestStatusUpdateSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=RequestStatus.choices)


class RequestByStatusReportSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=RequestStatus.choices)
    status_count = serializers.IntegerField()


class OverdueRequestsCountReportSerializer(serializers.Serializer):
    overdue_count = serializers.IntegerField()


class CompletedRequestsByExecutorReportSerializer(serializers.Serializer):
    executor_id = serializers.IntegerField()
    executor_name = serializers.CharField()
    completed_count = serializers.IntegerField()


class ExecutorOverdueRequestsReportSerializer(serializers.Serializer):
    request_id = serializers.IntegerField()
    request_description = serializers.CharField()
    deadline = serializers.DateTimeField()