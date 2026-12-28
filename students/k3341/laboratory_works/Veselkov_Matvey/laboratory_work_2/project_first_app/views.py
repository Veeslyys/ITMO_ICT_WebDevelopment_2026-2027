from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.core.paginator import Paginator
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.forms import modelform_factory
from django.utils.timezone import now
from .models import Owner, Car, Flight, Booking, Review

class Signup(UserCreationForm):
    class Meta:
        model = Owner
        fields = ('username','first_name','last_name')

class OwnerForm(Signup):
    class Meta(Signup.Meta):
        fields = Signup.Meta.fields + ('passport','address','nationality','birthday')

def signup(request, practice=False):
    form = (OwnerForm if practice else Signup)(request.POST or None)
    if form.is_valid():
        user = form.save()
        if practice:
            return redirect('/owner/')
        login(request,user)
        return redirect('/')
    return render(request,'form.html',dict(form=form,title='Новый пользователь'))

@require_POST
def leave(request):
    logout(request)
    return redirect('/')

def board(request):
    q = request.GET.get('q','').strip()
    kind = request.GET.get('kind','')
    flights = Flight.objects.filter(Q(number__icontains=q)|Q(airline__icontains=q)|Q(route__icontains=q))
    if kind:
        flights = flights.filter(kind=kind)
    page = Paginator(flights.order_by('departure','pk'),6).get_page(request.GET.get('page'))
    return render(request,'board.html',dict(page=page,q=q,kind=kind))

@login_required
def detail(request, pk):
    flight = get_object_or_404(Flight,pk=pk)
    rows = flight.booking_set.select_related('passenger')
    mine = rows.filter(passenger=request.user).first()
    data = request.POST
    Seat = modelform_factory(Booking,fields=['seat'])
    seat = Seat(data if 'book' in data else None,instance=mine)
    taken = set(rows.exclude(passenger=request.user).values_list('seat',flat=True))
    seat.fields['seat'].choices = [(s,s) for s,_ in Booking._meta.get_field('seat').choices if s not in taken]
    Feedback = modelform_factory(Review,fields=['rating','text'])
    review = Feedback(data if 'review' in data else None)
    if 'cancel' in data and mine:
        mine.delete()
        return redirect(request.path)
    if seat.is_valid():
        if flight.departure <= now():
            seat.add_error(None,'Регистрация закрыта')
        else:
            obj = seat.save(commit=False)
            obj.flight, obj.passenger = flight, request.user
            try:
                with transaction.atomic():
                    obj.save()
                return redirect(request.path)
            except IntegrityError:
                seat.add_error(None,'Бронь изменилась. Обновите страницу.')
    elif review.is_valid():
        obj = review.save(commit=False)
        obj.author, obj.flight, obj.date = request.user, flight, flight.departure.date()
        obj.save()
        return redirect(request.path)
    return render(request,'detail.html',dict(f=flight,rows=rows,mine=mine,seat=seat,
        review=review,reviews=flight.review_set.select_related('author').order_by('-pk')))

def owners(request,owner_id=None):
    owner = get_object_or_404(Owner,pk=owner_id) if owner_id else None
    return render(request,'owner.html',dict(owner=owner,users=Owner.objects.all()))

class Cars(ListView):
    model = Car
    template_name = 'cars.html'

class ShowCar(DetailView):
    model = Car
    template_name = 'cars.html'

class Edit:
    model = Car
    template_name = 'form.html'
    fields = ['plate','brand','model','color']
    success_url = '/car/'

class AddCar(Edit,CreateView): pass
class EditCar(Edit,UpdateView): pass
class RemoveCar(DeleteView):
    model = Car
    template_name = 'form.html'
    success_url = '/car/'
