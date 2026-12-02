from http import HTTPStatus

from django.test import TestCase

from .models import Task


class TaskAPITest(TestCase):
    def test_list_tasks(self):
        Task.objects.create(title='Проверить список', description='Задача')
        response = self.client.get('/api/tasks/')
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(response.json()[0]['title'], 'Проверить список')

    def test_create_task(self):
        response = self.client.post(
            '/api/tasks/',
            {'title': 'Создать задачу', 'description': 'Задача'},
        )
        self.assertEqual(response.status_code, HTTPStatus.CREATED)
        self.assertTrue(Task.objects.filter(title='Создать задачу').exists())
