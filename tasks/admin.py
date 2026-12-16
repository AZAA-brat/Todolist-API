from django.contrib import admin
from .models import Category, Task

admin.site.site_header = "Todolist API"
admin.site.site_title = "Admin page"
admin.site.index_title = "Tasks management"

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "created_at")
    search_fields = ("name",)
    list_per_page = 10

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Main page", {
            "fields": ("user", "category", "title", "status", "priority", "deadline"),
        }),
        ("Status", {
            "fields": ("created_at", "updated_at", "completed_at"),
            "classes": ("collapse",),
        })
    )
    readonly_fields = ("created_at", "updated_at", "completed_at")
    list_filter = ("status",)
    search_fields = ("title",)
    list_per_page = 25

