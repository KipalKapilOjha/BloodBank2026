from django.contrib import admin
from .models import BloodAvailability, Campaign, BloodRequest, Donor


@admin.register(BloodAvailability)
class BloodAvailabilityAdmin(admin.ModelAdmin):
    list_display = ('blood_group', 'city', 'units', 'last_updated')
    list_filter = ('city', 'blood_group')
    search_fields = ('blood_group',)


@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('title', 'place', 'date', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'place')


@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ('blood_group', 'units', 'city', 'status', 'created_at')
    list_filter = ('status', 'city', 'blood_group')
    search_fields = ('user__first_name', 'blood_group')


@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ('user', 'blood_group', 'phone', 'created_at')
    list_filter = ('blood_group',)
    search_fields = ('user__first_name', 'phone')
