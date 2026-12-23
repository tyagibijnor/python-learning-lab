from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.utils import timezone

from rest_framework.test import APIClient

from .models import Post


class PostAPITestCase(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="tyagi",
            password="testpass123"
        )

        self.other_user = User.objects.create_user(
            username="student",
            password="testpass123"
        )

        self.client = APIClient()

        self.client.force_authenticate(user=self.user)

        self.post = Post.objects.create(
            title="Django REST API",
            content="Learning Django API",
            created_by=self.user
        )

    def test_list_own_posts(self):

        response = self.client.get("/api/posts/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)

    def test_create_post(self):

        data = {
            "title": "New Post",
            "content": "Testing POST request"
        }

        response = self.client.post(
            "/api/posts/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["created_by"], "tyagi")

    def test_anonymous_user_cannot_access_posts(self):

        self.client.force_authenticate(user=None)

        response = self.client.get("/api/posts/")

        self.assertIn(response.status_code, [401, 403])

    def test_user_cannot_access_other_users_post(self):

        other_post = Post.objects.create(
            title="Student Post",
            content="Another user's post",
            created_by=self.other_user
        )

        response = self.client.get(
            f"/api/posts/{other_post.id}/"
        )

        self.assertEqual(response.status_code, 404)

    def test_update_own_post(self):

        data = {
            "title": "Updated Title",
            "content": "Updated Content"
        }

        response = self.client.put(
            f"/api/posts/{self.post.id}/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, 200)

    def test_partial_update_own_post(self):

        response = self.client.patch(
            f"/api/posts/{self.post.id}/",
            {"title": "Partial Update"},
            format="json"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["title"], "Partial Update")

    def test_delete_own_post(self):

        response = self.client.delete(
            f"/api/posts/{self.post.id}/"
        )

        self.assertEqual(response.status_code, 204)

    def test_user_cannot_delete_other_users_post(self):

        other_post = Post.objects.create(
            title="Student Post",
            content="Another user's post",
            created_by=self.other_user
        )

        response = self.client.delete(
            f"/api/posts/{other_post.id}/"
        )

        self.assertEqual(response.status_code, 404)

    def test_search_posts(self):

        response = self.client.get(
            "/api/posts/?search=Django"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)

    def test_pagination(self):

        for number in range(6):
            Post.objects.create(
                title=f"Post {number}",
                content="Pagination testing",
                created_by=self.user
            )

        response = self.client.get("/api/posts/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["results"]), 5)
        self.assertEqual(response.data["count"], 7)

    def test_ordering(self):

        for number in range(3):
            Post.objects.create(
                title=f"Post {number}",
                content="Ordering testing",
                created_by=self.user
            )

        response = self.client.get(
            "/api/posts/?ordering=-id"
        )

        self.assertEqual(response.status_code, 200)

        results = response.data["results"]

        self.assertGreater(
            results[0]["id"],
            results[1]["id"]
        )

    def test_date_filter(self):

        today = timezone.localdate()

        response = self.client.get(
            f"/api/posts/?created_on_after={today}&created_on_before={today}"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)