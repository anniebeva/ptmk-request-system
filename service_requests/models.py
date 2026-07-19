from django.db import models

from employees.models import Employee


class RequestStatus(models.TextChoices):
    """
    Модель статусов заявки
    Допустимые статусы: NEW, IN_PROGRESS, DONE
    """

    NEW = "NEW", "Новая"
    IN_PROGRESS = "IN_PROGRESS", "В работе"
    DONE = "DONE", "Выполнена"


class ServiceRequest(models.Model):
    """
    Модель заявки на выполнение работ
    Содержит информацию о заявителе, исполнителе, описании задачи, сроке выполнения и текущем статусе
    """

    number = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Номер заявки",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания",
    )

    author = models.ForeignKey(
        Employee,
        on_delete=models.PROTECT,
        related_name="created_requests",
        verbose_name="Автор заявки"
    )

    executor = models.ForeignKey(
        Employee,
        on_delete=models.PROTECT,
        related_name="assigned_requests",
        verbose_name="Исполнитель",
    )

    description = models.TextField(
        verbose_name="Описание",
    )

    deadline = models.DateTimeField(
        verbose_name="Срок выполнения",
    )

    status = models.CharField(
        max_length=20,
        choices=RequestStatus.choices,
        default=RequestStatus.NEW,
        verbose_name="Статус",
    )

    class Meta():
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"

    def __str__(self):
        return self.number
