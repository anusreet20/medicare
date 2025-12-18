from django.db import models

# Create your models here.
class Complient(models.Model):
    complient_id = models.AutoField(primary_key=True)
    user_id = models.IntegerField()
    complient = models.CharField(max_length=50)
    replay = models.CharField(max_length=50)
    date = models.DateField()
    time = models.TimeField()

    class Meta:
        managed = False
        db_table = 'complient'

