# Импорт для работы с админкой Django
from django.contrib import admin
from .models import Developer, Genre, Game, Review

# Админка для разработчиков
@admin.register(Developer)
class DeveloperAdmin(admin.ModelAdmin):
    # Поля, отображаемые в списке
    list_display = (
                    'name',
                    'email',
                    'founded_date'
                )
    # Поля для поиска
    search_fields = ('name', 'email')

# Админка для жанров
@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

# Админка для игр
@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = (
                    'title',
                    'developer',
                    'genre',
                    'price',
                    'in_stock'
                )
    # Фильтры в админке
    list_filter = ('genre', 'in_stock')
    search_fields = ('title', 'developer__name')

# Админка для отзывов
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
                    'game',
                    'reviewer_name',
                    'rating',
                    'created_at'
                )
    list_filter = ('rating', 'created_at')
    search_fields = ('reviewer_name', 'game__title')


# Register your models here.