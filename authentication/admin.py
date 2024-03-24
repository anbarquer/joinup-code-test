# -*- coding: utf-8 -*-

from django.contrib import admin

from authentication.models import Client


class ClientAdmin(admin.ModelAdmin):
    search_fields = (
        'user__email',
    )
    list_display = (
        'get_first_name',
        'get_last_name',
        'get_email',
        'get_phone',
        'get_hobbies',
        'get_is_email_validated',
        'get_is_phone_validated',
    )

    @admin.display(description='First name', ordering='user__first_name')
    def get_first_name(self, obj):
        return obj.user.first_name

    @admin.display(description='Last name', ordering='user__last_name')
    def get_last_name(self, obj):
        return obj.user.last_name

    @admin.display(description='Email', ordering='user__email')
    def get_email(self, obj):
        return obj.user.email

    @admin.display(description='Phone', ordering='phone')
    def get_phone(self, obj):
        return obj.phone

    @admin.display(description='Hobbies')
    def get_hobbies(self, obj):
        return obj.hobbies

    @admin.display(description='Email validated', ordering='is_email_validated')
    def get_is_email_validated(self, obj):
        return obj.is_email_validated

    @admin.display(description='Phone validated', ordering='is_phone_validated')
    def get_is_phone_validated(self, obj):
        return obj.is_phone_validated


admin.site.register(Client, ClientAdmin)
