from django.contrib import admin
from django.urls import path,include
from shop.views import *
from allauth.account.views import (
    LoginView, LogoutView, SignupView, 
    PasswordResetView, PasswordResetDoneView
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    
    path('login/', LoginView.as_view(), name='account_login'),
    path('logout/', LogoutView.as_view(), name='account_logout'),
    path('signup/', SignupView.as_view(), name='account_signup'),

    # Rute pentru vizualizare/testare resetare parolă
    path('password-reset/', PasswordResetView.as_view(), name='account_reset_password'),
    path('password-reset/done/', PasswordResetDoneView.as_view(), name='account_reset_password_done'),

    path('accounts/', include('allauth.urls')),
]
