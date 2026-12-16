from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_http_methods

from .forms import ConsultationForm, SubmissionForm
from .services import RateLimited, submit


@sensitive_post_parameters()
@never_cache
@require_http_methods(["GET", "POST"])
def contact(request: HttpRequest, consultation: bool = False) -> HttpResponse:
    form_class = ConsultationForm if consultation else SubmissionForm
    form = form_class(
        request.POST if request.method == "POST" else None,
        initial={"service": request.GET.get("service", "")},
    )
    status = 200
    if form.is_bound and form.is_valid():
        try:
            submit(form, request.META.get("REMOTE_ADDR", "unknown"))
        except RateLimited:
            form.add_error(None, "Too many requests. Please try again in 15 minutes.")
            status = 429
        else:
            messages.success(
                request,
                "Your consultation request was received. The date is not yet confirmed."
                if consultation else "Thank you. We received your enquiry.",
            )
            route = "core:consultation" if consultation else "core:contact"
            return redirect(reverse(route) + "#result")
    context = {"title": "Request a consultation" if consultation else "Contact",
               "form": form, "consultation": consultation}
    return render(request, "inquiries/contact.html", context, status=status)