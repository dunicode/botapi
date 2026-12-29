from django.contrib import admin
from .models import Command, Raspberry, History

admin.site.register(Command)
admin.site.register(Raspberry)


@admin.register(History)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ("raspberry", "command", "status", "result", "created_at", "updated_at")
    change_list_template = "admin/bots/history/change_list.html"
