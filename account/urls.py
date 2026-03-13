from django.urls import path
from account import views

urlpatterns = [
    path('', views.SignUpUser, name = 'SignUp'),
    path('login/', views.LoginUser.as_view(), name = 'login'),
    path('editprofile/', views.EditProfile, name = 'EditProfile'),
    path('getprofile/', views.GetProfile, name = "GetProfile"),
]