from django.urls import path

from mailing.apps import MailingConfig
from mailing.views import (AttemptView, HomeView, MessageCreateView,
                           MessageDeleteView, MessageDetailView,
                           MessageListView, MessageUpdateView,
                           NewsletterCreateView, NewsletterDeleteView,
                           NewsletterDetailView, NewsletterListView,
                           NewsletterSendView, NewsletterUpdateView,
                           SubscriberCreateView, SubscriberDeleteView,
                           SubscriberDetailView, SubscriberListView,
                           SubscriberUpdateView)

app_name = MailingConfig.name

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path(
        "subscriber_create/", SubscriberCreateView.as_view(), name="subscriber_create"
    ),
    path("subscriber_list/", SubscriberListView.as_view(), name="subscriber_list"),
    path(
        "subscriber_update/<int:pk>/",
        SubscriberUpdateView.as_view(),
        name="subscriber_update",
    ),
    path(
        "subscriber_delete/<int:pk>/",
        SubscriberDeleteView.as_view(),
        name="subscriber_delete",
    ),
    path(
        "subscriber_detail/<int:pk>/",
        SubscriberDetailView.as_view(),
        name="subscriber_detail",
    ),
    path("message_create", MessageCreateView.as_view(), name="message_create"),
    path(
        "message_update/<int:pk>/", MessageUpdateView.as_view(), name="message_update"
    ),
    path(
        "message_delete/<int:pk>/", MessageDeleteView.as_view(), name="message_delete"
    ),
    path(
        "message_detail/<int:pk>/", MessageDetailView.as_view(), name="message_detail"
    ),
    path("message_list/", MessageListView.as_view(), name="message_list"),
    path(
        "newsletter_create/", NewsletterCreateView.as_view(), name="newsletter_create"
    ),
    path(
        "newsletter_update/<int:pk>/",
        NewsletterUpdateView.as_view(),
        name="newsletter_update",
    ),
    path(
        "newsletter_delete/<int:pk>/",
        NewsletterDeleteView.as_view(),
        name="newsletter_delete",
    ),
    path(
        "newsletter_detail/<int:pk>/",
        NewsletterDetailView.as_view(),
        name="newsletter_detail",
    ),
    path("newsletter_list/", NewsletterListView.as_view(), name="newsletter_list"),
    path("attempt_list/", AttemptView.as_view(), name="attempt_list"),
    path("send/<int:pk>/", NewsletterSendView.as_view(), name="newsletter_send"),
]
