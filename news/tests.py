from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import News


class NewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="student", password="Student123!")
        for index in range(8):
            News.objects.create(
                title=f"Новость {index}",
                text="Текст новости",
                published_at=timezone.now() - timedelta(days=index),
                author=self.user,
                category="company",
            )

    def test_news_string_is_title(self):
        self.assertEqual(str(News.objects.first()), "Новость 0")

    def test_news_page_requires_login(self):
        response = self.client.get(reverse("news_list"))
        self.assertEqual(response.status_code, 302)

    def test_news_feed_api_returns_json(self):
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("news_feed_api"), {"page": 1})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data["items"]), 6)
        self.assertTrue(data["has_next"])
        self.assertEqual(data["current_page"], 1)
        self.assertEqual(data["page_size"], 6)
        self.assertEqual(data["total_items"], 8)

    def test_news_feed_api_handles_invalid_page(self):
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("news_feed_api"), {"page": "abc"})
        data = response.json()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["current_page"], 1)
        self.assertEqual(len(data["items"]), 6)

    def test_news_feed_api_handles_negative_page(self):
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("news_feed_api"), {"page": -1})
        data = response.json()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["current_page"], 1)

    def test_news_feed_api_handles_too_large_page(self):
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("news_feed_api"), {"page": 999})
        data = response.json()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["items"], [])
        self.assertFalse(data["has_next"])
        self.assertEqual(data["previous_page"], data["total_pages"])

    def test_news_feed_api_accepts_page_size(self):
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("news_feed_api"), {"page": 1, "page_size": 2})
        data = response.json()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["page_size"], 2)
        self.assertEqual(len(data["items"]), 2)

    def test_news_feed_api_limits_page_size(self):
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("news_feed_api"), {"page": 1, "page_size": 100})
        data = response.json()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["page_size"], 20)
        self.assertEqual(len(data["items"]), 8)

    def test_soft_deleted_news_is_hidden_from_feed(self):
        News.objects.first().soft_delete()
        self.client.login(username="student", password="Student123!")
        response = self.client.get(reverse("news_feed_api"), {"page": 1})
        data = response.json()
        self.assertEqual(data["total_items"], 7)

# Create your tests here.
