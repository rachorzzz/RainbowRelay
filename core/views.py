from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import UserProfile, LOCATIONS, PLANS

LOCATION_FLAGS = {
    'ch': '🇨🇭',
    'us': '🇺🇸',
    'ca': '🇨🇦',
    'de': '🇩🇪',
    'in': '🇮🇳',
}

PLAN_FEATURES = {
    'basic': {
        'name': 'Basic',
        'price': '$10',
        'period': 'per month',
        'features': [
            ('WireGuard VPN', True),
            ('5 server locations', True),
            ('Unlimited bandwidth', True),
            ('Simultaneous devices', '1'),
            ('Priority support', False),
            ('Early server access', False),
        ],
    },
    'pro': {
        'name': 'Pro',
        'price': '$25',
        'period': 'per month',
        'features': [
            ('WireGuard VPN', True),
            ('5 server locations', True),
            ('Unlimited bandwidth', True),
            ('Simultaneous devices', '5'),
            ('Priority support', True),
            ('Early server access', True),
        ],
    },
}


def get_or_create_profile(user):
    profile, _ = UserProfile.objects.get_or_create(user=user)
    return profile


FEATURES = [
    ('⚡', 'WireGuard Protocol', 'Blazing fast, modern VPN protocol trusted by security experts worldwide.'),
    ('🔒', 'No-Log Policy', 'We keep zero activity logs. Your browsing is your business, full stop.'),
    ('🌍', 'Servers in 5 Countries', 'Switzerland, US, Canada, Germany, and India — more coming soon.'),
    ('🏳️‍🌈', 'Built for the Community', 'Created by and for queer people. Your safety is the product.'),
]

LOCATION_LIST = [
    ('🇨🇭', 'Switzerland'),
    ('🇺🇸', 'United States'),
    ('🇨🇦', 'Canada'),
    ('🇩🇪', 'Germany'),
    ('🇮🇳', 'India'),
]


def landing(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'core/landing.html', {
        'plans': PLAN_FEATURES,
        'features': FEATURES,
        'locations': LOCATION_LIST,
    })


@login_required
def dashboard(request):
    profile = get_or_create_profile(request.user)
    location_name = dict(LOCATIONS).get(profile.location, '')
    location_flag = LOCATION_FLAGS.get(profile.location, '')
    plan_name = dict(PLANS).get(profile.plan, '')
    return render(request, 'core/dashboard.html', {
        'profile': profile,
        'location_name': location_name,
        'location_flag': location_flag,
        'plan_name': plan_name,
    })


@login_required
def pricing(request):
    profile = get_or_create_profile(request.user)
    if request.method == 'POST':
        plan = request.POST.get('plan')
        if plan in dict(PLANS):
            profile.plan = plan
            profile.save()
        return redirect('dashboard')
    return render(request, 'core/pricing.html', {
        'plans': PLAN_FEATURES,
        'current_plan': profile.plan,
    })


@login_required
def location_select(request):
    profile = get_or_create_profile(request.user)
    if request.method == 'POST':
        location = request.POST.get('location')
        if location in dict(LOCATIONS):
            profile.location = location
            profile.save()
        return redirect('config_download')
    locations = [
        {'code': code, 'name': name, 'flag': LOCATION_FLAGS[code]}
        for code, name in LOCATIONS
    ]
    return render(request, 'core/location_select.html', {
        'locations': locations,
        'current_location': profile.location,
    })


@login_required
def config_download(request):
    profile = get_or_create_profile(request.user)
    location_name = dict(LOCATIONS).get(profile.location, '')
    location_flag = LOCATION_FLAGS.get(profile.location, '')

    if request.method == 'POST' and profile.location:
        config = f"""[Interface]
PrivateKey = SIMULATED_PRIVATE_KEY_REPLACE_ME
Address = 10.0.0.2/32
DNS = 1.1.1.1

[Peer]
PublicKey = SIMULATED_SERVER_PUBLIC_KEY
Endpoint = {profile.location}.vpn.rainbowrelay.net:51820
AllowedIPs = 0.0.0.0/0, ::/0
PersistentKeepalive = 25
"""
        response = HttpResponse(config, content_type='text/plain')
        response['Content-Disposition'] = f'attachment; filename="rainbowrelay-{profile.location}.conf"'
        return response

    return render(request, 'core/config_download.html', {
        'profile': profile,
        'location_name': location_name,
        'location_flag': location_flag,
    })
