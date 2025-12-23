# Импорты Django для работы с моделями базы данных
from django.db import models  # Основной класс для моделей
from django.contrib.auth.hashers import make_password  # Функция хэширования паролей
from django.utils import timezone  # Работа с датами и временем

# Модель для покупателей игр
class BuyUser(models.Model):
    # Уникальное имя пользователя
    username = models.CharField(max_length=100, unique=True)
    # Хэшированный пароль
    password = models.CharField(max_length=255)
    # Уникальный email
    email = models.EmailField(unique=True)
    # Номер телефона
    phone = models.CharField(max_length=20)
    # Имя (необязательно)
    first_name = models.CharField(max_length=100, blank=True, null=True)
    # Фамилия (необязательно)
    last_name = models.CharField(max_length=100, blank=True, null=True)
    # Страна (необязательно)
    country = models.CharField(max_length=100, blank=True, null=True)
    # Город (необязательно)
    city = models.CharField(max_length=100, blank=True, null=True)
    # Дата рождения (необязательно)
    birth_date = models.DateField(blank=True, null=True)
    # Аватар пользователя (необязательно)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    # Дата регистрации (автоматически)
    registration_date = models.DateTimeField(default=timezone.now)

    # Строковое представление объекта
    def __str__(self):
        return self.username

# Модель для продавцов игр (аналогична BuyUser)
class SellUser(models.Model):
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    first_name = models.CharField(max_length=100, blank=True, null=True)
    last_name = models.CharField(max_length=100, blank=True, null=True)
    country = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    registration_date = models.DateTimeField(default=timezone.now)

    # Метод сохранения (пока пустой, но может быть расширен)
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

    def __str__(self):
        return self.username

# Модель для разработчиков игр
class Developer(models.Model):
    # Название разработчика
    name = models.CharField(max_length=100)
    # Email разработчика
    email = models.EmailField(unique=True)
    # Биография
    bio = models.TextField()
    # Дата основания
    founded_date = models.DateField()

    def __str__(self):
        return self.name

# Модель для жанров игр
class Genre(models.Model):
    # Название жанра (уникальное)
    name = models.CharField(max_length=50, unique=True)
    # Описание жанра
    description = models.TextField()

    def __str__(self):
        return self.name
# Модель для игр
class Game(models.Model):
    # Выбор платформ
    PLATFORM_CHOICES = [
        ('PC', 'PC'),
        ('PS', 'PlayStation'),
        ('XBOX', 'Xbox'),
        ('NINTENDO', 'Nintendo'),
    ]

    # Выбор типов игр
    GAME_TYPE_CHOICES = [
        ('shooter', 'Шутеры'),
        ('horror', 'Ужастики'),
        ('rpg', 'RPG'),
        ('strategy', 'Стратегии'),
        ('adventure', 'Приключения'),
        ('racing', 'Гонки'),
        ('sports', 'Спорт'),
        ('puzzle', 'Головоломки'),
    ]

    # Название игры
    title = models.CharField(max_length=200)
    # Связь с разработчиком (может быть null)
    developer = models.ForeignKey(
        Developer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='games'
    )
    # Связь с жанром (может быть null)
    genre = models.ForeignKey(
        Genre,
        on_delete=models.SET_NULL,
        null=True,
        related_name='games'
    )
    # Дата релиза
    release_date = models.DateField()
    # Цена игры
    price = models.DecimalField(max_digits=8, decimal_places=2)
    # Скидочная цена (необязательно)
    discount_price = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
    # В наличии ли игра
    in_stock = models.BooleanField(default=True)
    # Изображение игры (необязательно)
    image = models.ImageField(upload_to='games/', null=True, blank=True)
    # Рейтинг игры
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    # Платформа
    platform = models.CharField(max_length=10, choices=PLATFORM_CHOICES, default='PC')
    # Тип игры
    game_type = models.CharField(max_length=20, choices=GAME_TYPE_CHOICES, default='shooter')
    # Флаги для фильтрации
    is_bestseller = models.BooleanField(default=False)
    is_new = models.BooleanField(default=False)
    is_discount = models.BooleanField(default=False)
    # Количество проданных копий
    sold_count = models.IntegerField(default=0)
    # Username продавца
    seller = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.title

    # Свойство для получения текущей цены (с учетом скидки)
    @property
    def current_price(self):
        return self.discount_price if self.discount_price else self.price

# Модель для отзывов на игры
class Review(models.Model):
    # Связь с игрой
    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    # Имя рецензента
    reviewer_name = models.CharField(max_length=100)
    # Рейтинг (число)
    rating = models.IntegerField()
    # Текст отзыва
    comment = models.TextField()
    # Дата создания отзыва
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Отзыв для {self.game.title} от {self.reviewer_name}"


