from django.core.management.base import BaseCommand
from signals_app.rectangle import Rectangle
from signals_app.signals_q1 import test_synchronous_signal
from signals_app.signals_q2 import test_same_thread
from signals_app.signals_q3 import test_same_transaction

class Command(BaseCommand):
    help = 'Test Django signals and Rectangle class'
    
    def handle(self, *args, **kwargs):
        # Test Rectangle Class
        self.stdout.write("=" * 50)
        self.stdout.write("RECTANGLE CLASS TEST")
        self.stdout.write("=" * 50)
        rect = Rectangle(length=10, width=5)
        for item in rect:
            self.stdout.write(str(item))
        
        # Test Question 1: Synchronous
        self.stdout.write("\n" + "=" * 50)
        self.stdout.write("QUESTION 1: SYNCHRONOUS SIGNALS")
        self.stdout.write("=" * 50)
        test_synchronous_signal()
        
        # Test Question 2: Same Thread
        self.stdout.write("\n" + "=" * 50)
        self.stdout.write("QUESTION 2: SAME THREAD")
        self.stdout.write("=" * 50)
        test_same_thread()
        
        # Test Question 3: Same Transaction
        self.stdout.write("\n" + "=" * 50)
        self.stdout.write("QUESTION 3: SAME TRANSACTION")
        self.stdout.write("=" * 50)
        test_same_transaction()