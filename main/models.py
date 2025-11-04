from django.db import models
from users.models import CustomUser
# Create your models here.
# --- Пример модели для туристических регионов --- 
class Region(models.Model):
    region_name = models.CharField(max_length=255, null=False)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.region_name

# --- Пример модели для категорий туризма ---
class Category(models.Model):
    category_name = models.CharField(max_length=255, null=False, unique=True)
    

    def __str__(self):
        return self.category_name

class Attraction(models.Model):
    name = models.CharField(max_length=255, null=False)
    description = models.TextField(blank=True, null=True)
    longitude = models.FloatField(null=True, blank=True)
    latitude = models.FloatField(null=True, blank=True)

    region = models.ForeignKey(
        Region,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="attractions"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="attractions"
    )

    def __str__(self):
        return self.name

# --- Пример модели для маршрутов ---
class Route(models.Model):
    route_name = models.CharField(max_length=255, null=False)
    description = models.TextField(null=True, blank=True)

    attractions = models.ManyToManyField(
        Attraction,
        through='RouteAttraction',
        related_name='routes'
    )

    def __str__(self):
        return self.route_name

class Review(models.Model):
    rating = models.FloatField(blank=True, null=True)
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Связь с моделью пользователя
    user = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    # Связь с моделью достопримечательности
    attraction = models.ForeignKey(
        Attraction,
        on_delete=models.CASCADE,
        related_name="reviews"
    )

    def __str__(self):
        return f"Review by {self.user.username} for {self.attraction.name}"
    

class RouteAttraction(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    attraction = models.ForeignKey(Attraction, on_delete=models.CASCADE)
    sequence_order = models.IntegerField()

    class Meta:
        unique_together = ('route', 'attraction')
        ordering = ['sequence_order']

    def __str__(self):
        return f"{self.route.route_name} -> {self.attraction.name} (Order: {self.sequence_order})"