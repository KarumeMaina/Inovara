"""Django view for the Inovara website forms (contact + pilot waitlist).

Wire up in urls.py:   path("api/contact/", contact, name="contact")
Settings needed:      EMAIL_* (SMTP), DEFAULT_FROM_EMAIL, and a working CACHES backend.
The site posts JSON to /api/contact/ (same domain). Always returns ok only after the email is queued.
"""
import json
import re

from django.core.cache import cache
from django.core.mail import EmailMessage
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

TO = ["hello@inovara.co.ke"]
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
FIELDS = ["name", "organisation", "interest", "budget", "product", "phone", "message"]


def clean(value, limit=2000):
    # Strip control characters and cap length so values cannot inject mail headers.
    return re.sub(r"[\r\n\t]+", " ", str(value or "")).strip()[:limit]


@csrf_exempt  # public form from a static page; protected by honeypot, rate limit and validation
@require_POST
def contact(request):
    try:
        data = json.loads(request.body or b"{}")
    except ValueError:
        return JsonResponse({"ok": False}, status=400)

    if data.get("website"):  # honeypot filled in: pretend success, send nothing
        return JsonResponse({"ok": True})

    ip = request.META.get("HTTP_X_FORWARDED_FOR", request.META.get("REMOTE_ADDR", "")).split(",")[0].strip()
    key = f"contact-form:{ip}"
    count = cache.get(key, 0)
    if count >= 5:  # max 5 submissions per IP per hour
        return JsonResponse({"ok": False, "error": "rate_limited"}, status=429)
    cache.set(key, count + 1, 3600)

    email = clean(data.get("email"), 200)
    if not EMAIL_RE.match(email) or not data.get("consent"):
        return JsonResponse({"ok": False, "error": "invalid"}, status=400)

    kind = {"waitlist": "Waitlist", "store": "Store request"}.get(data.get("type"), "Contact")
    lines = [f"{f.title()}: {clean(data.get(f), 4000 if f == 'message' else 200)}" for f in FIELDS if data.get(f)]
    body = f"Email: {email}\nConsent given: yes\n" + "\n".join(lines)
    EmailMessage(subject=f"[Inovara website] {kind} enquiry", body=body, to=TO, reply_to=[email]).send(fail_silently=False)
    return JsonResponse({"ok": True})
