from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from .models import WhatsAppMessage
from django.shortcuts import render, get_object_or_404, redirect
import json
import random
import string

@csrf_exempt
def webhook_receiver(request):
    """
    Simula el webhook que recibiría mensajes de Twilio/Meta
    """
    if request.method == 'POST':
        try:
            # Simular datos de WhatsApp
            data = json.loads(request.body)
            
            # Crear mensaje simulado
            message = WhatsAppMessage.objects.create(
                message_id=''.join(random.choices(string.digits, k=16)),
                from_number=data.get('from', '+1234567890'),
                message_text=data.get('body', 'Mensaje de prueba'),
                status='received'
            )
            
            return JsonResponse({'status': 'success', 'message_id': message.message_id})
        
        except Exception as e:
            return JsonResponse({'status': 'error', 'error': str(e)})
    
    return JsonResponse({'status': 'method not allowed'})

def dashboard(request):
    """Vista principal del dashboard"""
    messages = WhatsAppMessage.objects.all().order_by('-timestamp')
    return render(request, 'messages/dashboard.html', {'messages': messages})

def reply_to_message(request, message_id):
    """Vista para responder mensajes"""
    message = get_object_or_404(WhatsAppMessage, id=message_id)
    
    if request.method == 'POST':
        response_text = request.POST.get('response')
        message.response = response_text
        message.status = 'replied'
        message.save()
        return redirect('dashboard')
    
    return render(request, 'messages/reply_form.html', {'message': message})