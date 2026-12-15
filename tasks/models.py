from django.db import models
from django.conf import settings
from django.utils import timezone

class Category(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="categories"
    )
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Categories"
        constraints = [models.UniqueConstraint(fields=["user", "name"], name="unique_category_name_per_user")]

    def __str__(self):
        return self.name