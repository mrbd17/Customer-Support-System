from django.db import models
from django.contrib.auth.models import User

class Ticket(models.Model):
    STATUS_CHOICES = [
        ("Open", "Open"),
        ("Pending", "Pending"),
        ("In Progress","In Progress"),
        ("Closed", "Closed")
    ]

    PRIORITY_CHOICES = [
        ("Low", "Low"),
        ("Medium", "Medium"),
        ("High", "High")
    ]

    CATEGORY_CHOICES = [
        ("Billing", "Billing"),
        ("Technical", "Technical"),
        ("General", "General")
    ]

    title = models.CharField(max_length = 255)
    description = models.TextField()
    status = models.CharField(max_length=20 ,choices=STATUS_CHOICES,default="Open")
    priority = models.CharField(max_length=12,choices=PRIORITY_CHOICES,default="Medium" )
    category = models.CharField(max_length=30,choices=CATEGORY_CHOICES,default="General")
    created_by = models.ForeignKey(User,on_delete=models.CASCADE ,related_name= "tickets_created")
    assigned_to = models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True, related_name= "tickets_assigned")
    created_at = models.DateTimeField(auto_now_add = True)
    closed_by_customer = models.BooleanField(default=False, db_column="created_by_customer")
    closed_at = models.DateTimeField(null=True, blank=True)
    last_sender_role = models.CharField(max_length=27, null=True, blank=True)
    def __str__(self):
        return self.title
    
class TicketMessage(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE , related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
