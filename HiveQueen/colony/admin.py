from django.contrib import admin

from .models import Client, NetAddress, Space


class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'domain', 'space', 'inventory_number', 'registration_date',)
    search_fields = ('name', 'domain', 'inventory_number', 'description',)
    list_filter = ('domain', 'space', 'registration_date',)

class SpaceAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'location',
        'is_active',
        'client_count',
    )
    search_fields = (
        'name',
        'location',
        'description',
    )
    list_filter = (
        'is_active',
    )

    def client_count(self, obj):
        return obj.clients.count()

    client_count.short_description = 'Clientes'

admin.site.register(Client, ClientAdmin)
admin.site.register(NetAddress)
admin.site.register(Space, SpaceAdmin)

