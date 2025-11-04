from django.contrib import admin
from .models import Region, Category, Attraction, Route, Review, RouteAttraction

# Register your models here.
admin.site.register(Region)
admin.site.register(Category)
admin.site.register(Attraction)
admin.site.register(Route)
admin.site.register(Review)
admin.site.register(RouteAttraction)