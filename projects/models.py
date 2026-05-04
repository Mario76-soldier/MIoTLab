from django.db import models

# Create your models here.
class Project(models.Model):
    id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    description = models.TextField()
    link = models.URLField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name
