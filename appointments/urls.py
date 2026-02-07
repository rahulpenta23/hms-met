from django.urls import path

from .views import(
    signup_view,
    login_view,
    logout_view,
    dashboard_view,
    appointment_list,
    appointment_create
) 
urlpatterns =  [ 
    path('signup/', signup_view),
    path('login/', login_view),
    path('logout/', logout_view),
    path('dashboard/', dashboard_view),
    path('appointments/', appointment_list),
    path('appointments/create',appointment_create)
]