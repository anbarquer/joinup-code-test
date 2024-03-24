# -*- coding: utf-8 -*-

import phonenumbers
from django.contrib.auth import get_user_model
from django.db import transaction
from phonenumbers.phonenumberutil import NumberParseException
from rest_framework import serializers

from authentication.models import Client

User = get_user_model()


class ProfileSerializer(serializers.ModelSerializer):
    first_name = serializers.CharField(source='user.first_name')
    last_name = serializers.CharField(source='user.last_name')
    email = serializers.CharField(source='user.email')

    class Meta:
        model = Client
        fields = (
            'first_name',
            'last_name',
            'email',
            'phone',
            'hobbies',
            'is_email_validated',
            'is_phone_validated',
        )


class ClientSerializer(serializers.ModelSerializer):
    first_name = serializers.CharField(source='user.first_name')
    last_name = serializers.CharField(source='user.last_name')
    email = serializers.CharField(source='user.email')

    class Meta:
        model = Client
        fields = (
            'first_name',
            'last_name',
            'email',
            'phone',
            'hobbies',
        )

    def validate_phone(
        self,
        data,
    ):

        try:
            phone_number = phonenumbers.parse(data)
            if not phonenumbers.is_valid_number(phone_number):
                raise serializers.ValidationError(
                    f'Phone {phone_number.raw_input} does not have a correct format'
                )
        except NumberParseException:
            raise serializers.ValidationError(
                f'Phone {data} does not have a correct format'
            )

        return data

    def validate_email(
        self,
        data,
    ):
        if Client.objects.filter(
            user__email__iexact=data,
            user__is_active=True,
            user__is_staff=False,
            user__is_superuser=False,
        ).exists():
            raise serializers.ValidationError(
                f'User {data} already registered'
            )

        return data

    def create(
        self,
        validated_data,
    ):
        with transaction.atomic():
            user = User.objects.create(
                first_name=validated_data.get('user').get('first_name'),
                last_name=validated_data.get('user').get('last_name'),
                email=validated_data.get('user').get('email'),
            )
            user.save()

            client = Client.objects.create(
                user=user,
                phone=validated_data['phone'],
                hobbies=validated_data['hobbies'],
            )

            client.save()

        return client
