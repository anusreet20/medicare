from django.db import models

# Create your models here.
class Blood(models.Model):
    blood_group = models.CharField(max_length=10)
    name = models.CharField(max_length=45)
    age = models.IntegerField()
    address = models.CharField(max_length=50)
    contact = models.CharField(max_length=15)

    class Meta:
        managed = False
        db_table = 'blood'
