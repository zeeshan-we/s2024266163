from django.db import models

from portfolio_core.models import TimelineEntry


class Experience(TimelineEntry):
    company = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    location = models.CharField(max_length=150, blank=True)
    description = models.TextField(blank=True)

    class Meta(TimelineEntry.Meta):
        verbose_name_plural = "Experience"

    def __str__(self):
        return f"{self.title} at {self.company}"
