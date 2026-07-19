from rest_framework import serializers

from .models import ServiceRequest, RequestStatus


class ServiceRequestSerializer(serializers.ModelSerializer):
    """
    Сериализатор для отображения и обновления заявок.
    Используется для получения данных заявки, создания заявки, обновления разрешённых полей заявки.
    """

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
        """
        Проверяет бизнес-правила при обновлении заявки.
        Запрещает изменение номера, автора, и исполнителя заявки
        """

        if not self.instance:
            return attrs

        instance = self.instance

        new_author = attrs.get("author", instance.author)
        new_executor = attrs.get("executor", instance.executor)
        new_number = attrs.get("number", instance.number)

        if new_number != instance.number:
            raise serializers.ValidationError(
                {"number": "Нельзя изменить номер заявки"}
            )

        if new_author != instance.author:
            raise serializers.ValidationError(
                {"author": "Нельзя изменить автора заявки"}
            )

        if (
                instance.status == RequestStatus.DONE
                and new_executor != instance.executor
        ):
            raise serializers.ValidationError(
                {"executor": "Нельзя изменить исполнителя выполненной заявки"}
            )

        return attrs


class RequestStatusUpdateSerializer(serializers.Serializer):
    """
    Сериализатор для изменения статуса заявки
    """

    status = serializers.ChoiceField(choices=RequestStatus.choices)


class RequestByStatusReportSerializer(serializers.Serializer):
    """
    Сериализатор отчёта по количеству заявок в разрезе статусов
    """

    status = serializers.ChoiceField(choices=RequestStatus.choices)
    status_count = serializers.IntegerField()


class OverdueRequestsCountReportSerializer(serializers.Serializer):
    """
    Сериализатор отчёта по количеству просроченных заявок
    """

    overdue_count = serializers.IntegerField()


class CompletedRequestsByExecutorReportSerializer(serializers.Serializer):
    """
    Сериализатор отчёта по количеству выполненных заявок исполнителями
    """

    executor_id = serializers.IntegerField()
    executor_name = serializers.CharField()
    completed_count = serializers.IntegerField()


class ExecutorOverdueRequestsReportSerializer(serializers.Serializer):
    """
    Сериализатор отчёта по просроченным заявкам исполнителя
    """

    request_id = serializers.IntegerField()
    request_description = serializers.CharField()
    deadline = serializers.DateTimeField()