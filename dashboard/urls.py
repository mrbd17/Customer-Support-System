from django.urls import path
from . import views
urlpatterns = [
    path("customer/", views.customer_dashboard,name="customer_dashboard"),
    path("agent/",views.agent_dashboard,name="agent_dashboard"),
    path("admindashboard/", views.admin_dashboard,name="admin_dashboard"),
    path("assign/<int:ticket_id>/",views.assing_ticket,name="assign_ticket"),
]