import json

from django.test import Client, TestCase

from .models import GalleryItem, QuoteRequest, Service, SiteSettings


class CreateQuoteTests(TestCase):
    def setUp(self):
        self.payload = {
            "name": "Jitesh Kumar",
            "email": "jitesh@example.com",
            "phone": "9876543210",
            "service": "Complete Home Construction",
            "budget": "Budget: ₹2 - 5 Lakh",
            "message": "2BHK in Varanasi",
        }

    def post_quote(self, payload=None):
        return self.client.post(
            "/api/quotes/",
            data=json.dumps(payload if payload is not None else self.payload),
            content_type="application/json",
        )

    def test_valid_quote_is_saved(self):
        response = self.post_quote()

        self.assertEqual(response.status_code, 201)
        self.assertEqual(QuoteRequest.objects.count(), 1)
        self.assertEqual(QuoteRequest.objects.get().phone, "9876543210")

    def test_invalid_values_are_rejected_without_saving(self):
        payload = {**self.payload, "phone": "123", "service": "Other"}

        response = self.post_quote(payload)

        self.assertEqual(response.status_code, 400)
        self.assertIn("phone", response.json()["errors"])
        self.assertIn("service", response.json()["errors"])
        self.assertEqual(QuoteRequest.objects.count(), 0)

    def test_invalid_name_email_and_message_are_rejected(self):
        payload = {
            **self.payload,
            "name": "J",
            "email": "not-an-email",
            "message": "x" * 501,
        }

        response = self.post_quote(payload)

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            set(response.json()["errors"]),
            {"name", "email", "message"},
        )
        self.assertEqual(QuoteRequest.objects.count(), 0)

    def test_malformed_json_is_rejected(self):
        response = self.client.post(
            "/api/quotes/",
            data="{",
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(QuoteRequest.objects.count(), 0)

    def test_non_json_content_type_is_rejected(self):
        response = self.client.post("/api/quotes/", data=self.payload)

        self.assertEqual(response.status_code, 415)

    def test_homepage_provides_csrf_token_for_quote_submission(self):
        client = Client(enforce_csrf_checks=True)
        page = client.get("/")

        self.assertEqual(page.status_code, 200)
        self.assertContains(page, 'name="csrfmiddlewaretoken"')

        response = client.post(
            "/api/quotes/",
            data=json.dumps(self.payload),
            content_type="application/json",
            HTTP_X_CSRFTOKEN=client.cookies["csrftoken"].value,
        )

        self.assertEqual(response.status_code, 201)

    def test_homepage_uses_database_content_and_active_services(self):
        SiteSettings.objects.filter(pk=1).update(company_name="Dynamic Interiors")
        Service.objects.create(
            name="Custom Carpentry",
            description="Made to fit your home.",
            is_featured=True,
        )
        Service.objects.filter(name="Wardrobe").update(is_active=False)
        GalleryItem.objects.create(
            title="Featured project",
            image_url="https://example.com/project.jpg",
            category="construction",
            description="A family home planned for comfortable everyday living.",
        )

        page = self.client.get("/")

        self.assertContains(page, "Dynamic Interiors")
        self.assertContains(page, "Custom Carpentry")
        self.assertNotContains(page, ">Wardrobe</option>")
        self.assertContains(page, 'alt="Featured project"')
        self.assertContains(page, "Construction")
        self.assertContains(page, "A family home planned for comfortable everyday living.")
        self.assertContains(page, 'data-lightbox-image')
        self.assertContains(page, '<dialog class="lightbox"')
        self.assertContains(page, 'data-lightbox-next')
        self.assertContains(page, "data-hero-slide")
        self.assertContains(page, "data-slide-next")

    def test_quote_accepts_active_database_service_and_rejects_inactive_service(self):
        Service.objects.create(
            name="Custom Carpentry",
            description="Made to fit your home.",
        )
        payload = {**self.payload, "service": "Custom Carpentry"}

        response = self.post_quote(payload)

        self.assertEqual(response.status_code, 201)
        self.assertEqual(QuoteRequest.objects.get().service, "Custom Carpentry")

        Service.objects.filter(name="Custom Carpentry").update(is_active=False)
        response = self.post_quote(payload)

        self.assertEqual(response.status_code, 400)
        self.assertIn("service", response.json()["errors"])
