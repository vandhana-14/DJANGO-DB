from django.contrib import admin
from .models import user, products

# Register your models here.
admin.site.register(user)
admin.site.register(products)