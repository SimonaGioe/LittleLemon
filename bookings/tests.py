from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from .models import Booking
from datetime import date


class BookingModelTest(TestCase):
    def test_str(self):
        b = Booking.objects.create(name="Test", reservation_date=date(2025,1,1), reservation_slot=12)
        self.assertIn("Test", str(b))

class BookingApiTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="u", password="p")

    def test_get_bookings_ok(self):
        url = reverse("bookings")
        r = self.client.get(url)
        self.assertEqual(r.status_code, 200)

    def test_post_requires_auth(self):
        url = reverse("bookings")
        payload = {"name": "A", "reservation_date": "2025-01-01", "reservation_slot": 10}
        r = self.client.post(url, payload, format="json")
        self.assertIn(r.status_code, (401, 403))
        self.client.login(username="u", password="p")
        r2 = self.client.post(url, payload, format="json")
        self.assertIn(r2.status_code, [201])
