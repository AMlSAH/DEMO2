from django.db.models import Model, CharField, ForeignKey, DateField, SET_NULL
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    first_name = CharField(max_length=250)
    phone = CharField(max_length=15)

class Pay_type(Model):
    caption = CharField(max_length=250, unique=True)

class Bid_type(Model):
    caption = CharField(max_length=250, unique=True)

class Bid(Model):
    course_name = CharField(max_length=250)
    
    user = ForeignKey(User, on_delete=SET_NULL, null=True)
    pay_type = ForeignKey(Pay_type, on_delete=SET_NULL, null=True)
    bid_type = ForeignKey(Bid_type, on_delete=SET_NULL, null=True)
    
    start_date = DateField()
