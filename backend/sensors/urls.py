from django.urls import path

from . import views

urlpatterns = [
    path('data/', views.SensorDataCreateView.as_view(), name='sensor_data_create'),
    path('data/list/', views.ListSensorDataView.as_view(), name='sensor_data_list'),
    path('devices/', views.DeviceRegisterView.as_view(), name='device_register'),
    path('devices/list/', views.DeviceListView.as_view(), name='device_list'),
]
