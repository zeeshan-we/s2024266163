from django.db import models


class TimelineEntry(models.Model):
    """Shared fields for education and work history entries."""

    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    is_current = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        abstract = True
        ordering = ["order", "-start_date"]

    @property
    def date_range(self):
        start = self.start_date.strftime("%b %Y")
        if self.is_current:
            return f"{start} — Present"
        if self.end_date:
            return f"{start} — {self.end_date.strftime('%b %Y')}"
        return f"{start} —"
