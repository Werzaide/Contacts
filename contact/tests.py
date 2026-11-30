from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Contact


class ContactTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username="owner", password="test-password-123")
        self.other = User.objects.create_user(username="other", password="test-password-123")
        self.visible = Contact.objects.create(first_name="Example", last_name="Visible",
                                             phone="000", email="visible@example.test",
                                             owner=self.owner)
        self.hidden = Contact.objects.create(first_name="Hidden", last_name="Example",
                                            phone="111", email="hidden@example.test",
                                            owner=self.owner, show=False)

    def test_public_list_excludes_hidden(self):
        response = self.client.get(reverse("contact:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.visible.first_name)
        self.assertNotContains(response, self.hidden.first_name)

    def test_search(self):
        response = self.client.get(reverse("contact:search"), {"q": "visible@example.test"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context["page_obj"].object_list), [self.visible])

    def test_hidden_detail_returns_404(self):
        response = self.client.get(reverse("contact:contact", args=[self.hidden.pk]))
        self.assertEqual(response.status_code, 404)

    def test_create_requires_login(self):
        self.assertEqual(self.client.get(reverse("contact:create")).status_code, 302)

    def test_other_user_cannot_edit_or_delete(self):
        self.client.force_login(self.other)
        for action in ("update", "delete"):
            response = self.client.get(reverse(f"contact:{action}", args=[self.visible.pk]))
            self.assertEqual(response.status_code, 404)
        self.assertTrue(Contact.objects.filter(pk=self.visible.pk).exists())

    def test_owner_can_open_edit_form(self):
        self.client.force_login(self.owner)
        response = self.client.get(reverse("contact:update", args=[self.visible.pk]))
        self.assertEqual(response.status_code, 200)
