from django.db import models as m
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError

class Owner(AbstractUser):
    passport = m.CharField('Паспорт', max_length=30, blank=True)
    address = m.CharField('Адрес', max_length=160, blank=True)
    nationality = m.CharField('Национальность', max_length=50, blank=True)
    birthday = m.DateField('Дата рождения', null=True, blank=True)

class Car(m.Model):
    plate = m.CharField('Госномер', max_length=15, unique=True)
    brand = m.CharField('Марка', max_length=40)
    model = m.CharField('Модель', max_length=40)
    color = m.CharField('Цвет', max_length=30)
    owners = m.ManyToManyField(Owner, through='Ownership')
    def __str__(self):
        return f'{self.brand} {self.model} · {self.plate}'

class Ownership(m.Model):
    car = m.ForeignKey(Car, m.CASCADE)
    owner = m.ForeignKey(Owner, m.CASCADE)
    start = m.DateField()
    end = m.DateField()
    def clean(self):
        if self.start and self.end and (self.start > self.end or Ownership.objects.filter(
                car_id=self.car_id,start__lte=self.end,end__gte=self.start).exclude(pk=self.pk).exists()):
            raise ValidationError('Проверьте даты и пересечения периодов владения')

class License(m.Model):
    owner = m.ForeignKey(Owner, m.CASCADE)
    number = m.CharField(max_length=20, unique=True)
    category = m.CharField(max_length=10)
    issued = m.DateField()

class Flight(m.Model):
    number = m.CharField('Рейс',max_length=12)
    airline = m.CharField('Авиакомпания',max_length=60)
    route = m.CharField('Маршрут',max_length=100)
    departure = m.DateTimeField('Вылет')
    arrival = m.DateTimeField('Прилёт')
    kind = m.CharField('Тип',max_length=3,choices=[('out','Вылет'),('in','Прилёт')])
    gate = m.CharField('Гейт',max_length=8)
    def __str__(self):
        return f'{self.number} · {self.departure} · {self.route}'
    def clean(self):
        if self.departure and self.arrival and self.arrival <= self.departure:
            raise ValidationError('Прилёт должен быть позже вылета')

class Booking(m.Model):
    flight = m.ForeignKey(Flight,m.CASCADE)
    passenger = m.ForeignKey(Owner,m.CASCADE)
    seat = m.CharField('Место',max_length=4,choices=[(str(i)+c,str(i)+c) for i in range(1,21) for c in 'ABCDEF'])
    ticket = m.CharField('Билет',max_length=30,blank=True,null=True,unique=True)
    class Meta:
        unique_together = [('flight','seat'),('flight','passenger')]

class Review(m.Model):
    flight = m.ForeignKey(Flight,m.CASCADE)
    author = m.ForeignKey(Owner,m.CASCADE)
    date = m.DateField()
    rating = m.IntegerField('Оценка от 1 до 10',validators=[MinValueValidator(1),MaxValueValidator(10)])
    text = m.TextField('Отзыв',max_length=1500)
