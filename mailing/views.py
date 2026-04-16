from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import (CreateView, DeleteView, DetailView, ListView,
                                  UpdateView)

from mailing.forms import MessageForm, NewsletterForm, SubscriberForm
from mailing.models import Attempt, Message, Newsletter, Subscriber
from mailing.services import send_newsletter


# _________________________________________Subscriber________________________________________________
class SubscriberCreateView(LoginRequiredMixin, CreateView):
    model = Subscriber
    form_class = SubscriberForm
    template_name = "mailing/form.html"
    success_url = reverse_lazy("mailing:subscriber_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["back_url"] = reverse_lazy("mailing:subscriber_list")
        return context


class SubscriberUpdateView(LoginRequiredMixin, UpdateView):
    model = Subscriber
    form_class = SubscriberForm
    template_name = "mailing/form.html"
    success_url = reverse_lazy("mailing:subscriber_list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["back_url"] = reverse_lazy("mailing:subscriber_list")
        return context


class SubscriberListView(LoginRequiredMixin, ListView):
    model = Subscriber
    template_name = "mailing/subscriber_list.html"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="managers").exists() or user.is_staff:
            return Subscriber.objects.all()
        return Subscriber.objects.filter(owner=user)


class SubscriberDetailView(LoginRequiredMixin, DetailView):
    model = Subscriber
    template_name = "mailing/subscriber_detail.html"


class SubscriberDeleteView(LoginRequiredMixin, DeleteView):
    model = Subscriber
    template_name = "mailing/subscriber_delete_confirm.html"
    success_url = reverse_lazy("mailing:subscriber_list")


# ________________________________________Message________________________________________________


class MessageCreateView(LoginRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = "mailing/form.html"
    success_url = reverse_lazy("mailing:message_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["back_url"] = reverse_lazy("mailing:message_list")
        return context


class MessageUpdateView(LoginRequiredMixin, UpdateView):
    model = Message
    form_class = MessageForm
    template_name = "mailing/form.html"
    success_url = reverse_lazy("mailing:message_list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["back_url"] = reverse_lazy("mailing:message_list")
        return context


class MessageListView(LoginRequiredMixin, ListView):
    model = Message
    template_name = "mailing/message_list.html"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="managers").exists() or user.is_staff:
            return Message.objects.all()
        return Message.objects.filter(owner=user)


class MessageDetailView(LoginRequiredMixin, DetailView):
    model = Message
    template_name = "mailing/message_detail.html"


class MessageDeleteView(LoginRequiredMixin, DeleteView):
    model = Message
    template_name = "mailing/message_delete_confirm.html"
    success_url = reverse_lazy("mailing:message_list")


# __________________________________________Newsletter________________________________________________


class NewsletterCreateView(LoginRequiredMixin, CreateView):
    model = Newsletter
    form_class = NewsletterForm
    template_name = "mailing/form.html"
    success_url = reverse_lazy("mailing:newsletter_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["back_url"] = reverse_lazy("mailing:newsletter_list")
        return context


class NewsletterUpdateView(LoginRequiredMixin, UpdateView):
    model = Newsletter
    form_class = NewsletterForm
    template_name = "mailing/form.html"
    success_url = reverse_lazy("mailing:newsletter_list")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["back_url"] = reverse_lazy("mailing:newsletter_list")
        return context


class NewsletterListView(LoginRequiredMixin, ListView):
    model = Newsletter
    template_name = "mailing/newsletter_list.html"

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name="managers").exists() or user.is_staff:
            return Newsletter.objects.all()
        return Newsletter.objects.filter(owner=user)


class NewsletterDetailView(LoginRequiredMixin, DetailView):
    model = Newsletter
    template_name = "mailing/newsletter_detail.html"


class NewsletterDeleteView(LoginRequiredMixin, DeleteView):
    model = Newsletter
    template_name = "mailing/newsletter_delete_confirm.html"
    success_url = reverse_lazy("mailing:newsletter_list")


def send_mail(request, pk):
    newsletter = get_object_or_404(Newsletter, pk)
    send_newsletter(newsletter)
    return redirect("newsletter_list.html")


class NewsletterSendView(View):
    def post(self, request, pk):
        newsletter = get_object_or_404(Newsletter, pk=pk)
        send_newsletter(newsletter)
        return redirect("mailing:newsletter_list")


# _______________________________________________Home________________________________________________


class HomeView(ListView):
    model = Newsletter
    template_name = "mailing/home.html"
    context_object_name = "latest_newsletters"

    def get_queryset(self):
        return Newsletter.objects.all().order_by("-id")[:5]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_newsletters"] = Newsletter.objects.count()
        context["active_newsletters"] = Newsletter.objects.filter(
            status="started"
        ).count()
        context["total_subscribers"] = (
            Subscriber.objects.values("email").distinct().count()
        )
        context["successful_attempts"] = Attempt.objects.filter(
            status="successful"
        ).count()
        return context


# _______________________________________________Attempt________________________________________________


class AttemptView(LoginRequiredMixin, ListView):
    model = Attempt
    template_name = "mailing/attempt_list.html"
    context_object_name = "attempts"

    def get_queryset(self):
        if self.request.user.is_staff:
            return Attempt.objects.all().order_by("-date")
        return Attempt.objects.filter(newsletter__owner=self.request.user).order_by(
            "-date"
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        queryset = self.get_queryset()
        context["total_attempts"] = queryset.count()
        context["success_attempts"] = queryset.filter(status="successful").count()
        context["failure_attempts"] = queryset.filter(status="unsuccessful").count()

        return context
