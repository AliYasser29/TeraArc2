from django.db import models

# Create your models here.

class Training(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    image = models.ImageField(upload_to='trainings/images/', blank=True, null=True)
    file = models.FileField(upload_to='trainings/files/', blank=True, null=True)
    link = models.URLField(blank=True, null=True, help_text='Optional: Add a link for the training card button.')
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, help_text='Price in L.E.')
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.title
