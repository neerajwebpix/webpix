"""Homepage for design D. Copy is the live homepage's, lightly edited; every figure is from the owner's records."""
import re
from bs4 import BeautifulSoup
from lib import (C, esc, icon, wa, page, URGENT, SHORT_TERM, SERVICES_HUB, PRICING, contact_line, LIVE)
from seo_map import MAP

LIVE_WA = ('https://wa.me/+918920986080?text=Hello%2C%20I%20need%20temporary%20Internet/Wi-Fi%20%26%20CCTV%20services%20for%20an%20event.'
           '%0APlease%20share%20availability%20and%20quotation.%0A%0ADate%3A%20%5BDate%5D%20%7C%20Location%3A%20%5BVenue/City%5D%20%7C%20'
           'Guests%3A%20%5BNo.%5D%20%7C%20Duration%3A%20%5BHours/Days%5D')

EV = C.EV
SVC = {
    'net': '/services/dedicated-internet-bandwidth-for-events-across-india',
    'wifi': '/services/temporary-internet-leased-line-event-wifi-india',
    'ap': '/services/temporary-internet-event-wifi-access-points-india',
    'lan': '/services/temporary-internet-event-wifi-network-design-india',
    'cctv': '/services/4k-cctv-surveillance-for-events-across-india',
    'crew': '/services/temporary-internet-event-wifi-in-house-engineers-india',
    'managed': '/services/managed-event-wifi-wired-lan-deployment-india',
}


def plan_svg(ctx):
    aps = [(230, 190), (385, 178), (540, 190), (230, 318), (385, 318), (540, 318), (200, 432)]
    cov = ''.join(f'<circle class="cov" style="--i:{i}" cx="{x}" cy="{y}" r="82"/>' for i, (x, y) in enumerate(aps))
    apd = ''.join(f'<g class="ap"><circle cx="{x}" cy="{y}" r="8"/><circle cx="{x}" cy="{y}" r="2.6" class="ap-dot"/></g>' for x, y in aps)
    runs = ('M160 104H230V182 M160 104H385V170 M160 104H540V182 M160 112H214V310 M160 112H385V310 '
            'M160 112H540V310 M118 140V432H192')
    seats = ''.join(f'<rect x="{bx}" y="{160 + r * 22}" width="234" height="9" rx="1"/>' for bx in (112, 418) for r in range(8))
    cams = [((84, 476), (84, 476, 230, 380, 160, 340)), ((688, 476), (688, 476, 540, 380, 612, 340)),
            ((385, 488), (385, 488, 330, 400, 440, 400)), ((688, 66), (688, 66, 560, 150, 520, 92))]
    cam = ''.join(f'<path class="fov" d="M{x1} {y1}L{x2} {y2}L{x3} {y3}Z"/><rect class="cam" x="{cx-8}" y="{cy-5}" width="16" height="10"/>'
                  for (cx, cy), (x1, y1, x2, y2, x3, y3) in cams)
    grid = ''.join(f'<path class="grid-l" d="M{x} 0V540"/>' for x in range(-60, 900, 40)) + \
           ''.join(f'<path class="grid-l" d="M-70 {y}H890"/>' for y in range(20, 540, 40))

    def call(x, y, tx, ty, text, href, anchor='start'):
        return (f'<a href="{esc(ctx.href(href))}" class="callout"><path d="M{x} {y}L{tx} {ty}" class="leader"/>'
                f'<circle cx="{x}" cy="{y}" r="3" class="leader-dot"/>'
                f'<text x="{tx + (6 if anchor == "start" else -6)}" y="{ty + 4}" text-anchor="{anchor}">{text}</text></a>')

    return f"""<svg class="plan-svg" viewBox="-70 0 960 540" role="img" aria-labelledby="plan-t plan-d">
<title id="plan-t">Typical hall layout with a temporary internet line, event WiFi and CCTV</title>
<desc id="plan-d">A dedicated fibre line and an RF backup link enter a core rack with the firewall, an on-site Ruckus ZoneDirector controller and switches. Cabled access points cover the seating, the stage and registration, and cameras cover the entrances and the stage.</desc>
<g>{grid}</g>
<g class="cov-layer">{cov}</g>
<path class="fibre" pathLength="1" d="M-64 104H112"/>
<path class="rf" d="M40 26L112 82"/>
<g class="mast"><path d="M40 34V16"/><path d="M32 13a11 11 0 0 1 16 0"/><path d="M35.5 9a15 15 0 0 1 9 0" opacity=".6"/></g>
<g class="walls"><path d="M60 40H720V500H440 M330 500H60V40"/><path class="door" d="M330 500a28 28 0 0 1 28-28M440 500a28 28 0 0 0-28-28"/></g>
<rect x="250" y="56" width="270" height="62" fill="rgba(255,255,255,.05)" class="stage"/>
<text x="385" y="93" text-anchor="middle" class="lbl">Stage</text>
<g class="seats">{seats}</g>
<rect x="120" y="446" width="150" height="26" class="desk"/><text x="195" y="463" text-anchor="middle" class="lbl-s">REGISTRATION</text>
<rect x="520" y="446" width="150" height="26" class="desk"/><text x="595" y="463" text-anchor="middle" class="lbl-s">PRODUCTION DESK</text>
<path class="runs" d="{runs}"/>
<rect x="72" y="70" width="88" height="70" class="rack"/><path d="M80 86h72M80 100h72M80 114h72" class="rack-l"/>
{apd}
<g class="cams">{cam}</g>
{call(64, 46, 96, 20, 'RF backup', SVC['net'])}
{call(-30, 104, -40, 150, 'Fibre line', SVC['net'])}
{call(150, 70, 290, 24, 'Core rack', SVC['lan'])}
{call(548, 190, 735, 150, 'Access points', SVC['ap'])}
{call(696, 476, 735, 524, '8MP cameras', SVC['cctv'])}
</svg>"""


def hero(ctx):
    stats = [
        ('2.7', 'Gbps', 'from three ISPs for 5,000+ attendees at Google Developer Days, BIEC Bengaluru', EV['gdd']['href']),
        ('7,000', '', 'visitors on stadium-wide WiFi at the Maruti Ignis launch, Delhi', EV['ignis']['href']),
        ('150', 'min', 'of zero-handoff roaming WiFi for each live IFFCO plant tour', EV['iffco']['href']),
        ('1', 'day', 'to arrange and terminate the LeTV launch line at Hyatt Regency Delhi', EV['letv']['href']),
    ]
    st = ''.join(f'<a class="stat" href="{esc(ctx.href(h))}"><b>{n}{f"<small>{u}</small>" if u else ""}</b><span>{esc(t)}</span></a>'
                 for n, u, t, h in stats)
    return f"""<main id="main">
<section class="hero on-night blueprint" aria-labelledby="hero-h">
<div class="wrap">
<div class="hero-grid">
<div>
<p class="kicker on-dark">Live event infrastructure · India · 15+ years</p>
<h1 id="hero-h">{esc(MAP['/'][2])}</h1>
<p class="lead">Webpix brings a dedicated internet line to your venue and builds enterprise-grade WiFi around your crowd, for events across India: live streams, video conferences, product launches and multi-city racing series.</p>
<div class="hero-acts">
<a class="btn btn-coral" href="{esc(LIVE_WA)}" target="_blank" rel="noopener">{icon('wa')}<span>Talk to us on WhatsApp</span></a>
<a class="btn btn-ghost" href="tel:+918920986080">{icon('phone')}<span>Call +91 89209 86080</span></a>
</div>
<p class="hero-note">Organising an event in India from overseas? Email <a href="mailto:sales@webpix.in">sales@webpix.in</a>. {ctx.a(PRICING[1], 'See how we price')}.</p>
</div>
<figure class="drawing">
{plan_svg(ctx)}
<figcaption><span>Typical hall: line, WiFi and cameras</span>
<ul class="legend" aria-label="Legend"><li><i class="k-fibre"></i>Fibre line</li><li><i class="k-rf"></i>RF backup</li><li><i class="k-wifi"></i>WiFi cover</li><li><i class="k-cam"></i>Camera</li></ul></figcaption>
</figure>
</div>
<div class="stats">{st}</div>
</div>
</section>
"""


def sec_head(no, kicker, h2, hid, intro=None):
    i = f'<p class="intro">{intro}</p>' if intro else ''
    return (f'<div class="sec-head"><div><p class="kicker"><span class="no" aria-hidden="true">{no}</span> {kicker}</p>'
            f'<h2 id="{hid}">{h2}</h2></div>{i}</div>')


def s01(ctx):
    rows = [
        ('Bandwidth', 'Shared with every tenant, meeting and staff device on the property', 'Shares the venue’s cell towers with every attendee’s phone',
         'A 1:1 line reserved for your event, on fibre or RF'),
        ('Upload for streams', 'No dedicated upload capacity', 'Limited, uneven upload that throttles under hours of streaming',
         'A dedicated, symmetrical committed rate'),
        ('Built for', 'Background use: email, bookings, casual browsing', 'Quiet rooms, or an extra backup',
         'Your attendee count, agenda and live streams'),
        ('On the day', 'Problems go to the venue helpdesk', '5G falls back to congested LTE inside concrete halls',
         'Our engineers on site until the event ends'),
    ]
    heads = ('Venue WiFi', 'Bonded SIM router', 'Webpix line and WiFi')
    body = ''.join(f'<tr><th scope="row">{esc(r)}</th><td data-label="{heads[0]}">{esc(a)}</td><td data-label="{heads[1]}">{esc(b)}</td>'
                   f'<td class="us" data-label="{heads[2]}">{esc(c)}</td></tr>' for r, a, b, c in rows)
    return f"""<section class="sec" aria-labelledby="s1">
<div class="wrap">
{sec_head('01', 'On the ground, not on the sidelines', 'We don’t hand over a router and disappear', 's1')}
<div class="ground">
<div class="ground-copy">
<p class="lead">Every event on our log has one thing in common: our own engineers were in the room, not on the other end of a support line.</p>
<p>When a plant visit needed a WiFi signal that couldn’t drop for 150 minutes, or a stadium launch needed coverage for 7,000 visitors, we built the network <strong>and stayed with it</strong> until the last attendee left.</p>
<p>That’s the difference between a vendor you call when something breaks and a technical partner who understood the stakes going in, because we were <strong>part of the event team</strong>, not outside it.</p>
</div>
<div>
<p class="cmp-cap">What you are really choosing between</p>
<table class="cmp">
<thead><tr><td></td><th scope="col">{heads[0]}</th><th scope="col">{heads[1]}</th><th scope="col" class="us">{heads[2]}</th></tr></thead>
<tbody>{body}</tbody>
</table>
<p class="cmp-src">Each row is explained in our guides: {ctx.a('/articles/temporary-internet-leased-line-vs-venue-wifi-for-events-india', 'venue WiFi versus a dedicated event line')}, and {ctx.a('/articles/sim-bonding-vs-temporary-internet-leased-line-events-india', 'what our lab tests found about SIM bonding')}.</p>
</div>
</div>
</div>
</section>
"""


def s02(ctx):
    def card(tag, title, text, onsite, href):
        return (f'<a class="pcard" href="{esc(ctx.href(href))}"><span class="tag">{tag}</span><h4>{title}</h4><p>{text}</p>'
                f'<span class="on-site"><b>On site:</b> {onsite}</span></a>')
    line = ''.join([
        card('Internet', 'Dedicated internet bandwidth', '1:1 dedicated lines, not shared pool bandwidth, installed over fibre or RF and terminating up to 100 Gbps on site where the venue allows it.',
             'fibre or RF termination, a backup line on a second route', SVC['net']),
        card('Urgent', 'Urgent event internet and WiFi', 'Event too close? We set up internet and WiFi at short notice: typically 2–3 days on an existing fibre point or an RF link.',
             'the route and bandwidth confirmed before setup day', URGENT),
        card('Short term', 'Internet leased line for short term', 'A dedicated 1:1 line for your dates only, from a single day to a multi-day run, on fibre or RF.',
             'a line for the length of your event', SHORT_TERM),
    ])
    room = ''.join([
        card('WiFi', 'Event WiFi', 'Ruckus access points managed by a Ruckus ZoneDirector hardware controller on site, not a cloud controller, for reliability when it matters most.',
             'Ruckus access points, ZoneDirector controller', SVC['wifi']),
        card('Gear', 'Access points matched to the venue', 'Wide, narrow and omni-directional antenna patterns deployed access point by access point, so coverage is shaped around the space, not one blanket setting.',
             'antenna patterns and channel plan per room', SVC['ap']),
        card('LAN', 'Wired and wireless design', 'End-to-end network design and execution: passive cabling, optical fibre, CAT-5/6 and point-to-point radio, engineered around your venue’s layout.',
             'fibre, CAT-5/6, PtP radio and switches', SVC['lan']),
        card('CCTV', 'True 4K CCTV and NVR', '8MP Ultra HD cameras with large sensors for low light, recorded on NVRs sized for multi-day, multi-camera storage.',
             '8MP cameras and NVR storage', SVC['cctv']),
    ])
    crew = ''.join([
        card('Crew', 'Our own gear, our own crew', 'Every access point, controller, switch and camera comes from our own inventory, and our engineers install it, monitor it and stay through the event.',
             'engineers until the last attendee leaves', SVC['crew']),
        card('Managed', 'WiFi and LAN on your internet', 'Already have internet? We deploy and run the WiFi and wired LAN on your own connection, so buying the line from us is not required.',
             'your line, our WiFi, LAN and engineers', SVC['managed']),
    ])
    return f"""<section class="sec mist" aria-labelledby="s2" id="services">
<div class="wrap">
{sec_head('02', 'What we deploy', 'One partner, every element covered', 's2',
          'From bringing optical fibre into the venue to WiFi that holds up under load and 4K CCTV, we bring and run the full stack, so your team can focus on the event, not the WiFi or the cameras.')}
<div class="rack">
<div class="rack-row line"><div class="rack-label"><h3>The line</h3><p>Internet to the venue, dedicated to your event.</p></div><div class="rack-cards">{line}</div></div>
<div class="rack-row room"><div class="rack-label"><h3>The room</h3><p>WiFi, wired network and cameras inside the venue.</p></div><div class="rack-cards">{room}</div></div>
<div class="rack-row crew"><div class="rack-label"><h3>The crew</h3><p>People and equipment that stay for the event.</p></div><div class="rack-cards">{crew}</div></div>
</div>
<div class="sec-foot">{ctx.a(SERVICES_HUB, 'All services' + icon('arrow'), cls='text-link')}{ctx.a(PRICING[1], 'How we price event internet, WiFi and CCTV' + icon('arrow'), cls='text-link')}</div>
</div>
</section>
"""


def s03(ctx):
    opts = [
        ('a', 'Existing fibre point at the venue', 'The venue already has fibre in place', '2–3', 'days',
         'Where the venue already has a fibre point, a dedicated line can usually be live in 2–3 days.', 0, 2, 3, False),
        ('b', 'Point-to-point RF link', 'No fibre at the venue, or a backup route', '2–3', 'days',
         'An RF link brings the line in over the air, weather and line of sight permitting. It is how we reach open grounds and circuits.', 1, 2, 3, False),
        ('c', 'New fibre run to the venue', 'The most bandwidth, up to 100 Gbps where feasible', '4–8', 'days',
         'Sometimes longer, depending on the location. Worth the wait when the event needs multiple Gbps.', 2, 4, 8, True),
    ]
    radios = ''.join(f'<div class="lt-opt"><input type="radio" name="lt" id="lt-{k}"{" checked" if i == 0 else ""}>'
                     f'<label for="lt-{k}"><b>{esc(n)}</b><span>{esc(s)}</span></label></div>'
                     for k, n, s, d, u, note, i, lo, hi, more in opts)
    panels = ''.join(f'<div class="lt-panel p-{k}"><h3>{esc(n)}</h3><p class="lt-days">{d}<small>{u}</small></p><p class="lt-note">{esc(note)}</p></div>'
                     for k, n, s, d, u, note, i, lo, hi, more in opts)
    bars = ''.join(f'<span class="lt-bar b-{k}{" more" if more else ""}" style="--lo:{lo};--hi:{hi}"></span>' for k, n, s, d, u, note, i, lo, hi, more in opts)
    ticks = ''.join(f'<span>{d}</span>' for d in range(0, 11))
    return f"""<section class="sec on-night blueprint" aria-labelledby="s3">
<div class="wrap">
{sec_head('03', 'Event too close?', 'How fast can the internet be live at your venue?', 's3',
          'Lead time depends on how the line reaches the venue. Pick the route that applies; once you send the venue details, we confirm which routes are feasible.')}
<div class="lt">
<fieldset class="lt-opts"><legend>How the line reaches the venue</legend>{radios}</fieldset>
<div class="lt-out" aria-live="polite">
{panels}
<div class="lt-scale" aria-hidden="true"><div class="lt-track">{bars}</div><div class="lt-ticks">{ticks}</div></div>
<p class="lt-note">Typical lead times in days, counted from the day the venue and dates are confirmed. They depend on the venue’s existing infrastructure, the providers that reach it and line of sight, so we do not promise same-day or next-day delivery everywhere.</p>
<ul class="lt-marks">
<li><b>&lt; 1 day</b><span>Indian Racing League 2026, back at Buddh International Circuit in November: the call came at 10:30 PM, and everything, rebuilt from scratch, was up and running by the next evening. {ctx.a(EV['irl26']['href'].split('#')[0] + '#nov-2026', 'Case study')}</span></li>
<li><b>1 day</b><span>LeTV launch, Hyatt Regency Delhi: a 250 Mbps line arranged with the provider, terminated and deployed. {ctx.a(EV['letv']['href'], 'Case study')}</span></li>
<li><b>3 days</b><span>Indian Racing League 2026, Buddh International Circuit, 31 October – 1 November: complete deployment, fibre plus RF backup. {ctx.a(EV['irl26']['href'].split('#')[0] + '#oct-2026', 'Case study')}</span></li>
</ul>
<div class="lt-acts">
<a class="btn btn-coral" href="{esc(wa('Hello Webpix, my event is coming up soon. Please check how fast you can set up internet. Venue and city: | Dates: | Attendees: '))}" target="_blank" rel="noopener">{icon('wa')}<span>Check your venue on WhatsApp</span></a>
{ctx.a(URGENT, 'Urgent event internet and WiFi' + icon('arrow'), cls='text-link on-dark')}
</div>
</div>
</div>
<p class="alt-note"><b>Already have internet?</b> We can deploy and run the WiFi and wired LAN on your own connection: {ctx.a(SVC['managed'], 'managed event WiFi and wired LAN deployment')}. Need a line only for your dates? See the {ctx.a(SHORT_TERM, 'short-term internet leased line')}.</p>
</div>
</section>
"""


LOG = [
    ('Oct · Nov 2026', 'irl26', 'Indian Racing League 2026', 'Buddh International Circuit, Greater Noida', '500 Mbps fibre + 300 Mbps RF',
     '28–29 November: rebuilt from scratch within a day of a 10:30 PM call, with WiFi for about 180 people in three zones, one about 600 m of fibre from the production room. 31 October–1 November: WiFi for 100 people at two locations. Both times, live SRT feeds to Jio Hotstar, YouTube Live and Star Sports.'),
    ('2019 · 2020', 'gfi', 'Google for India', 'Hyatt Regency and JLN Stadium, Delhi', '850 Mbps',
     'A complete WiFi and LAN build for 1,200 attendees.'),
    ('Dec 2017', 'gdd', 'Google Developer Days', 'BIEC, Bengaluru', '2.7 Gbps from 3 ISPs',
     '5,000+ attendees, 50+ Ruckus access points and firewalls in high availability.'),
    ('Apr 2017', 'amazon', 'Amazon Fire TV Stick launch', 'Delhi', '2 × 500 Mbps',
     'Two dedicated lines behind the launch-day WiFi and network.'),
    ('Oct 2016', 'gsma', 'GSMA Mobile 360 India', 'The Leela Ambience, Gurugram', '80 Mbps 1:1, two ISPs',
     'Dedicated internet, WiFi and LAN across three days.'),
    ('Jul 2015', 'ibm', 'IBM Global Think Forum India', 'The Leela Ambience, Gurugram', '2 × 100 Mbps',
     'WiFi over the whole first floor, for an audience that included Sunil Bharti Mittal.'),
    ('2020 – 2021', 'iffco', 'IFFCO virtual plant visits', 'Five units, Aonla to Paradeep', '110+ access points at Paradeep',
     'Roaming 5 GHz WiFi built for a zero-handoff live video tour by IFFCO’s MD.'),
]

PHOTOS = [
    ('irl-2026-start-gantry-wide', 'Indian Racing League 2026, Buddh International Circuit', EV['irl26']['href'], 'new'),
    ('gdd-india-main-hall', 'Google Developer Days India, Bengaluru', EV['gdd']['href'], 'live'),
    ('google-for-india-main-stage', 'Google for India, Delhi', EV['gfi']['href'], 'live'),
    ('youtube-brandcast-stage', 'YouTube Brandcast, Mumbai', EV['ytb']['href'], 'live'),
    ('thermo-fisher-leadership-meeting-hall', 'Thermo Fisher Scientific India leadership meeting, Hyderabad', EV['thermo']['href'], 'live'),
    ('rider-mania-2019-venue-board', 'Royal Enfield Rider Mania 2019, Goa', EV['rider']['href'], 'live'),
]
ALTS = {
    'irl-2026-start-gantry-wide': 'Indian Racing League 2026 start/finish gantry at Buddh International Circuit, Greater Noida',
    'gdd-india-main-hall': 'Main hall at Google Developer Days India, BIEC Bangalore, with a large stage and seating',
    'google-for-india-main-stage': 'Main stage at Google for India in Delhi with a wide curved LED screen',
    'youtube-brandcast-stage': 'Stage at YouTube Brandcast, NSCI Dome, Mumbai, with two large LED screens',
    'thermo-fisher-leadership-meeting-hall': 'Hall at the Thermo Fisher Scientific India Annual Leadership Meeting 2019, Leonia Holistic Destination, Hyderabad',
    'rider-mania-2019-venue-board': 'Illuminated Royal Enfield Rider Mania 2019 venue board in Goa',
}


def photo(ctx, key, where):
    if where == 'new':
        base = ctx.asset('img/' + key)
        small, large, w, h = 480, 900, 900, 675
    else:
        base = '/assets/img/case-studies/' + key
        small, large, w, h = 640, 1200, 1200, 900
    return (f'<picture><source type="image/webp" sizes="(min-width:1080px) 380px,(min-width:760px) 45vw,50vw" '
            f'srcset="{base}-{small}.webp {small}w,{base}-{large}.webp {large}w">'
            f'<img src="{base}-{large}.jpg" alt="{esc(ALTS[key])}" width="{w}" height="{h}" loading="lazy" decoding="async"></picture>')


def s04(ctx):
    rows = ''.join(f'<tr><td class="d">{esc(d)}</td><td class="ev"><a href="{esc(ctx.href(EV[k]["href"]))}">{esc(n)}</a><small>{esc(v)}</small></td>'
                   f'<td class="net">{esc(net)}</td><td>{esc(t)}</td></tr>' for d, k, n, v, net, t in LOG)
    photos = ''.join(f'<li><a href="{esc(ctx.href(h))}">{photo(ctx, k, w)}<span>{esc(c)}</span></a></li>' for k, c, h, w in PHOTOS)
    return f"""<section class="sec mist" aria-labelledby="s4" id="log"><span id="track-record"></span>
<div class="wrap">
{sec_head('04', 'Track record', 'Built for events that can’t afford to go dark', 's4',
          'A dated log of the lines and networks behind events in India. Every figure is from our own deployment records.')}
<div class="track">
<a href="{esc(ctx.href('/about/internet-event-wifi-cctv-infrastructure-experience-india'))}"><b>15+</b><span>Years delivering event infrastructure</span></a>
<a href="{esc(ctx.href('/about/internet-event-wifi-cctv-infrastructure-experience-india#portfolio'))}"><b>100s</b><span>Events delivered across India</span></a>
<a href="{esc(ctx.href('/about/internet-event-wifi-cctv-infrastructure-experience-india#industries'))}"><b>Multi-sector</b><span>Trusted by brands across auto, tech, FMCG and more</span></a>
</div>
<div class="log-wrap" role="region" aria-labelledby="log-cap" tabindex="0">
<table class="log-table">
<caption id="log-cap" class="sr-only">Event log: selected deployments</caption>
<thead><tr><th scope="col">When</th><th scope="col">Event and venue</th><th scope="col">Internet</th><th scope="col">What we built</th></tr></thead>
<tbody>{rows}</tbody>
</table>
</div>
<div class="sec-foot">{ctx.a('/event-log', 'View all events and case studies' + icon('arrow'), cls='text-link')}</div>
<h3 class="sr-only">Event photos</h3>
<ul class="photos" id="gallery">{photos}</ul>
</div>
</section>
"""


def client_logos():
    b = BeautifulSoup(open(LIVE + '/index.html').read(), 'lxml')
    out = []
    for pic in b.select('#clients picture') or []:
        img = pic.find('img')
        src = pic.find('source')
        fix = lambda u: u if (not u or u.startswith(('/', 'http'))) else '/' + u
        out.append((fix(src.get('srcset')) if src else None, fix(img['src']), img.get('alt'), img.get('width'), img.get('height')))
    if not out:
        for img in b.select('#clients img'):
            out.append((None, img['src'], img.get('alt'), img.get('width'), img.get('height')))
    return out


def s05(ctx):
    items = ''
    for webp, src, alt, w, h in client_logos():
        s = f'<source type="image/webp" srcset="{esc(webp)}">' if webp else ''
        items += f'<li><picture>{s}<img src="{esc(src)}" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"></picture></li>'
    return f"""<section class="sec" aria-labelledby="s5" id="clients">
<div class="wrap">
{sec_head('05', 'Trusted by', 'Brands that ran their events in India on our lines', 's5',
          'Technology, automotive, healthcare and consumer brands have used Webpix for a Temporary Internet Leased Line and Event WiFi.')}
<ul class="logos">{items}</ul>
<div class="sec-foot">{ctx.a('/about/internet-event-wifi-cctv-infrastructure-experience-india#clients', 'View all clients' + icon('arrow'), cls='text-link')}</div>
</div>
</section>
"""


def s06(ctx):
    cities = ''.join(f'<li><a href="{esc(ctx.href(u))}">{icon("pin")}{esc(n)}</a></li>' for n, u in C.CITIES)
    pick = ['bharat-mandapam-delhi', 'india-expo-centre-mart-greater-noida', 'hyatt-regency-delhi', 'leela-ambience-gurugram',
            'jawaharlal-nehru-stadium-delhi', 'indira-gandhi-arena-delhi', 'taj-palace-new-delhi', 'vigyan-bhawan-delhi',
            'jw-marriott-aerocity-delhi', 'nsic-exhibition-grounds-delhi']
    vs = {v['href'].rsplit('event-wifi-', 1)[1]: v for v in C.VENUES}
    venues = ''.join(f'<li><a href="{esc(ctx.href(vs[k]["href"]))}">{esc(vs[k]["name"])}</a></li>' for k in pick)
    return f"""<section class="sec mist" aria-labelledby="s6" id="cities">
<div class="wrap">
{sec_head('06', 'Where we work', 'Temporary Internet Leased Line and Event WiFi by city', 's6')}
<div class="places">
<div>
<h3>Cities</h3>
<p>We have delivered Temporary Internet Leased Line and Event WiFi in cities across India. Start with the city your event is in, or see {ctx.a('/cities', 'all cities')}.</p>
<ul class="chips">{cities}</ul>
</div>
<div>
<h3>Delhi NCR venues</h3>
<p>Venues where we have provided internet and WiFi, each with notes on what the venue needs. The full list is on our {ctx.a('/venues', 'Delhi NCR venues')} page.</p>
<ul class="chips">{venues}</ul>
</div>
</div>
</div>
</section>
"""


HOME_FAQ = [
    ('How quickly can you set up temporary internet at our venue?',
     'It depends on how the line reaches the venue. Where the venue already has a fibre point, a line typically takes 2–3 days. '
     'A new fibre run takes 4–8 days, sometimes longer depending on the location, and a wireless RF link takes 2–3 days, '
     'weather and line of sight permitting. At Buddh International Circuit for the Indian Racing League 2026, we had everything rebuilt and running within a day of a 10:30 PM call in November, after completing our first deployment there within 3 days.'),
    ('Do you work outside Delhi?',
     'Yes. We have delivered Temporary Internet Leased Line and Event WiFi in cities including Mumbai, Bengaluru, Hyderabad, Kolkata, '
     'Jaipur, Goa, Ahmedabad, Coimbatore and Paradeep in Odisha. Our own engineers travel with our own access points, controller and networking gear.'),
    ('Can you run the WiFi on an internet line we already have?',
     'Yes. If the venue or your team has already arranged the internet, we can deploy and run just the WiFi and wired LAN on that connection.'),
    ('How large an event can you connect?',
     'Our largest delivery on record is 2.7 Gbps from three ISPs for 5,000+ attendees at Google Developer Days, BIEC Bangalore, '
     'and we built stadium-wide WiFi for 7,000 visitors at IG Indoor Stadium, Delhi. Over optical fibre we can deliver up to 100 Gbps at venues where it is feasible.'),
    ('We are planning an event in India from overseas. How do we start?',
     'Email sales@webpix.in with your venue in India, the dates, expected attendees and what has to stay online, such as streams, registration and delegate WiFi. '
     'We reply on India Standard Time (UTC+5:30), and you can also reach us on WhatsApp or by phone. We provide our services for events held in India.'),
]


def s07(ctx):
    gl = [
        ('WiFi planning', 'How to plan WiFi bandwidth for your next corporate event', 'A practical formula for sizing bandwidth by headcount, device mix and usage, so your event doesn’t buffer.',
         '/articles/internet-bandwidth-planning-for-events-india'),
        ('Internet and bandwidth', 'Temporary internet leased lines for events: what you need to know', 'Dedicated versus shared bandwidth, lead times, and how to avoid a dead link on show day.',
         '/articles/temporary-internet-leased-line-for-events-across-india'),
        ('Internet and bandwidth', 'SIM bonding vs a temporary internet leased line', 'Five failures our lab tests found in bonded cellular routers at crowded venues, and when bonding still makes sense.',
         '/articles/sim-bonding-vs-temporary-internet-leased-line-events-india'),
        ('CCTV and surveillance', 'Event CCTV surveillance: a complete guide for organisers', 'Camera counts, placement, storage and low-light performance: what actually matters for event security.',
         '/articles/event-cctv-surveillance-guide-india'),
    ]
    guides = ''.join(f'<li><a class="gcard" href="{esc(ctx.href(u))}"><small>{esc(t)}</small><b>{esc(h)}</b><span>{esc(d)}</span></a></li>' for t, h, d, u in gl)
    faq = ''.join(f'<details><summary>{esc(q)}</summary><div><p>{esc(a)}</p></div></details>' for q, a in HOME_FAQ)
    return f"""<section class="sec" aria-labelledby="s7" id="articles">
<div class="wrap">
{sec_head('07', 'From the field', 'Guides and answers before you book', 's7',
          'Practical notes on planning event connectivity and surveillance, written from 15+ years on site.')}
<div class="gf">
<div><h3 class="sr-only">Guides and articles</h3><ul class="guides">{guides}</ul>
<div class="sec-foot">{ctx.a('/guides', 'View all guides and articles' + icon('arrow'), cls='text-link')}</div></div>
<div><h3 class="sr-only">Common questions</h3><div class="faq">{faq}</div>
<div class="sec-foot">{ctx.a('/faq/internet-event-wifi-cctv-faq-india', 'More questions and answers' + icon('arrow'), cls='text-link')}</div></div>
</div>
</div>
</section>
"""


def brief_form(intro='Hello Webpix, I would like a plan for event internet and WiFi.', subject='Event internet and WiFi enquiry', fid='brief'):
    needs = ['Live stream or broadcast', 'Delegate WiFi', 'Registration and payments', 'Wired LAN for production', '4K CCTV']
    checks = ''.join(f'<label><input type="checkbox" data-need="{esc(n)}"> {esc(n)}</label>' for n in needs)
    return f"""<form class="bform" id="{fid}" action="https://wa.me/918920986080" method="get" target="_blank" rel="noopener" data-brief="{esc(intro)}" data-subject="{esc(subject)}">
<fieldset class="bstep"><legend><span aria-hidden="true">1</span> Where and when</legend>
<div class="frow">
<label class="fld" for="{fid}-venue">Venue and city<input id="{fid}-venue" data-k="venue" data-label="Venue and city" autocomplete="off" placeholder="e.g. Bharat Mandapam, New Delhi" required></label>
<label class="fld" for="{fid}-dates">Event dates<input id="{fid}-dates" data-k="dates" data-label="Event dates" autocomplete="off" placeholder="e.g. 12–13 March 2027"></label>
</div>
</fieldset>
<fieldset class="bstep"><legend><span aria-hidden="true">2</span> Size and what must stay online</legend>
<label class="fld" for="{fid}-people">Expected attendees<input id="{fid}-people" data-k="people" data-label="Expected attendees" inputmode="numeric" autocomplete="off" placeholder="e.g. 800"></label>
<fieldset class="checks"><legend class="sr-only">What the network must carry</legend>{checks}</fieldset>
</fieldset>
<fieldset class="bstep"><legend><span aria-hidden="true">3</span> Who we reply to</legend>
<div class="frow">
<label class="fld" for="{fid}-name">Your name <small>(optional)</small><input id="{fid}-name" data-k="name" data-label="Name" autocomplete="name"></label>
<label class="fld" for="{fid}-org">Company <small>(optional)</small><input id="{fid}-org" data-k="org" data-label="Company" autocomplete="organization"></label>
</div>
</fieldset>
<input type="hidden" name="text" value="{esc(intro)}">
<div class="bacts">
<button class="btn btn-coral" type="submit">{icon('wa')}<span>Send on WhatsApp</span></button>
<a class="btn btn-line" data-mail href="mailto:sales@webpix.in?subject={esc(subject.replace(' ', '%20'))}">{icon('mail')}<span>Send by email</span></a>
</div>
<p class="bnote">Opens WhatsApp or your email app with these details filled in. Nothing is stored on this website.</p>
</form>"""


def reach_column():
    co = C.COMPANY
    return f"""<div class="reach">
<a class="reach-item" href="tel:+919818406080">{icon('phone')}<span><small>Call Amit</small><b>+91 98184 06080</b></span></a>
<a class="reach-item" href="tel:+918920986080">{icon('phone')}<span><small>Call Neeraj</small><b>+91 89209 86080</b></span></a>
<a class="reach-item" href="mailto:sales@webpix.in">{icon('mail')}<span><small>Email</small><b>sales@webpix.in</b></span></a>
<div class="reach-item">{icon('pin')}<span><small>Corporate and operations hub</small><address>{esc(co['hub'])}</address></span></div>
<p class="muted">Beyond the screen, we have a real physical presence. We are proudly anchored in Delhi, partnering with clients across India. If you’re ever in Delhi, come say hello.</p>
</div>"""


def s08(ctx):
    return f"""<section class="sec mist" aria-labelledby="s8" id="contact">
<div class="wrap">
{sec_head('08', 'Get in touch', 'Tell us about your event', 's8',
          'Share your dates, venue and expected footfall, and we’ll come back with a bandwidth, camera and WiFi plan within a day.')}
<div class="brief">
{brief_form()}
{reach_column()}
</div>
</div>
</section>
</main>
"""


def live_home_schema():
    """The live homepage's own JSON-LD (Organization + WebSite, written by the owner), carried over unchanged."""
    import json
    soup = BeautifulSoup(open(LIVE + '/index.html').read(), 'lxml')
    out = []
    for s in soup.find_all('script', type='application/ld+json'):
        out.append(json.loads(s.string))
    if not any('Organization' in json.dumps(x) for x in out):
        raise SystemExit('live homepage has no Organization schema: check ' + LIVE + '/index.html')
    return out


def build(ctx):
    t, d, h = MAP['/']
    body = hero(ctx) + s01(ctx) + s02(ctx) + s03(ctx) + s04(ctx) + s05(ctx) + s06(ctx) + s07(ctx) + s08(ctx)
    schema = live_home_schema() if ctx.mode == 'prod' else ()
    return page(ctx, t, d, body, schema=schema, body_cls='home')
