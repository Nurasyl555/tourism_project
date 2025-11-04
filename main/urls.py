# main/urls.py
from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path(
        'attractions/<int:attraction_id>/',
        views.attraction_detail_view,
        name='attraction_detail'
    )
]