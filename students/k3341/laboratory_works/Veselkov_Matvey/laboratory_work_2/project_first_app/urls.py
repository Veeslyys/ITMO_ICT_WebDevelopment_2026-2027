from django.urls import path
from django.contrib.auth.views import LoginView
from django.contrib.admin.views.decorators import staff_member_required as staff
from . import views as v
urlpatterns = [
    path('',v.board), path('flight/<int:pk>/',v.detail),
    path('login/',LoginView.as_view(template_name='form.html',extra_context={'title':'Вход'})),
    path('signup/',v.signup), path('logout/',v.leave),
    path('owner/',staff(v.owners)),path('owner/new/',staff(v.signup),{'practice':True}),
    path('owner/<int:owner_id>',staff(v.owners)),
    path('car/',staff(v.Cars.as_view())),path('car/new/',staff(v.AddCar.as_view())),
    path('car/<int:pk>/',staff(v.ShowCar.as_view())),
    path('car/<int:pk>/edit/',staff(v.EditCar.as_view())),
    path('car/<int:pk>/delete/',staff(v.RemoveCar.as_view()))]
