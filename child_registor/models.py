from django.db import models

# Create your models here.
class ChildRegister(models.Model):
    child_id = models.AutoField(primary_key=True)
    child_name = models.CharField(max_length=40)
    dob = models.DateField()
    age = models.IntegerField()
    gender = models.CharField(max_length=20)
    blood_group = models.CharField(max_length=50)
    weight = models.CharField(max_length=30)
    address = models.CharField(max_length=50)
    birth_certificate = models.CharField(max_length=500)
    parent_details = models.CharField(max_length=50)
    contact = models.CharField(max_length=10)

    class Meta:
        managed = False
        db_table = 'child_register'

