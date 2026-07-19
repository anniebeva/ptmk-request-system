from django.core.exceptions import ValidationError

from rest_framework.exceptions import ValidationError

from .models import ServiceRequest, RequestStatus


def update_request_status(request: ServiceRequest, new_status: str) -> ServiceRequest:
    """
    Изменяет статус заявки с проверкой допустимости перехода
    - Cтатус должен существовать в списке доступных статусов
    - Новую заявку нельзя сразу перевести в DONE
    - Статус выполненной заявки нельзя изменить
    """

    if new_status not in RequestStatus.values:
        raise ValidationError("Некорректный статус")

    if (request.status == RequestStatus.NEW and new_status == RequestStatus.DONE):
        raise ValidationError(
            "Нельзя перевести новую заявку сразу в выполненную"
        )

    if request.status == RequestStatus.DONE:
        raise ValidationError(
            "Нельзя изменить статус выполненной заявки"
        )

    request.status = new_status
    request.save(update_fields=["status"])

    return request