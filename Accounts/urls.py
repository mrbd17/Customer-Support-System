from django.urls import path
from . import views
urlpatterns = [
    path("" ,views.register_view,name="regiester"),
    path("sign in", views.login_view, name='login'),
    path("logout", views.logout_view,name="logout"),

]