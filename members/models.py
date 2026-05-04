from django.db import models

# Create your models here.
class Member(models.Model):
    name = models.CharField(max_length=100)
    en_name = models.CharField(max_length=100)
    email = models.EmailField(primary_key=True)
    profile_image = models.ImageField(upload_to='members/', blank=True, null=True)
    history = models.JSONField(default=list, blank=True)
    personal_website = models.JSONField(default=list, blank=True)
    research_interests = models.JSONField(default=list, blank=True)
    projects = models.JSONField(default=list, blank=True)
    awards = models.JSONField(default=list, blank=True)
    role = models.CharField(max_length=50, default='Member')

    def __str__(self):
        return self.name
