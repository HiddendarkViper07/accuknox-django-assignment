import threading
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestModel

@receiver(post_save, sender=TestModel)
def same_thread_signal_handler(sender, instance, **kwargs):
    # Infinite recursion roknya sathi check
    if not instance.name.startswith('SignalCreated_'):
        print(f"[Signal] Thread ID: {threading.get_ident()}")
        print(f"[Signal] Thread Name: {threading.current_thread().name}")

def test_same_thread():
    print(f"[Main] Thread ID: {threading.get_ident()}")
    print(f"[Main] Thread Name: {threading.current_thread().name}")
    obj = TestModel(name="Test Thread")
    obj.save()