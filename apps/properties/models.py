from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify


class Property(models.Model):
    PROPERTY_TYPES = [
        ('apartment', 'Apartment'),
        ('house', 'House'),
        ('studio', 'Studio'),
        ('penthouse', 'Penthouse'),
        ('kitnet', 'Kitnet'),
        ('two-story', 'Two-Story House'),
        ('commercial', 'Commercial'),
        ('land', 'Land'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=250, unique=True, blank=True)
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    bedrooms = models.PositiveIntegerField()
    bathrooms = models.PositiveIntegerField()
    area = models.PositiveIntegerField(help_text="Area in square meters")
    neighborhood = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='properties')

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Properties'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_primary_image(self):
        """Return the primary image or first image if no primary is set"""
        primary_image = self.images.filter(is_primary=True).first()
        return primary_image if primary_image else self.images.first()

    @property
    def formatted_price(self):
        """Return formatted price with Brazilian currency format"""
        return f"R$ {self.price:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='properties/images/')
    is_primary = models.BooleanField(default=False, help_text="Mark as primary image")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_primary', 'created_at']

    def __str__(self):
        return f"Image for {self.property.title}"

    def save(self, *args, **kwargs):
        # Ensure only one primary image per property
        if self.is_primary:
            PropertyImage.objects.filter(property=self.property, is_primary=True).update(is_primary=False)
        super().save(*args, **kwargs)
