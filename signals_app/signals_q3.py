from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TestModel

@receiver(post_save, sender=TestModel)
def transaction_signal_handler(sender, instance, **kwargs):
    # Infinite recursion roknya sathi check
    if not instance.name.startswith('SignalCreated_'):
        print(f"[Signal] Creating second object inside signal...")
        TestModel.objects.create(name=f"SignalCreated_{instance.name}")
        print(f"[Signal] Second object created")

def test_same_transaction():
    print("=== Test 1: Successful Transaction ===")
    TestModel.objects.create(name="Test1_Normal")
    print(f"Objects count: {TestModel.objects.count()}")
    
    print("\n=== Test 2: Rollback Transaction ===")
    try:
        with transaction.atomic():
            TestModel.objects.create(name="Test2_Rollback")
            print(f"Inside transaction count: {TestModel.objects.count()}")
            raise Exception("Rolling back!")
    except Exception as e:
        print(f"Exception: {e}")
    
    print(f"After rollback count: {TestModel.objects.count()}")