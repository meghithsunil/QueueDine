
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('staff-login/', views.staff_login, name='staff_login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-customer/', views.add_customer, name='add_customer'),
    path('confirm-seating/<int:queue_id>/', views.confirm_seating,name='confirm_seating'),
    path('complete-dining/<int:queue_id>/',views.complete_dining,name='complete_dining'),
    path('logout/', views.staff_logout, name='staff_logout'),
    path('cancel-customer/<int:queue_id>/',views.cancel_customer,name='cancel_customer'),

]
