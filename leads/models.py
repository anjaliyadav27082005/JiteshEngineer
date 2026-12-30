from django.db import models


class SiteSettings(models.Model):
    company_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    whatsapp_number = models.CharField(max_length=20)
    email = models.EmailField()
    hero_description = models.CharField(max_length=250)
    about_text = models.TextField()
    about_highlights = models.CharField(max_length=250)

    def __str__(self):
        return self.company_name


class Service(models.Model):
    name = models.CharField(max_length=80, unique=True)
    description = models.CharField(max_length=500)
    highlight = models.CharField(max_length=120, blank=True)
    is_featured = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name


class GalleryItem(models.Model):
    CATEGORY_CHOICES = [
        ("interiors", "Interiors"),
        ("construction", "Construction"),
        ("renovation", "Renovation"),
        ("design", "Design"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=100)
    image_url = models.URLField(max_length=500)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, blank=True, default="")
    description = models.CharField(max_length=280, blank=True, default="")
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "title"]

    def __str__(self):
        return self.title


class QuoteRequest(models.Model):
    BUDGETS = [
        ("Budget: Below ₹2 Lakh", "Budget: Below ₹2 Lakh"),
        ("Budget: ₹2 - 5 Lakh", "Budget: ₹2 - 5 Lakh"),
        ("Budget: ₹5 - 10 Lakh", "Budget: ₹5 - 10 Lakh"),
        ("Budget: ₹10 - 25 Lakh", "Budget: ₹10 - 25 Lakh"),
        ("Budget: ₹25 - 50 Lakh", "Budget: ₹25 - 50 Lakh"),
        ("Budget: ₹50 Lakh - 1 Crore", "Budget: ₹50 Lakh - 1 Crore"),
        ("Budget: More than ₹1 Crore", "Budget: More than ₹1 Crore"),
    ]

    name = models.CharField(max_length=80)
    email = models.EmailField(max_length=254)
    phone = models.CharField(max_length=10)
    service = models.CharField(max_length=80)
    budget = models.CharField(max_length=40, choices=BUDGETS)
    message = models.CharField(max_length=500, blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-submitted_at"]

    def __str__(self):
        return f"{self.name} — {self.service}"
