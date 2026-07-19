from django.db import models


class Department(models.Model):
    """
    Модель подразделения компании
    """

    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Название подразделения"
    )

    class Meta:
        verbose_name = "Подразделение"
        verbose_name_plural = "Подразделения"

    def __str__(self):
        return self.name


class Employee(models.Model):
    """
    Модель сотрудника компании
    """

    full_name = models.CharField(
        max_length=255,
        verbose_name="ФИО"
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="employees",
        verbose_name="Подразделение"
    )

    position = models.CharField(
        max_length=100,
        verbose_name="Должность"
    )

    class Meta:
        verbose_name = "Сотрудник"
        verbose_name_plural = "Сотрудники"

    def __str__(self):
        return self.full_name