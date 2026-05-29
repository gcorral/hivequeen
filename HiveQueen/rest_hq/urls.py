'''
Created on 16 mar. 2021

@author: user
'''

from django.urls import path, include
from rest_hq import views
from rest_framework.routers import DefaultRouter

client_router = DefaultRouter()
client_router.register('clients', views.ClientViewSet, basename='api-client')

space_router = DefaultRouter()
space_router.register('spaces', views.SpaceViewSet, basename='api-space')

netaddress_router = DefaultRouter()
netaddress_router.register('netaddresses', views.NetAddressViewSet, basename='api-netaddress')

urlpatterns = [
    path('', include(client_router.urls)),
    path('clientsbyspace/', views.clients_by_space),
    path('', include(space_router.urls)),
    path('', include(netaddress_router.urls)),  
]
