from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Owner, Car, Ownership, License, Flight, Booking, Review

@admin.register(Owner)
class Owners(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (('Владелец',{'fields':('passport','address','nationality','birthday')}),)

@admin.register(Booking)
class Tickets(admin.ModelAdmin):
    list_display = ('flight','passenger','seat','ticket')
    list_filter = ('flight',)

admin.site.register([Car, Ownership, License, Flight, Review])
