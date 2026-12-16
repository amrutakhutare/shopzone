from django.contrib import admin
from .models import Category, Product

# Register your models here.
# for category 
admin.site.register(Category)

# for product
admin.site.register(Product)
