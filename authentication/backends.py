# -*- coding: utf-8 -*-

from django.contrib.auth import get_user_model
from mozilla_django_oidc.auth import OIDCAuthenticationBackend

User = get_user_model()


class JoinupOIDCBackend(OIDCAuthenticationBackend):
    def filter_users_by_claims(
        self,
        claims: dict,
    ) -> User | None:
        # Include custom data claims extraction logic. e.g:
        """
        email: str = claims.get('email')
        if not email:
            return self.UserModel.objects.none()

        client: Client = Client.objects.filter(
            user__email__iexact=email,
            user__is_active=True,
            user__is_staff=False,
            user__is_superuser=False,
        ).first()

        return self.UserModel.objects.none() if client is None else self.UserModel.objects.filter(id=client.user.id)
        """
        pass

    def create_user(
        self,
        claims: dict,
    ) -> User | None:
        # The users will be stored in the external provider so that we can
        # overwrite the default user creation on first login if you want to
        # use the Django user system too
        # If we're using this system we need to move the user creation logic from signals and serializers
        # and do that work in this method. e.g:
        """
        email: str = claims.get('email')
        if not Client.objects.filter(
            user__email__iexact=email,
            user__is_active=True,
            user__is_staff=False,
            user__is_superuser=False,
        ).exists():
            self.UserModels.objects.create(...)
        """
        pass
