from django.db import models

# Create your models here.
class News(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.TextField()
    published_date = models.DateField()

    def __str__(self):
        return self.title