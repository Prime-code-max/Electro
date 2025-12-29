from django.urls import path
from . import views

app_name = 'map_app'

urlpatterns = [
    path('', views.MapView.as_view(), name='map'),
    path('api/lines/', views.PowerLineListAPIView.as_view(), name='lines_api'),
]

