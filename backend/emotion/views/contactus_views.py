import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.forms.models import model_to_dict

from emotion.models import ContactUs

from emotion.utils import jwt_decode, auth_user

# =============================== #
# ======== ContactUs API's ======= #
# =============================== #

@csrf_exempt
@require_http_methods(["POST"])
def add_contactus_view(request):
    try:
        data = json.loads(request.body)
        name = data.get('name')
        email = data.get('email')
        subject = data.get('subject')
        phone = data.get('phone')
        message = data.get('message')

        if not name or not email or not message:
            return JsonResponse({'success': False, 'message': 'Name, email, and message are required.'}, status=400)

        ContactUs.objects.create(name=name, email=email, message=message, phone=phone, subject=subject)
        return JsonResponse({'success': True, 'message': 'Message sent successfully.'}, status=200)
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=500)

