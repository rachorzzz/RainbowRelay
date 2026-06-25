#!/usr/bin/env bash
set -e

DEMO_EMAIL="demo@rainbowrelay.net"
DEMO_PASSWORD="rainbowrelay123"

echo ""
echo "  Installing dependencies..."
pip install -r requirements.txt --quiet

echo "  Running migrations..."
python manage.py migrate --run-syncdb -v 0

echo "  Creating demo user..."
python manage.py shell -c "
from django.contrib.auth.models import User
from core.models import UserProfile
u, created = User.objects.get_or_create(email='$DEMO_EMAIL', defaults={'username': '$DEMO_EMAIL'})
if created:
    u.set_password('$DEMO_PASSWORD')
    u.save()
    UserProfile.objects.get_or_create(user=u)
    print('  Demo user created.')
else:
    print('  Demo user already exists, skipping.')
"

echo ""
echo "┌─────────────────────────────────────────────┐"
echo "│           RainbowRelay — Ready               │"
echo "├─────────────────────────────────────────────┤"
echo "│  Demo login                                  │"
echo "│    Email:    $DEMO_EMAIL        │"
echo "│    Password: $DEMO_PASSWORD                  │"
echo "├─────────────────────────────────────────────┤"
echo "│  Start the server:                           │"
echo "│    python manage.py runserver                │"
echo "│                                              │"
echo "│  Then open: http://127.0.0.1:8000            │"
echo "└─────────────────────────────────────────────┘"
echo ""
