from django.db import models

class WhatsAppMessage(models.Model):
    STATUS_CHOICES = [
        ('received', 'Recibido'),
        ('read', 'Leído'),
        ('replied', 'Respondido'),
    ]
    
    message_id = models.CharField(max_length=100, unique=True)
    from_number = models.CharField(max_length=20)
    message_text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='received')
    response = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.from_number}: {self.message_text[:50]}"