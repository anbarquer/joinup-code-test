# -*- coding: utf-8 -*-

import uuid

from django.contrib.auth import get_user_model
from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver

from authentication.comms import send_register_email, send_register_sms
from authentication.models import Client

User = get_user_model()


@receiver(pre_save, sender=User)
def randomize_username_and_set_passwd(
    sender,
    instance,
    **kwargs,
):
    if not instance.username and not instance.password:
        username, passwd = uuid.uuid4().hex, uuid.uuid4().hex
        instance.username = username
        instance.set_password(passwd)


@receiver(post_save, sender=User)
def send_email_on_register(
    sender,
    instance,
    created,
    **kwargs,
):
    if created:
        send_register_email(
            email=instance.email,
        )


@receiver(post_save, sender=Client)
def send_sms_on_register(
    sender,
    instance,
    created,
    **kwargs,
):
    if created:
        send_register_sms(
            phone=instance.phone,
        )
