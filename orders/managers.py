from django.db import models


class OrderManager(models.Manager):
    def my_orders(self, user):
        return self.filter(user=user)