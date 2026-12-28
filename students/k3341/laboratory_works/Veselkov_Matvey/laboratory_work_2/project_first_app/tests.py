from django.test import TestCase
from django.utils.timezone import now
from datetime import timedelta
from .models import Owner, Flight, Booking, Review

class BoardTest(TestCase):
    def test_booking(self):
        a,b = [Owner.objects.create_user(x) for x in ('alice','bob')]
        f = Flight.objects.create(number='SU1',departure=now()+timedelta(days=1),
            arrival=now()+timedelta(days=2),kind='out',gate='A',route='СПб → Омск',airline='Аэрофлот')
        url = f'/flight/{f.pk}/'
        self.client.force_login(a)
        self.client.post(url,{'book':'','seat':'1A'})
        self.client.force_login(b)
        self.client.post(url,{'book':'','seat':'1A'})
        self.client.post(url,{'cancel':''})
        self.assertEqual(Booking.objects.get().passenger,a)
        self.client.force_login(a)
        self.client.post(url,{'book':'','seat':'2B'})
        self.assertEqual(Booking.objects.get().seat,'2B')
        self.client.post(url,{'review':'','rating':11,'text':'Тест'})
        self.assertFalse(Review.objects.exists())
        self.client.post(url,{'review':'','rating':9,'text':'Хорошо'})
        self.assertEqual(Review.objects.get().author,a)
        self.client.post(url,{'cancel':''})
        self.assertFalse(Booking.objects.exists())
