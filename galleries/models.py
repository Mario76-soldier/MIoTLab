from django.db import models

# Create your models here.
class Gallery(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.TextField()
    published_date = models.DateField(auto_created=True)

    def __str__(self):
        return self.title


class GalleryImage(models.Model):
    gallery = models.ForeignKey(Gallery, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='gallery/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.gallery.title} - Image"