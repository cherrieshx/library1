import datetime
from django.test import TestCase
from catalog.forms import RenewBookForm

class RenewBookFormTest(TestCase):
    
    def test_renew_form_date_in_past(self):
        date = datetime.date.today() - datetime.timedelta(days=1)
        form = RenewBookForm(data={'renewal_date': date})
        self.assertFalse(form.is_valid())
        
    def test_renew_form_date_in_future_too_far(self):
        date = datetime.date.today() + datetime.timedelta(days=90)
        form = RenewBookForm(data={'renewal_date': date})
        self.assertFalse(form.is_valid())

