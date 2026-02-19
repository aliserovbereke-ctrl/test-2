from django.db import models

class SiteInfo(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название сайта")
    description = models.TextField(verbose_name="Описание")
    logo = models.ImageField(upload_to='logo/', verbose_name="Логотип")
    phone_number = models.CharField(max_length=50, verbose_name="Номер телефона")
    email = models.EmailField(verbose_name="Электронная почта")
    address = models.CharField(max_length=255, verbose_name="Адрес")

    class Meta:
        verbose_name = "Информация о сайте"
        verbose_name_plural = "Информация о сайте"

    def __str__(self):
        return self.title
