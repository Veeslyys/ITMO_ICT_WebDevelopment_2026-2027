from datetime import timedelta, date
from django.utils.timezone import now
from project_first_app.models import Owner, Car, Ownership, Flight

for i, city in enumerate('Москва Сочи Казань Омск Иркутск Самара Пермь Архангельск'.split()):
    start = now().replace(minute=0,second=0,microsecond=0)+timedelta(days=2,hours=i)
    Flight.objects.get_or_create(number=f'SU {120+i}',defaults=dict(
        route=city+' → Санкт-Петербург' if i%2 else 'Санкт-Петербург → '+city,
        departure=start,arrival=start+timedelta(hours=2+i%3),kind='in' if i%2 else 'out',
        gate=f'A{i+1}',airline='Аэрофлот'))
for i in range(7):
    car,_ = Car.objects.get_or_create(plate=f'А10{i}АА78',defaults=dict(brand='Lada',model='Granta',color='Белый'))
    for j in range(2 if i<4 else 1):
        person,_ = Owner.objects.get_or_create(username=f'demo{j if i<4 else i}')
        Ownership.objects.get_or_create(owner=person,car=car,start=date(2020+j,1,1),end=date(2020+j,12,31))
