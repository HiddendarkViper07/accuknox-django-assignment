import time
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestModel

@receiver(post_save, sender=TestModel)
def synchronous_signal_handler(sender, instance, **kwargs):
    # Infinite recursion roknya sathi check
    if not instance.name.startswith('SignalCreated_'):
        print(f"[Signal] Started at: {time.strftime('%H:%M:%S')}")
        time.sleep(5)
        print(f"[Signal] Finished at: {time.strftime('%H:%M:%S')}")

def test_synchronous_signal():
    print(f"[Main] Before save: {time.strftime('%H:%M:%S')}")
    obj = TestModel(name="Test Sync")
    obj.save()
    print(f"[Main] After save: {time.strftime('%H:%M:%S')}")