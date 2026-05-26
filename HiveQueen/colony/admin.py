from django.contrib import admin

from .models import Client, NetAddress, Space


class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'domain', 'space', 'inventory_number', 'registration_date',)
    search_fields = ('name', 'domain', 'inventory_number', 'description',)
    list_filter = ('domain', 'space', 'registration_date',)

admin.site.register(Client, ClientAdmin)
admin.site.register(NetAddress)
admin.site.register(Space)

