# main/management/commands/seed_data.py

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from main.models import Region, Category, Attraction, Route, Review, RouteAttraction
from users.models import Role # Убедитесь, что модель Role находится в users.models

# Получаем вашу кастомную модель пользователя
CustomUser = get_user_model()

class Command(BaseCommand):
    help = 'Заполняет базу данных начальными данными (seed data)'

    def handle(self, *args, **options):
        # 1. Очистка старых данных (чтобы скрипт можно было запускать повторно)
        self.stdout.write('Очистка старых данных...')
        # Удаляем в порядке, обратном созданию (из-за зависимостей)
        RouteAttraction.objects.all().delete()
        Route.objects.all().delete()
        Review.objects.all().delete()
        Attraction.objects.all().delete()
        Category.objects.all().delete()
        Region.objects.all().delete()
        CustomUser.objects.filter(is_superuser=False).delete() # Оставляем суперпользователей
        Role.objects.all().delete()

        self.stdout.write('Создание новых данных...')

        # 2. Создание Ролей
        role_admin, _ = Role.objects.get_or_create(role_name="Admin")
        role_user, _ = Role.objects.get_or_create(role_name="User")
        role_moderator, _ = Role.objects.get_or_create(role_name="Moderator")
        role_guide, _ = Role.objects.get_or_create(role_name="TourGuide")
        Role.objects.get_or_create(role_name="Guest")

        # 3. Создание Пользователей
        # Мы используем create_user, чтобы пароли правильно хэшировались
        user_n, _ = CustomUser.objects.get_or_create(
            username="nurasyl", 
            email="nurasyl@example.com", 
            defaults={'password': 'hash123', 'role': role_admin}
        )
        if not user_n.password: user_n.set_password('hash123'); user_n.save()
            
        user_a, _ = CustomUser.objects.get_or_create(
            username="aliya", 
            email="aliya@example.com", 
            defaults={'password': 'pass456', 'role': role_user}
        )
        if not user_a.password: user_a.set_password('pass456'); user_a.save()

        user_ask, _ = CustomUser.objects.get_or_create(
            username="askar", 
            email="askar@example.com", 
            defaults={'password': 'qwerty', 'role': role_user}
        )
        if not user_ask.password: user_ask.set_password('qwerty'); user_ask.save()

        user_d, _ = CustomUser.objects.get_or_create(
            username="diana", 
            email="diana@example.com", 
            defaults={'password': 'admin789', 'role': role_moderator}
        )
        if not user_d.password: user_d.set_password('admin789'); user_d.save()

        user_t, _ = CustomUser.objects.get_or_create(
            username="temir", 
            email="temir@example.com", 
            defaults={'password': 'tourguide', 'role': role_guide}
        )
        if not user_t.password: user_t.set_password('tourguide'); user_t.save()


        # 4. Создание Регионов
        reg_almaty, _ = Region.objects.get_or_create(region_name="Almaty Region", description="Famous for mountains and lakes.")
        reg_astana, _ = Region.objects.get_or_create(region_name="Astana City", description="Capital of Kazakhstan.")
        reg_mangy, _ = Region.objects.get_or_create(region_name="Mangystau Region", description="Deserts and Caspian Sea coast.")
        Region.objects.get_or_create(region_name="East Kazakhstan", description="Altai mountains area.")
        Region.objects.get_or_create(region_name="Turkestan Region", description="Rich cultural heritage.")

        # 5. Создание Категорий
        cat_nature, _ = Category.objects.get_or_create(category_name="Nature")
        cat_culture, _ = Category.objects.get_or_create(category_name="Culture")
        Category.objects.get_or_create(category_name="History")
        cat_adventure, _ = Category.objects.get_or_create(category_name="Adventure")
        cat_relax, _ = Category.objects.get_or_create(category_name="Relaxation")

        # 6. Создание Достопримечательностей
        attr_charyn, _ = Attraction.objects.get_or_create(
            name="Charyn Canyon", 
            description="Beautiful canyon near Almaty.", 
            longitude=78.555, latitude=43.354, 
            region=reg_almaty, category=cat_nature
        )
        attr_medeu, _ = Attraction.objects.get_or_create(
            name="Medeu", 
            description="High-altitude skating rink.", 
            longitude=77.066, latitude=43.157, 
            region=reg_almaty, category=cat_adventure
        )
        attr_baiterek, _ = Attraction.objects.get_or_create(
            name="Baiterek Tower", 
            description="Symbol of Astana city.", 
            longitude=71.438, latitude=51.128, 
            region=reg_astana, category=cat_culture
        )
        attr_khan, _ = Attraction.objects.get_or_create(
            name="Khan Shatyr", 
            description="Modern shopping and entertainment center.", 
            longitude=71.403, latitude=51.132, 
            region=reg_astana, category=cat_relax
        )
        attr_ustyurt, _ = Attraction.objects.get_or_create(
            name="Ustyurt Plateau", 
            description="Desert plateau near the Caspian Sea.", 
            longitude=54.999, latitude=44.123, 
            region=reg_mangy, category=cat_nature
        )

        # 7. Создание Отзывов
        Review.objects.get_or_create(rating=4.8, comment="Amazing view!", user=user_n, attraction=attr_charyn)
        Review.objects.get_or_create(rating=5.0, comment="Loved skating!", user=user_a, attraction=attr_medeu)
        Review.objects.get_or_create(rating=4.5, comment="Great symbol of the city.", user=user_ask, attraction=attr_baiterek)
        Review.objects.get_or_create(rating=4.2, comment="Nice place to relax.", user=user_d, attraction=attr_khan)
        Review.objects.get_or_create(rating=4.9, comment="Desert beauty!", user=user_t, attraction=attr_ustyurt)

        # 8. Создание Маршрутов
        route_almaty, _ = Route.objects.get_or_create(route_name="Almaty Adventure", description="Trip to Charyn and Medeu.")
        route_astana, _ = Route.objects.get_or_create(route_name="Capital Tour", description="Explore Astana’s landmarks.")
        route_mangy, _ = Route.objects.get_or_create(route_name="Desert Escape", description="Journey across Mangystau desert.")
        Route.objects.get_or_create(route_name="Cultural Heritage", description="Visit Turkestan and historical sites.")
        Route.objects.get_or_create(route_name="Mountain Explorer", description="Discover Altai and Kolsai lakes.")

        # 9. Связывание Маршрутов и Достопримечательностей (Промежуточная таблица)
        RouteAttraction.objects.get_or_create(route=route_almaty, attraction=attr_charyn, sequence_order=1)
        RouteAttraction.objects.get_or_create(route=route_almaty, attraction=attr_medeu, sequence_order=2)
        
        RouteAttraction.objects.get_or_create(route=route_astana, attraction=attr_baiterek, sequence_order=1)
        RouteAttraction.objects.get_or_create(route=route_astana, attraction=attr_khan, sequence_order=2)
        
        RouteAttraction.objects.get_or_create(route=route_mangy, attraction=attr_ustyurt, sequence_order=1)

        self.stdout.write(self.style.SUCCESS('🎉 База данных успешно заполнена!'))