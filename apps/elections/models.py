from django.db import models

# Create your models here.
class Election(models.Model):
    title = models.CharField(max_length=200)
    is_active = models.BooleanField(default=False)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    
    def __str__(self):
        return self.title
class Candidate(models.Model):
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='candidates/')
    election = models.ForeignKey(Election, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name
    