from celery import shared_task
from config.settings import EMAIL_ACCOUNT
from django.core.mail import send_mail

from materials.models import Course, Subscription


@shared_task
def send_course_update(course_id):
    course = Course.objects.get(pk=course_id)
    subscriptions = Subscription.objects.filter(course=course, user__isnull=False)
    email_list = []
    for subscription in subscriptions:
        if subscription.user.email:
            email_list.append(subscription.user.email)
    if email_list:
        send_mail(
            f"Обновление курса {course.title}",
            f"Материалы курса {course.title} были обновлены.",
            EMAIL_ACCOUNT,
            email_list,
        )
