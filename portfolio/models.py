from django.db import models


class Work(models.Model):
    title = models.CharField('Название работы', max_length=120)
    category = models.CharField('Категория', max_length=120, blank=True)
    description = models.TextField('Описание', blank=True)
    image = models.ImageField('Изображение', upload_to='works/', blank=True, null=True)
    created_at = models.DateTimeField('Создано', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Работа'
        verbose_name_plural = 'Работы'

    def __str__(self) -> str:
        return self.title


class Project(models.Model):
    title = models.CharField('Название проекта', max_length=120)
    stack = models.CharField('Технологии', max_length=255, blank=True)
    description = models.TextField('Описание', blank=True)
    link = models.URLField('Ссылка', blank=True)
    created_at = models.DateTimeField('Создано', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Проект'
        verbose_name_plural = 'Проекты'

    def __str__(self) -> str:
        return self.title
