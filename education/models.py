from django.db import models

from portfolio_core.models import TimelineEntry


class Education(TimelineEntry):
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=200, blank=True)
    grade = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)

    class Meta(TimelineEntry.Meta):
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.degree} — {self.institution}"
