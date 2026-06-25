from django.db import models
from django.contrib.auth.models import User


LOCATIONS = [
    ('ch', 'Switzerland'),
    ('us', 'United States'),
    ('ca', 'Canada'),
    ('de', 'Germany'),
    ('in', 'India'),
]

PLANS = [
    ('basic', 'Basic'),
    ('pro', 'Pro'),
]


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    plan = models.CharField(max_length=10, choices=PLANS, blank=True, default='')
    location = models.CharField(max_length=2, choices=LOCATIONS, blank=True, default='')

    def __str__(self):
        return f'{self.user.email} — {self.plan or "no plan"}'
