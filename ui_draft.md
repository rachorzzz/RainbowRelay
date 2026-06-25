# RainbowRelay — UI Requirements Draft

> Scope: Frontend/UI only. No backend, database, or auth implementation details.
> Functionality in the Django prototype can be simulated (hardcoded data, no real VPN).

---

## Visual Identity

**Target audience:** Gay and queer adults who want private, safe internet access.

**Design direction:** Premium-dark with Pride accents.
- Base: Deep navy (`#0D1117`) or near-black — signals trust and seriousness (like ProtonVPN), avoids feeling like a toy.
- Accent: Rainbow gradient (`#FF0018 → #FFA52C → #FFFF41 → #008018 → #0000F9 → #86007D`) — used selectively on CTAs, logo underline, active states, and decorative dividers. Never as a background.
- Supporting tones: white text, mid-grey subtext, a soft purple-blue (`#6C63FF`) for secondary highlights.
- Typography: Clean modern sans-serif (Inter or similar). Bold headings, regular body.
- Tone: Affirming and bold, not academic or corporate. Copy like "Your identity, your connection" — privacy framed as an act of self-determination.

---

## Pages

### 1. Landing Page (Public)

**Purpose:** Convert visitors to sign-ups.

**Sections:**
- **Navbar**
  - Logo (RainbowRelay wordmark with a small rainbow underline or flag icon)
  - Nav links: Features, Pricing, Locations
  - Buttons: Log In (ghost), Get Started (primary gradient CTA)

- **Hero**
  - Headline: Large, bold, 1–2 lines (e.g. "Private. Secure. Unapologetically You.")
  - Subheadline: 1–2 sentences about privacy for the queer community
  - Primary CTA button: "Get Started" (rainbow gradient)
  - Secondary link: "See how it works" → scrolls to features
  - Background: Dark with a subtle abstract gradient glow (purple/pink/blue) in the corner

- **Features Section**
  - 3–4 feature cards in a row:
    - WireGuard Protocol (speed icon)
    - No-log policy (lock icon)
    - Servers in 5 countries (globe icon)
    - Built for the community (rainbow icon)

- **Pricing Section** (see Pricing Page for card details — this is a preview with CTA)
  - Two cards: Basic and Pro, side by side
  - "Most Popular" badge on Pro
  - CTA per card: "Choose Basic" / "Choose Pro"

- **Locations Section**
  - Simple visual list or small map of 5 locations: Switzerland, United States, Canada, Germany, India
  - Flag icons + country names

- **Footer**
  - Logo, copyright, links: Privacy Policy, Terms of Service, Contact
  - Small Pride flag or rainbow bar at the very bottom edge

---

### 2. Sign Up Page

**Layout:** Centered card on dark background.

**Elements:**
- Heading: "Create your account"
- Social login buttons (stacked or side by side):
  - "Continue with Google" (Google icon, white/outlined button)
  - "Continue with Apple" (Apple icon, white/outlined button)
- Divider: "— or —"
- Form fields:
  - Email address
  - Password
  - Confirm password
- Submit button: "Create Account" (primary gradient)
- Footer link: "Already have an account? Log in"
- Note: No email verification UI needed for draft

---

### 3. Log In Page

**Layout:** Centered card on dark background.

**Elements:**
- Heading: "Welcome back"
- Social login buttons:
  - "Continue with Google"
  - "Continue with Apple"
- Divider: "— or —"
- Form fields:
  - Email address
  - Password
- Forgot password link (non-functional in draft)
- Submit button: "Log In" (primary gradient)
- Footer link: "Don't have an account? Sign up"

---

### 4. Plan Selection Page

**Shown after:** User navigates to pricing from the landing page, dashboard, or navbar. Not forced on sign-up.

**Layout:** Two plan cards, centered, side by side on desktop / stacked on mobile.

**Plan Cards:**

| Feature | Basic — $10/mo | Pro — $25/mo |
|---|---|---|
| WireGuard VPN | Yes | Yes |
| 5 server locations | Yes | Yes |
| Unlimited bandwidth | Yes | Yes |
| Simultaneous devices | 1 | 5 |
| Priority support | No | Yes |
| Early access to new servers | No | Yes |

- Pro card has a rainbow gradient border and a "Most Popular" badge.
- Each card has a "Select" button at the bottom.
- Link below cards: "Maybe later" → back to dashboard.

---

### 5. Location Selection Page

**Shown after:** Plan selected (or after login for returning users).

**Layout:** List of location cards or a simple dropdown selector with flag + country name.

**Locations:**
- Switzerland 🇨🇭
- United States 🇺🇸
- Canada 🇨🇦
- Germany 🇩🇪
- India 🇮🇳

**UI elements:**
- Each location shown as a selectable card with:
  - Flag emoji or SVG icon
  - Country name
  - Simulated status indicator (green dot = online)
- Selected location gets a highlighted border (rainbow gradient or primary color)
- "Connect to this location" button (primary CTA)

---

### 6. WireGuard Config Download Page

**Shown after:** Location selected.

**Layout:** Centered card.

**Elements:**
- Heading: "Your VPN configuration is ready"
- Summary: Selected plan + selected location displayed
- Download button: "Download WireGuard Config (.conf)" (primary CTA)
- Note text: "Open this file in the WireGuard app on your device."
- Secondary actions:
  - "Change location" link → back to location selection
  - "Go to dashboard" link

---

### 7. Dashboard (Post-Login, Returning Users)

**Layout:** Simple single-column or two-column layout with sidebar nav (or top nav).

**Sidebar / Nav items:**
- Overview
- Change Location
- Manage Plan
- Account Settings (non-functional in draft)
- Log Out

**Overview panel:**
- Current plan badge (Basic / Pro / No plan)
- Current selected location (flag + name, or "No location selected")
- "Download Config" button (primary CTA, disabled if no location selected)
- "Change Location" link

No usage stats, connection history, or any activity metadata — by design (no-log policy).

---

## Navigation Flow

```
Landing Page
    │
    ├── Log In ──────────────────────► Dashboard ◄──────────────────┐
    │                                     │                          │
    └── Sign Up ──────────────────────────┘                         │
                                          │                          │
                                     ┌────┴─────────────────┐        │
                                     │                       │        │
                              Pricing / Plan          Location        │
                              Selection Page          Selection       │
                                     │                    │           │
                                     └──────────┬─────────┘           │
                                                │                     │
                                        Config Download ──────────────┘
```

---

## Responsive Design Notes

- Mobile-first layout. All pages must work on 375px width and up.
- Cards stack vertically on mobile.
- Navbar collapses to a hamburger menu on mobile.
- Pricing table becomes stacked cards on mobile.

---

## CSS Framework

**Tailwind CSS** — utility-first, pairs well with Django templates, easy to achieve the dark theme + gradient accents without writing custom CSS from scratch. Will use the CDN play script for the prototype (no build step needed).

---

## Django Prototype Notes

- All plan/location data hardcoded in views or template context — no database needed for draft.
- Auth can use Django's built-in `django.contrib.auth` with session login; social login buttons are non-functional stubs in draft.
- WireGuard config download serves a static `.conf` file as a file attachment (simulated).
- No payment flow needed for draft — plan selection just sets a session variable.
