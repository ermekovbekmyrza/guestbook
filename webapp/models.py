from django.db import models

STATUS_CHOICES = [
    ('active', 'Активно'),
    ('blocked', 'Заблокировано'),
]


class Entry(models.Model):
    author_name = models.CharField(max_length=100, verbose_name="Имя автора")
    author_email = models.EmailField(verbose_name="Почта автора")
    text = models.TextField(verbose_name="Текст записи")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Время создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Время редактирования")
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='active',
        verbose_name="Статус"
    )


    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.author_name} ({self.author_email})"
    