# -*- coding: utf-8 -*-

from django.conf import settings
from django.contrib.auth import get_user_model
from rest_framework import permissions, exceptions

User = get_user_model()


def mock_get_token(
    request,
) -> str | None:
    if request.headers.get('Authorization') is None:
        raise exceptions.AuthenticationFailed(
            'No credentials provided'
        )

    _, token = request.headers.get('Authorization').split(' ')

    if token not in settings.AUTH_TOKENS.keys():
        raise exceptions.AuthenticationFailed(
            'Invalid credentials'
        )

    active: bool = settings.AUTH_TOKENS.get(token).get('active')

    if not active:
        raise exceptions.AuthenticationFailed(
            'Expired token'
        )

    email: str = settings.AUTH_TOKENS.get(token).get('email')
    if not User.objects.filter(
        email__iexact=email,
        is_active=True,
    ).first():
        raise exceptions.AuthenticationFailed(
            'User does not exist'
        )

    return token


class CanCreateUser(permissions.BasePermission):
    def has_permission(
        self,
        request,
        view,
    ) -> bool:
        token: str = mock_get_token(
            request=request,
        )

        user_data: dict = settings.AUTH_TOKENS.get(token)
        return settings.CREATE_CLIENT_ROLE in user_data.get('permissions')

    def has_object_permission(self, request, view, obj):
        return True


class CanReadUser(permissions.BasePermission):
    def has_permission(
        self,
        request,
        view,
    ) -> bool:
        token: str = mock_get_token(
            request=request,
        )

        user_data: dict = settings.AUTH_TOKENS.get(token)
        return settings.READ_CLIENT_ROLE in user_data.get('permissions')

    def has_object_permission(self, request, view, obj):
        return True
