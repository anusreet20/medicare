from django.db import models

# Create your models here.
class Alert(models.Model):
    alert_id = models.AutoField(primary_key=True)
    user_id = models.IntegerField()
    alert = models.CharField(max_length=50)
    date = models.DateField()
    time = models.TimeField()

    class Meta:
        managed = False
        db_table = 'alert'

