from django.contrib import admin
from .models import MessageThread, Message

class MessageInline(admin.TabularInline):
    model = Message
    extra = 1
    readonly_fields = ('created_at',)

@admin.register(MessageThread)
class MessageThreadAdmin(admin.ModelAdmin):
    list_display = ('person1', 'person2', 'display_name')
    search_fields = ('person1__email', 'person2__email')
    readonly_fields = ('thread', 'display_name')
    inlines = [MessageInline]

    def display_name(self, obj):
        """Display a readable thread name based on user type and profile names."""
        def get_name(user):
            if user.user_type == "taxi" and hasattr(user, "driver"):
                return user.driver.name
            elif user.user_type == "customer" and hasattr(user, "customer"):
                return user.customer.name
            else:
                return user.username  # fallback for admin or unknown

        return f"{get_name(obj.person1)} ↔ {get_name(obj.person2)}"

    display_name.short_description = "Thread"

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('thread', 'user', 'content', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('content',)

# Register your models here.
