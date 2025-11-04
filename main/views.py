# main/views.py
from django.shortcuts import render, get_object_or_404
from .models import Attraction, Review

# Create your views here.

def attraction_detail_view(request, attraction_id):
    attraction = get_object_or_404(
    Attraction.objects.select_related('region', 'category'),
    id=attraction_id
    )

    reviews_list = attraction.reviews.select_related('user').all()

    context = {
        'attraction': attraction,
        'reviews': reviews_list
    }
    return render(request, 'attraction_detail.html', context)