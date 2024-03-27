# -*- coding: utf-8 -*-

from unittest import mock

from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.response import Response
from rest_framework.test import APIClient


class ClientTests(TestCase):

    def setUp(self):
        self.client = APIClient()

    def test_signup_ok(self):
        with mock.patch('authentication.signals.send_register_email.delay') as mock_send_register_email:
            with mock.patch('authentication.signals.send_register_sms.delay') as mock_send_register_sms:
                with mock.patch('authentication.permissions.mock_get_token') as mocked_token:
                    mocked_token.return_value = 'joinup-code-test-token-1'
                    response = self.client.post(
                        path=reverse('signup'),
                        data={
                            'first_name': 'Test',
                            'last_name': 'Case',
                            'email': 'testcase@example.com',
                            'phone': '+34666666666',
                            'hobbies': 'books'
                        },
                        headers={
                            'Authorization': 'Bearer joinup-code-test-token-1'
                        },
                        format='json'
                    )
                    self.assertEqual(mock_send_register_email.call_count, 1)
                    self.assertEqual(mock_send_register_sms.call_count, 1)
                    self.assertEqual(mocked_token.call_count, 1)
                    self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_signup_user_does_not_have_create_permissions_error(self):
        with mock.patch('authentication.signals.send_register_email') as mock_send_register_email:
            with mock.patch('authentication.signals.send_register_sms') as mock_send_register_sms:
                with mock.patch('authentication.permissions.mock_get_token') as mocked_token:
                    mocked_token.return_value = 'joinup-code-test-token-2'
                    response = self.client.post(
                        path=reverse('signup'),
                        data={
                            'first_name': 'Test',
                            'last_name': 'Case',
                            'email': 'testcase@example.com',
                            'phone': '+34666666666',
                            'hobbies': 'books'
                        },
                        headers={
                            'Authorization': 'Bearer joinup-code-test-token-2'
                        },
                        format='json'
                    )
                    self.assertEqual(mock_send_register_email.call_count, 0)
                    self.assertEqual(mock_send_register_sms.call_count, 0)
                    self.assertEqual(mocked_token.call_count, 1)
                    self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


class ProfileTests(TestCase):

    def setUp(self):
        self.client = APIClient()

    def test_profile_ok(self):
        with mock.patch('authentication.permissions.mock_get_token') as mocked_get_token_perm:
            with mock.patch('authentication.views.Profile.get') as mock_get_profile:
                mock_get_profile.return_value = Response(
                    status=status.HTTP_200_OK,
                    data={
                        'first_name': 'Test',
                        'last_name': 'Case',
                        'email': 'testcase@example.com',
                        'phone': '+34666666666',
                        'hobbies': 'books',
                        'is_email_validated': False,
                        'is_phone_validated': False,
                    }
                )
                mocked_get_token_perm.return_value = 'joinup-code-test-token-1'

                response = self.client.get(
                    path=reverse('profile'),
                    headers={
                        'Authorization': 'Bearer joinup-code-test-token-1'
                    },
                )
                self.assertEqual(mock_get_profile.call_count, 1)
                self.assertEqual(mocked_get_token_perm.call_count, 1)
                self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_profile_user_does_not_have_create_permissions_error(self):
        response = self.client.get(
            path=reverse('profile'),
            headers={
                'Authorization': 'Bearer joinup-code-test-token-4'
            },
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
