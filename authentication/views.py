# -*- coding: utf-8 -*-

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from authentication.permissions import CanCreateUser, CanReadUser
from authentication.serializers import ClientSerializer, ProfileSerializer
from authentication.permissions import mock_get_token
from authentication.models import Client
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()


class Signup(APIView):
    permission_classes = (CanCreateUser,)

    def post(
        self,
        request,
    ) -> Response:

        serializer = ClientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                data=serializer.data,
                status=status.HTTP_201_CREATED,
            )

        return Response(
            data=serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )


class Profile(APIView):
    permission_classes = (CanReadUser,)

    def get(
        self,
        request,
    ) -> Response:
        token: str = mock_get_token(
            request=request,
        )

        client = Client.objects.get(
            user=User.objects.filter(
                email__iexact=settings.AUTH_TOKENS.get(token).get('email'),
                is_active=True,
            ).first()
        )

        serializer = ProfileSerializer(client)
        return Response(
            data=serializer.data,
            status=status.HTTP_200_OK,
        )


