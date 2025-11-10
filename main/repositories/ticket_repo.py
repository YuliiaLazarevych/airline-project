from .base import BaseRepository
from main.models import Ticket
from django.db.models import Avg

class TicketRepository(BaseRepository):
    def __init__(self):
        super().__init__(Ticket)

    def get_by_class(self, ticket_class):
        return self._model.objects.filter(ticket_class=ticket_class)

    def calculate_total(self, ticket_id):
        ticket = self.get_by_id(ticket_id)
        return ticket.total_price()

    def get_ticket_class_avg_price(self):
        return self._model.objects.values('ticket_class').annotate(
            avg_price=Avg('price')
        ).order_by('-avg_price')
