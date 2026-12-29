from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from .models import Command, History, Raspberry


class HistoryAdminRefreshTests(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="password",
        )
        self.client.force_login(user)

    def test_history_changelist_displays_result_and_refreshes(self):
        raspberry = Raspberry.objects.create(name="Pi", slug="pi")
        command = Command.objects.create(name="Status", slug="status")
        History.objects.create(
            raspberry=raspberry,
            command=command,
            status="executed",
            result="Raspberry response",
        )

        response = self.client.get(
            reverse("admin:bots_history_changelist"),
            HTTP_HOST="localhost",
        )

        self.assertContains(response, '<meta http-equiv="refresh" content="10">')
        self.assertContains(response, "Raspberry response")
