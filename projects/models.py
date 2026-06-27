from django.core.validators import FileExtensionValidator
from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(
        upload_to="projects/",
        blank=True,
        null=True,
        validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])],
    )
    technologies = models.CharField(max_length=300, blank=True)
    live_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    start_date = models.DateField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "-start_date", "title"]

    def __str__(self):
        return self.title

    @property
    def technology_list(self):
        if not self.technologies:
            return []
        return [item.strip() for item in self.technologies.split(",") if item.strip()]
