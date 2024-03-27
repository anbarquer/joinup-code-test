# -*- coding: utf-8 -*-

import logging

from django.conf import settings
from django.core.mail import send_mail
import time
from celery import shared_task

from sms import send_sms

logger = logging.getLogger('gunicorn.error')


def mock_long_running_process(
) -> None:
    time.sleep(10)


@shared_task
def send_register_email(
    email: str,
) -> None:
    logger.debug('Sending register email to %s...' % email)

    mock_long_running_process()

    send_mail(
        subject=settings.EMAIL_SUBJECT,
        message=settings.EMAIL_MESSAGE,
        from_email=settings.EMAIL_FROM_ADDR,
        recipient_list=[
            email,
        ],
    )

    logger.debug('SUCCESS. Email sent to %s' % email)


@shared_task
def send_register_sms(
    phone: str,
) -> None:
    logger.debug('Sending SMS message to %s...' % phone)

    mock_long_running_process()

    send_sms(
        body=settings.SMS_MESSAGE,
        originator=settings.SMS_ORIGINATOR,
        recipients=[
            phone,
        ],
    )
    logger.debug('SUCCESS. SMS sent to %s' % phone)
