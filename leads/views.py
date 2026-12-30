import json
import unicodedata

from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from .models import GalleryItem, QuoteRequest, Service, SiteSettings


def home(request):
    return render(
        request,
        "index.html",
        {
            "site": SiteSettings.objects.get(pk=1),
            "services": Service.objects.filter(is_active=True),
            "featured_services": Service.objects.filter(
                is_active=True, is_featured=True
            ),
            "gallery_items": GalleryItem.objects.filter(is_active=True),
        },
    )


@require_POST
def create_quote(request):
    if request.content_type != "application/json":
        return JsonResponse({"error": "Content-Type must be application/json."}, status=415)

    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"error": "Request body must contain valid JSON."}, status=400)

    if not isinstance(data, dict):
        return JsonResponse({"error": "Request body must be a JSON object."}, status=400)

    values = {
        field: data.get(field, "").strip()
        if isinstance(data.get(field, ""), str)
        else ""
        for field in ("name", "email", "phone", "service", "budget", "message")
    }
    errors = {}

    name = values["name"]
    valid_name_chars = all(
        char.isalpha() or unicodedata.category(char).startswith("M") or char in " .'-"
        for char in name
    )
    starts_with_letter = bool(name) and (
        name[0].isalpha() or unicodedata.category(name[0]).startswith("M")
    )
    if (
        len(name) > 80
        or not valid_name_chars
        or not starts_with_letter
        or len([char for char in name if char.isalpha()]) < 2
    ):
        errors["name"] = "Enter a valid name using at least 2 letters."
    if len(values["email"]) > 254:
        errors["email"] = "Please enter a valid email address."
    else:
        try:
            validate_email(values["email"])
        except ValidationError:
            errors["email"] = "Please enter a valid email address."
    if not values["phone"].isascii() or not values["phone"].isdigit() or len(values["phone"]) != 10:
        errors["phone"] = "Please enter a valid 10-digit phone number."
    if not Service.objects.filter(name=values["service"], is_active=True).exists():
        errors["service"] = "Please select a valid service."
    if values["budget"] not in dict(QuoteRequest.BUDGETS):
        errors["budget"] = "Please select a valid budget."
    if len(values["message"]) > 500:
        errors["message"] = "Please keep your message under 500 characters."

    if errors:
        return JsonResponse({"errors": errors}, status=400)

    quote = QuoteRequest.objects.create(**values)
    return JsonResponse({"id": quote.pk, "message": "Quote request saved."}, status=201)
