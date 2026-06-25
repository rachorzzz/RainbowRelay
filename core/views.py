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


GUIDE_PLATFORMS = [
    {
        'id': 'mac',
        'name': 'macOS',
        'icon': '',
        'subtitle': 'macOS 11 Big Sur and later',
        'download_url': 'https://apps.apple.com/us/app/wireguard/id1451685025',
        'steps': [
            {
                'title': 'Download your config file',
                'desc': 'Go to the RainbowRelay config page, select a server location, and download your .conf file.',
                'code': None, 'note': None,
            },
            {
                'title': 'Install WireGuard',
                'desc': 'Download WireGuard from the Mac App Store using the button below.',
                'code': None, 'note': None,
            },
            {
                'title': 'Import your config',
                'desc': 'Open WireGuard, click the "+" button at the bottom left, then choose "Import tunnel(s) from file…" and select your .conf file.',
                'code': None, 'note': None,
            },
            {
                'title': 'Activate the tunnel',
                'desc': 'Click the toggle next to your new tunnel to connect. The status will show "Active" when connected.',
                'code': None, 'note': 'macOS may ask for VPN permission the first time — click Allow.',
            },
            {
                'title': 'Disconnect',
                'desc': 'Click the same toggle to deactivate the tunnel whenever you want to disconnect.',
                'code': None, 'note': None,
            },
        ],
    },
    {
        'id': 'windows',
        'name': 'Windows',
        'icon': '🪟',
        'subtitle': 'Windows 10 and later',
        'download_url': 'https://download.wireguard.com/windows-client/wireguard-installer.exe',
        'steps': [
            {
                'title': 'Download your config file',
                'desc': 'Go to the RainbowRelay config page, select a server location, and download your .conf file.',
                'code': None, 'note': None,
            },
            {
                'title': 'Install WireGuard',
                'desc': 'Download and run the WireGuard installer using the button below.',
                'code': None, 'note': None,
            },
            {
                'title': 'Import your config',
                'desc': 'Open WireGuard, click "Add Tunnel" → "Import tunnel(s) from file…" and select your .conf file.',
                'code': None, 'note': None,
            },
            {
                'title': 'Activate the tunnel',
                'desc': 'Select the tunnel in the list and click "Activate". The status indicator will turn green when connected.',
                'code': None, 'note': 'Windows may show a UAC prompt — click Yes to allow the VPN adapter to be created.',
            },
            {
                'title': 'Disconnect',
                'desc': 'Select the tunnel and click "Deactivate" to disconnect.',
                'code': None, 'note': None,
            },
        ],
    },
    {
        'id': 'linux',
        'name': 'Linux',
        'icon': '🐧',
        'subtitle': 'Ubuntu, Debian, Fedora, Arch and others',
        'download_url': None,
        'steps': [
            {
                'title': 'Download your config file',
                'desc': 'Go to the RainbowRelay config page, select a server location, and download your .conf file.',
                'code': None, 'note': None,
            },
            {
                'title': 'Install WireGuard',
                'desc': 'Install WireGuard tools using your package manager.',
                'code': [
                    '# Ubuntu / Debian',
                    'sudo apt install wireguard',
                    '',
                    '# Fedora',
                    'sudo dnf install wireguard-tools',
                    '',
                    '# Arch',
                    'sudo pacman -S wireguard-tools',
                ],
                'note': None,
            },
            {
                'title': 'Copy your config',
                'desc': 'Move the downloaded config to the WireGuard directory.',
                'code': [
                    'sudo cp ~/Downloads/rainbowrelay-XX.conf /etc/wireguard/wg0.conf',
                    'sudo chmod 600 /etc/wireguard/wg0.conf',
                ],
                'note': 'Replace rainbowrelay-XX.conf with your actual filename.',
            },
            {
                'title': 'Connect',
                'desc': 'Bring the tunnel up with wg-quick.',
                'code': ['sudo wg-quick up wg0'],
                'note': None,
            },
            {
                'title': 'Disconnect',
                'desc': 'Bring the tunnel back down when done.',
                'code': ['sudo wg-quick down wg0'],
                'note': None,
            },
            {
                'title': '(Optional) Auto-connect on boot',
                'desc': 'Enable the systemd service to connect automatically at startup.',
                'code': ['sudo systemctl enable --now wg-quick@wg0'],
                'note': None,
            },
        ],
    },
    {
        'id': 'android',
        'name': 'Android',
        'icon': '🤖',
        'subtitle': 'Android 5.0 and later',
        'download_url': 'https://play.google.com/store/apps/details?id=com.wireguard.android',
        'steps': [
            {
                'title': 'Download your config file',
                'desc': 'On your phone, open the RainbowRelay config page in a browser, select a location, and download the .conf file.',
                'code': None, 'note': None,
            },
            {
                'title': 'Install WireGuard',
                'desc': 'Install the WireGuard app from Google Play using the button below.',
                'code': None, 'note': None,
            },
            {
                'title': 'Import your config',
                'desc': 'Open the WireGuard app, tap the "+" button, then choose "Import from file or archive" and select your .conf file.',
                'code': None, 'note': None,
            },
            {
                'title': 'Connect',
                'desc': 'Tap the toggle next to your tunnel to connect. Android will ask for VPN permission the first time.',
                'code': None, 'note': 'Tap "OK" on the VPN connection request dialog to allow it.',
            },
            {
                'title': 'Disconnect',
                'desc': 'Tap the toggle again to disconnect.',
                'code': None, 'note': None,
            },
        ],
    },
    {
        'id': 'ios',
        'name': 'iOS',
        'icon': '📱',
        'subtitle': 'iPhone and iPad, iOS 15 and later',
        'download_url': 'https://apps.apple.com/us/app/wireguard/id1441195209',
        'steps': [
            {
                'title': 'Download your config file',
                'desc': 'On your iPhone or iPad, open the RainbowRelay config page in Safari, select a location, and download the .conf file.',
                'code': None, 'note': None,
            },
            {
                'title': 'Install WireGuard',
                'desc': 'Install the WireGuard app from the App Store using the button below.',
                'code': None, 'note': None,
            },
            {
                'title': 'Import your config',
                'desc': 'Open the WireGuard app, tap the "+" button, then choose "Create from file or archive". Locate your downloaded .conf file using the Files app.',
                'code': None, 'note': None,
            },
            {
                'title': 'Connect',
                'desc': 'Tap the toggle next to your tunnel. iOS will prompt you to add a VPN configuration.',
                'code': None, 'note': 'Tap "Allow" when iOS asks permission to add a VPN configuration. You may need to authenticate with Face ID or your passcode.',
            },
            {
                'title': 'Disconnect',
                'desc': 'Tap the toggle again, or go to Settings → VPN and turn it off.',
                'code': None, 'note': None,
            },
        ],
    },
]


def guide(request):
    platform_ids = [p['id'] for p in GUIDE_PLATFORMS]
    return render(request, 'core/guide.html', {
        'platforms': GUIDE_PLATFORMS,
        'platform_ids': platform_ids,
    })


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
def config_download(request):  # noqa: C901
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
        'platforms': GUIDE_PLATFORMS,
        'platform_ids': [p['id'] for p in GUIDE_PLATFORMS],
    })
