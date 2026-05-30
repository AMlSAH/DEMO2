from django.contrib import admin
from core.models import User, Pay_type, Bid_type, Bid

def register_model(x):
    a = admin.site.register(x)
    return a

# Register your models here.
register_model(User)
register_model(Pay_type)
register_model(Bid_type)
register_model(Bid)