from django.urls import path,include
from .views import login_view
from . import views

urlpatterns = [
    path("", views.homes,name="homes"),
    path("signup/",views.signup, name="signup"),
    path("login/",views.login_view, name="login"),
    path("logout/",views.logout_view, name="logout"),
   
]
