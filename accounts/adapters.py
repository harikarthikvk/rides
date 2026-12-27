from allauth.core.exceptions import ImmediateHttpResponse
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.contrib import messages
from django.shortcuts import redirect

class BitsAdapter(DefaultSocialAccountAdapter):
    def pre_social_login(self, request, sociallogin):
        email = sociallogin.user.email
        if email:
            email = email.lower()
            if not email.endswith("@pilani.bits-pilani.ac.in"):
                messages.error(request, "Only offical pilani emails are allowed.")
                raise ImmediateHttpResponse(redirect("account_login"))