#messaging/models.py
from django.db import models
from users.models import User


# Create your models here.

class MessageThread(models.Model):
    person1 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='threads_as_person1')
    person2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='threads_as_person2')
    thread = models.CharField(max_length=100, unique=True)

    class Meta:
        unique_together = ('person1', 'person2')

    def set_thread_name(self):
        name1 = ""
        name2 = ""
        def get_name(user):
            if user.user_type == "driver" and hasattr(user, "driver"):
                return user.driver.name
            elif user.user_type == "customer" and hasattr(user, "customer"):
                return user.customer.name
            else:         
                return user.username

        name1 = get_name(self.person1)
        name2 = get_name(self.person2)

    def get_display_name(self, viewer):
        other_user = self.person2 if viewer == self.person1 else self.person1

        if hasattr(other_user, 'driver_profile'):
            return other_user.driver_profile.name
        elif hasattr(other_user, 'customer_profile'):
            return other_user.customer_profile.name
        return other_user.email or other_user.username

    def save(self, *args, **kwargs):
        if not self.thread:
            self.set_thread_name()
        super().save(*args, **kwargs)


class Message(models.Model):
    user = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    thread = models.ForeignKey(MessageThread, on_delete=models.CASCADE)
    content = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.user.email if self.user else 'Deleted User'}: {self.content[:30]}"
    