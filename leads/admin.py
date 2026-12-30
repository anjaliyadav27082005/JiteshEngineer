from django.contrib import admin

from .models import GalleryItem, QuoteRequest, Service, SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active", "is_featured", "display_order")
    list_filter = ("is_active", "is_featured")
    search_fields = ("name", "description")
    ordering = ("display_order", "name")


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_active", "display_order")
    list_filter = ("category", "is_active")
    search_fields = ("title", "description")
    ordering = ("display_order", "title")


@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email", "service", "budget", "submitted_at")
    list_filter = ("service", "budget", "submitted_at")
    search_fields = ("name", "email", "phone", "message")
    readonly_fields = ("submitted_at",)
