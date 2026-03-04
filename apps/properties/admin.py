from django.contrib import admin
from django.utils.html import format_html
from .models import Property, PropertyImage


class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1
    fields = ['image', 'is_primary']
    readonly_fields = ['created_at']


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ['title', 'property_type', 'formatted_price', 'bedrooms', 'bathrooms', 'area', 'city', 'is_active', 'created_at']
    list_filter = ['property_type', 'is_active', 'created_at', 'city']
    search_fields = ['title', 'neighborhood', 'city', 'description']
    list_editable = ['is_active']
    readonly_fields = ['slug', 'created_at', 'updated_at']
    inlines = [PropertyImageInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'property_type', 'description')
        }),
        ('Pricing and Details', {
            'fields': ('price', 'bedrooms', 'bathrooms', 'area')
        }),
        ('Location', {
            'fields': ('neighborhood', 'city')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Metadata', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def formatted_price(self, obj):
        return obj.formatted_price
    formatted_price.short_description = 'Price'
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related('created_by').prefetch_related('images')
    
    def save_model(self, request, obj, form, change):
        if not change:  # Only set created_by on creation
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):
    list_display = ['property', 'thumbnail', 'is_primary', 'created_at']
    list_filter = ['is_primary', 'created_at']
    search_fields = ['property__title']
    list_editable = ['is_primary']
    
    def thumbnail(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover;" />', obj.image.url)
        return "No image"
    thumbnail.short_description = 'Image'
