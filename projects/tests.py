from django.contrib.auth.models import Group, User
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .models import Project


class ProjectAPITestCase(APITestCase):
    def setUp(self):
        self.editor_group, _ = Group.objects.get_or_create(name="editor")
        self.reader_group, _ = Group.objects.get_or_create(name="reader")

        self.editor = User.objects.create_user(username="editor", password="StrongPass123")
        self.reader = User.objects.create_user(username="reader", password="StrongPass123")

        self.editor.groups.add(self.editor_group)
        self.reader.groups.add(self.reader_group)

        self.editor_token = Token.objects.create(user=self.editor)
        self.reader_token = Token.objects.create(user=self.reader)

        self.project = Project.objects.create(
            title="Жилой комплекс Север",
            status=Project.Status.DRAFT,
            documents=["specification.pdf"],
        )

    def test_reader_can_list_projects(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.reader_token.key}")
        response = self.client.get("/api/projects/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_reader_cannot_create_project(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.reader_token.key}")
        payload = {
            "title": "БЦ Восток",
            "status": Project.Status.IN_PROGRESS,
            "documents": ["contract.pdf"],
        }
        response = self.client.post("/api/projects/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_editor_can_create_project(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.editor_token.key}")
        payload = {
            "title": "БЦ Запад",
            "status": Project.Status.IN_PROGRESS,
            "documents": ["estimate.xlsx"],
        }
        response = self.client.post("/api/projects/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_validation_rejects_invalid_documents(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.editor_token.key}")
        payload = {
            "title": "Д",
            "status": Project.Status.DRAFT,
            "documents": ["", 123],
        }
        response = self.client.post("/api/projects/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
