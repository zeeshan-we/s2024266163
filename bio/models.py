from django.core.validators import FileExtensionValidator
from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=150)
    title = models.CharField(max_length=200)
    headline = models.CharField(max_length=255, blank=True)
    summary = models.TextField()
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=150, blank=True)
    photo = models.ImageField(
        upload_to="bio/photos/",
        blank=True,
        null=True,
        validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])],
    )
    resume = models.FileField(
        upload_to="bio/resumes/",
        blank=True,
        null=True,
        validators=[FileExtensionValidator(["pdf"])],
    )
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self):
        return self.full_name

    @classmethod
    def get_active(cls):
        return cls.objects.filter(is_active=True).first()

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.is_active:
            Profile.objects.filter(is_active=True).exclude(pk=self.pk).update(is_active=False)

    @property
    def initial(self):
        return self.full_name[:1].upper() if self.full_name else "P"
