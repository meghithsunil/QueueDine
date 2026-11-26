
from django.db import models


class RestaurantTable(models.Model):
    table_number = models.IntegerField(unique=True)
    capacity = models.PositiveIntegerField()
    status = models.CharField(max_length=20, default='available')

    def __str__(self):
        return f"Table {self.table_number}"

class QueueEntry(models.Model):
    queue_number = models.PositiveIntegerField(unique=True)
    customer_name = models.CharField(max_length=100)
    party_size = models.PositiveIntegerField()
    arrival_time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='waiting')

    assigned_table = models.ForeignKey(
        RestaurantTable,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Queue {self.queue_number} - {self.customer_name}"

