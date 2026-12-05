from django.contrib import admin

from task_app.models import task


# Register your models here.
@admin.register(task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'completed')
    search_fields = ('title', 'description')
    list_filter = ('completed',)