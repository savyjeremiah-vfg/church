# myapp/urls.py
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('connectgroup/', views.connectgroup, name='connectgroup'),
    path('event/', views.eventsingle, name='eventsingle'),
    path('events/', views.events, name='events'),
    path('style/', views.style, name='style'),
    path('volunteer/', views.volunteer, name='volunteer'),
    path('contact/', views.contact, name='contact'),
    path('image/', views.image, name='image'),
    path('images/', views.Images, name='images'),
    path('Media/', views.Media, name='Media'),
    path("nav/", views.nav, name="nav"),
 
    path("testimony/",views.testimony,name="testimony"),
    path('testimonies/', views.read, name='testimonies'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
