from django import forms
from .models import Ticket,TicketMessage

class TicketCreateForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ["title","description","category"]


class MessageForm(forms.ModelForm):
    class Meta:
        model = TicketMessage
        fields = ["body"]