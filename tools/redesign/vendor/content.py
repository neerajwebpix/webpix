"""Shared, verified content for the three webpix.in redesign options.

Every fact here comes from the live webpix.in pages or the owner's case-study records.
Nothing is invented: no new clients, figures, dates or promises.
"""

SITE = 'https://www.webpix.in'
WA_NUMBER = '918920986080'
WA_DEFAULT = ('Hello Webpix, I would like a quote for event internet. '
              'Venue and city: | Event dates: | Expected attendees: | Need:')

PHONES = [
    ('Amit', '+919818406080', '+91 98184 06080'),
    ('Neeraj', '+918920986080', '+91 89209 86080'),
]
EMAIL = 'sales@webpix.in'
INFO_EMAIL = 'info@webpix.in'
PRICING = ('How We Price', '/internet-event-wifi-cctv-pricing-scoping-india')

COMPANY = {
    'legal': 'Webpix Consultancy Services Pvt Ltd',
    'hub_label': 'Corporate & Operations Hub',
    'hub': '18 Quarter, 10/125-126, New Vishwas Nagar, Shahdara, Delhi 110032',
    'reg_label': 'Registered Office',
    'reg': '3/92 Third Floor, Nehru Gali, Vishwas Nagar, Near Kunti Marg, Shahdara, Delhi 110032',
    'cin': 'U72200DL2010PTC200878',
}

IAE = 'https://internetatevents.com/'

# ---------------------------------------------------------------- services
SERVICES_CORE = [
    dict(key='net', name='Dedicated internet line', href='/services/dedicated-internet-bandwidth-for-events-across-india',
         nav='Dedicated internet bandwidth',
         text='A 1:1 line that is yours alone, brought in over optical fibre or an RF link and terminated at your venue. '
              'Up to 100 Gbps over fibre at venues where it is feasible.'),
    dict(key='wifi', name='Event WiFi', href='/services/temporary-internet-leased-line-event-wifi-india',
         nav='Temporary internet leased line and event WiFi',
         text='Ruckus access points run by a Ruckus ZoneDirector hardware controller on site, not a cloud controller, '
              'so the network keeps working locally if the upstream link has a problem.'),
    dict(key='ap', name='Access points matched to the room', href='/services/temporary-internet-event-wifi-access-points-india',
         nav='Event WiFi access points',
         text='Wide, narrow and omni-directional antenna patterns chosen access point by access point, '
              'so coverage follows the shape of the space instead of one blanket setting.'),
    dict(key='lan', name='Wired network and cabling', href='/services/temporary-internet-event-wifi-network-design-india',
         nav='Network design and cabling',
         text='Passive cabling, optical fibre, CAT-5/6 and point-to-point radio, planned around your venue’s layout.'),
    dict(key='cctv', name='4K CCTV and NVR', href='/services/4k-cctv-surveillance-for-events-across-india',
         nav='4K CCTV surveillance',
         text='8MP Ultra HD cameras with large sensors for low light, recorded on NVRs sized for multi-day, multi-camera storage.'),
    dict(key='crew', name='Our own engineers and gear', href='/services/temporary-internet-event-wifi-in-house-engineers-india',
         nav='In-house engineers',
         text='Every access point, controller, switch and camera comes from our own inventory. '
              'Our engineers install it, monitor it and stay through the event.'),
    dict(key='managed', name='WiFi and LAN on your own internet', href='/services/managed-event-wifi-wired-lan-deployment-india',
         nav='Managed WiFi and LAN on your internet',
         text='If you or the venue already have the internet, we can deploy and run just the WiFi and wired LAN on that connection.'),
]

SERVICES_SHORT = [
    ('Temporary internet on short notice', '/services/temporary-internet-on-short-notice-india'),
    ('Urgent temporary internet for events', '/services/urgent-temporary-internet-for-event-india'),
    ('Urgent event WiFi for short duration', '/services/urgent-event-wifi-for-short-duration-india'),
    ('Internet leased line for short term', '/services/internet-leased-line-for-short-term-india'),
    ('How quickly we can deliver', '/services/rapid-deployment-event-internet-connectivity-india'),
]

NAV = [
    ('Services', None),            # dropdown: SERVICES_CORE + SERVICES_SHORT
    ('Case studies', '/event-log'),
    ('Venues', '/venues'),
    ('Cities', '/cities'),
    ('Guides', '/guides'),
    ('Contact', '/contact'),
]

# ---------------------------------------------------------------- lead times (owner records, live site)
LEAD_TIMES = [
    dict(name='Existing fibre point at the venue', lo=2, hi=3, label='2–3 days', note=''),
    dict(name='Wireless RF link', lo=2, hi=3, label='2–3 days', note='weather and line of sight permitting'),
    dict(name='New fibre run to the venue', lo=4, hi=8, label='4–8 days', note='sometimes longer, depending on the location'),
]
FAST_PROOF = [
    dict(text='Indian Racing League 2026, Buddh International Circuit: deployment completed within 3 days.',
         href='/case-studies/internet-wifi-buddh-international-circuit-greater-noida-delhi-ncr#irl-2026'),
    dict(text='LeTV launch, Hyatt Regency Delhi: a 250 Mbps line over optical fibre arranged with the provider, terminated and deployed within one day.',
         href='/case-studies/letv-launch-internet-event-wifi-hyatt'),
]

# ---------------------------------------------------------------- events (case studies)
# img: base name in assets/img (webp 640/1200 or 480/900 + jpg)
EVENTS = [
    dict(key='irl26', when='Oct–Nov 2026', year='2026', name='Indian Racing League 2026', venue='Buddh International Circuit, Greater Noida',
         net='500 Mbps fibre + 300 Mbps RF backup',
         text='Live SRT video feeds to Jio Hotstar, YouTube Live and Star Sports, with WiFi for 100 people at two locations. Deployed within 3 days.',
         href='/case-studies/internet-wifi-buddh-international-circuit-greater-noida-delhi-ncr#irl-2026',
         img='irl-2026-start-gantry-wide', tags='sports'),
    dict(key='gfi', when='2019, 2020', year='2019–20', name='Google for India', venue='Hyatt Regency and JLN Stadium, Delhi',
         net='850 Mbps', text='A complete WiFi and LAN build for 1,200 attendees.',
         href='/case-studies/google-for-india-internet-event-wifi-delhi', img='google-for-india-main-stage', tags='conference'),
    dict(key='ytb', when='Apr 2019', year='2019', name='YouTube Brandcast', venue='NSCI Dome, Mumbai',
         net='2 × 400 Mbps', text='Two dedicated lines run in parallel, with WiFi and networking for the venue.',
         href='/case-studies/youtube-brandcast-internet-event-wifi-nsci-dome-mumbai', img='youtube-brandcast-stage', tags='conference'),
    dict(key='thermo', when='Feb 2019', year='2019', name='Thermo Fisher Scientific leadership meeting', venue='Leonia Holistic Destination, Hyderabad',
         net='2 × 200 Mbps', text='WiFi and networking for about 900 employees.',
         href='/case-studies/thermo-fisher-internet-event-wifi-leonia-holistic-destination-hyderabad', img='thermo-fisher-leadership-meeting-hall', tags='conference'),
    dict(key='novartis', when='Jul 2018', year='2018', name='Novartis multi-city event', venue='Several cities in India',
         net='2 × 400 Mbps per city', text='Two dedicated lines, WiFi and networking at every stop.',
         href='/case-studies/novartis-multi-city-internet-event-wifi-india', img=None, tags='multicity conference'),
    dict(key='hotstar', when='Jun 2018', year='2018', name='Hotstar during IPL 2018', venue='3 cities, 7 locations',
         net='Internet and WiFi', text='Internet and WiFi across seven locations in three cities during the tournament.',
         href='/case-studies/hotstar-ipl-2018-internet-event-wifi-3-cities', img=None, tags='sports multicity'),
    dict(key='gdd', when='Dec 2017', year='2017', name='Google Developer Days India', venue='BIEC, Bangalore',
         net='2.7 Gbps from 3 ISPs', text='5,000+ attendees, 50+ Ruckus access points and Cyberoam firewalls in high availability.',
         href='/case-studies/google-developer-days-internet-event-wifi-biec-bangalore', img='gdd-india-main-hall', tags='conference'),
    dict(key='amazon', when='Apr 2017', year='2017', name='Amazon Fire TV Stick launch', venue='Delhi',
         net='2 × 500 Mbps', text='Two dedicated lines behind the launch-day WiFi and network.',
         href='/case-studies/amazon-fire-tv-stick-launch-internet-event-wifi-delhi', img=None, tags='launch'),
    dict(key='ignis', when='Jan 2017', year='2017', name='Maruti Ignis launch', venue='IG Indoor Stadium, Delhi',
         net='2 × 150 Mbps', text='Stadium-wide WiFi for 7,000 visitors, plus a wired LAN for the event team.',
         href='/case-studies/maruti-ignis-launch-internet-event-wifi-ig-indoor-stadium-delhi', img=None, tags='launch'),
    dict(key='gsma', when='Oct 2016', year='2016', name='GSMA Mobile 360 India', venue='The Leela Ambience, Gurugram',
         net='80 Mbps 1:1 from 2 ISPs', text='Dedicated internet, WiFi and LAN for the three days, 24–26 October.',
         href='/case-studies/gsma-mobile-360-india-internet-event-wifi-leela-ambience-gurgaon', img=None, tags='conference'),
    dict(key='ibm', when='Jul 2015', year='2015', name='IBM Global Think Forum India', venue='The Leela Ambience, Gurugram',
         net='2 × 100 Mbps', text='WiFi and LAN across the entire first floor, for an audience that included Sunil Bharti Mittal.',
         href='/case-studies/ibm-global-think-forum-india-internet-event-wifi-leela-ambience-gurgaon', img=None, tags='conference'),
    dict(key='iffco', when='2020–2021', year='2020–21', name='IFFCO virtual plant visits', venue='Five plants, Aonla to Paradeep',
         net='110+ access points at Paradeep', text='Roaming WiFi for the MD’s live video tour of each plant, 150 minutes per visit, run on 5 GHz only at Paradeep.',
         href='/case-studies/iffco-paradeep-virtual-plant-visit-roaming-wifi-odisha', img=None, tags='multicity industrial'),
    dict(key='letv', when='2014–2018', year='2014–18', name='LeTV launch', venue='Hyatt Regency, Delhi',
         net='250 Mbps over fibre', text='Line arranged with the provider, terminated and deployed within one day.',
         href='/case-studies/letv-launch-internet-event-wifi-hyatt', img=None, tags='launch'),
    dict(key='rider', when='2018, 2019, 2022', year='2018–22', name='Royal Enfield Rider Mania', venue='Hilltop, Vagator, Goa',
         net='Dedicated bandwidth', text='Three editions, each with full LAN and WiFi.',
         href='/case-studies/royal-enfield-rider-mania-event-wifi-goa', img='rider-mania-2019-venue-board', tags='festival'),
]
EV = {e['key']: e for e in EVENTS}

CLIENT_NAMES = ['Google', 'IBM', 'GSMA', 'YouTube', 'Amazon', 'Maruti Suzuki', 'Novartis',
                'Thermo Fisher Scientific', 'Coca-Cola', 'Hotstar', 'IFFCO', 'Royal Enfield']

# ---------------------------------------------------------------- places
CITIES = [
    ('Delhi NCR', 'delhi-ncr'), ('Mumbai', 'mumbai'), ('Gurgaon', 'gurgaon'), ('Bangalore', 'bangalore'),
    ('Hyderabad', 'hyderabad'), ('Noida and Greater Noida', 'noida-greater-noida'), ('Kolkata', 'kolkata'),
    ('Jaipur', 'jaipur'), ('Goa', 'goa'), ('Ahmedabad and Gandhinagar', 'ahmedabad-gandhinagar'),
    ('Paradeep, Odisha', 'paradeep-odisha'), ('Coimbatore', 'coimbatore'), ('Prayagraj and Uttar Pradesh', 'prayagraj-uttar-pradesh'),
]
CITIES = [(n, '/cities/temporary-internet-leased-line-event-wifi-' + s) for n, s in CITIES]

# venues Webpix has served (Yashobhoomi is "can serve" only, so it is not listed here)
VENUES = [
    ('Bharat Mandapam', 'New Delhi', 'bharat-mandapam-delhi', 'centre'),
    ('India Expo Mart', 'Greater Noida', 'india-expo-centre-mart-greater-noida', 'centre'),
    ('NSIC Exhibition Grounds', 'Okhla, Delhi', 'nsic-exhibition-grounds-delhi', 'centre'),
    ('The Leela Ambience Gurugram', 'Gurugram', 'leela-ambience-gurugram', 'hotel'),
    ('Leela Ambience Convention Hotel', 'Shahdara, Delhi', 'leela-ambience-convention-hotel-delhi', 'hotel'),
    ('Hyatt Regency Delhi', 'Bhikaiji Cama Place', 'hyatt-regency-delhi', 'hotel'),
    ('Taj Palace', 'Chanakyapuri, Delhi', 'taj-palace-new-delhi', 'hotel'),
    ('JW Marriott Aerocity', 'New Delhi', 'jw-marriott-aerocity-delhi', 'hotel'),
    ('Pullman Aerocity', 'New Delhi', 'pullman-aerocity-delhi', 'hotel'),
    ('Andaz Delhi', 'Aerocity', 'andaz-aerocity-delhi', 'hotel'),
    ('Crowne Plaza Okhla', 'New Delhi', 'crowne-plaza-okhla-delhi', 'hotel'),
    ('Vigyan Bhawan', 'Central Delhi', 'vigyan-bhawan-delhi', 'hall'),
    ('Siri Fort Auditorium', 'South Delhi', 'siri-fort-auditorium-delhi', 'hall'),
    ('Kamani Auditorium', 'Mandi House, Delhi', 'kamani-auditorium-delhi', 'hall'),
    ('MP-IDSA', 'New Delhi', 'manohar-parrikar-idsa-delhi', 'hall'),
    ('Jawaharlal Nehru Stadium', 'Lodhi Road, Delhi', 'jawaharlal-nehru-stadium-delhi', 'stadium'),
    ('Indira Gandhi Arena', 'IP Estate, Delhi', 'indira-gandhi-arena-delhi', 'stadium'),
    ('Talkatora Stadium', 'Central Delhi', 'talkatora-stadium-delhi', 'stadium'),
    ('Arun Jaitley Stadium', 'New Delhi', 'arun-jaitley-stadium-delhi', 'stadium'),
    ('Tau Devi Lal Sports Complex', 'Gurugram', 'tau-devi-lal-sports-complex-gurugram', 'stadium'),
]
VENUES = [dict(name=n, place=p, href='/venues/temporary-internet-leased-line-event-wifi-' + s, kind=k) for n, p, s, k in VENUES]
VENUE_KINDS = [('centre', 'Convention and exhibition centres'), ('hotel', 'Convention and luxury hotels'),
               ('hall', 'Auditoriums and conclave centres'), ('stadium', 'Stadiums and arenas')]
# venues on record that have no venue page yet: shown as text, linked to their case study
VENUES_EXTRA = [
    dict(name='BIEC', place='Bangalore', href=EV['gdd']['href']),
    dict(name='NSCI Dome', place='Mumbai', href=EV['ytb']['href']),
    dict(name='Buddh International Circuit', place='Greater Noida', href=EV['irl26']['href']),
    dict(name='Leonia Holistic Destination', place='Hyderabad', href=EV['thermo']['href']),
]

SCENARIOS = [
    ('Corporate conferences and summits', 'corporate-conferences-summits',
     'Bandwidth and access point density for registration desks, breakout rooms and general sessions running at once.'),
    ('Product launches', 'product-launches',
     'Dedicated, high-priority bandwidth for press, livestreaming and demo stations.'),
    ('Trade shows and exhibitions', 'trade-shows-exhibitions',
     'Coverage planning for large exhibition floors with hundreds of devices.'),
    ('Sports events and marathons', 'sports-events-marathons',
     'Connectivity for live timing systems, broadcast feeds and spectator zones.'),
    ('Concerts and music festivals', 'concerts-music-festivals',
     'Outdoor coverage and crowd-density planning across open grounds.'),
    ('Weddings and destination weddings', 'weddings-destination-weddings',
     'Reliable connectivity and live-streaming support, including remote or farmhouse locations.'),
    ('Government and public sector events', 'government-public-sector-events',
     'Secure, segmented networks for summits and official gatherings.'),
    ('Construction sites and remote locations', None,
     'Temporary connectivity where no fixed infrastructure exists yet.'),
]
SCENARIOS = [dict(name=n, text=t,
                  href=('/scenarios/temporary-internet-event-wifi-' + s + '-india') if s else
                  '/scenarios/temporary-internet-leased-line-construction-sites-remote-locations-india')
             for n, s, t in SCENARIOS]

GUIDES = [
    ('Internet and event WiFi bandwidth planning', '/articles/internet-bandwidth-planning-for-events-india',
     'How to estimate real concurrent load instead of guessing from headcount.'),
    ('Temporary internet leased lines for events', '/articles/temporary-internet-leased-line-for-events-across-india',
     'When fibre makes sense versus RF, and how quickly each can be ready.'),
    ('RF wireless link vs optical fibre', '/articles/rf-wireless-link-vs-optical-fibre-internet-for-events-india',
     'Bandwidth, latency, interference and line of sight, compared.'),
    ('SIM bonding vs a temporary internet leased line', '/articles/sim-bonding-vs-temporary-internet-leased-line-events-india',
     'What our lab and venue stress tests found when bonded 4G/5G routers meet a crowded hall.'),
    ('Venue WiFi vs dedicated event internet', '/articles/temporary-internet-leased-line-vs-venue-wifi-for-events-india',
     'How to tell what you are being offered when “the venue has WiFi”.'),
    ('Event CCTV and surveillance guide', '/articles/event-cctv-surveillance-guide-india',
     'What true 4K means, and how to plan camera placement around a venue.'),
]

HOME_FAQ = [
    ('How quickly can you set up temporary internet at our venue?',
     'It depends on how the line reaches the venue. Where the venue already has a fibre point, a line typically takes 2–3 days. '
     'A new fibre run takes 4–8 days, sometimes longer depending on the location, and a wireless RF link takes 2–3 days, '
     'weather and line of sight permitting. For the Indian Racing League 2026 at Buddh International Circuit, our deployment was completed within 3 days.'),
    ('Do you work outside Delhi?',
     'Yes. We have delivered Temporary Internet Leased Line and Event WiFi in cities including Mumbai, Bengaluru, Hyderabad, Kolkata, '
     'Jaipur, Goa, Ahmedabad, Coimbatore and Paradeep in Odisha. Our own engineers travel with our own access points, controller and networking gear.'),
    ('Can you run the WiFi on an internet line we already have?',
     'Yes. If the venue or your team has already arranged the internet, we can deploy and run just the WiFi and wired LAN on that connection.'),
    ('How large an event can you connect?',
     'Our largest delivery on record is 2.7 Gbps from three ISPs for 5,000+ attendees at Google Developer Days, BIEC Bangalore, '
     'and we built stadium-wide WiFi for 7,000 visitors at IG Indoor Stadium, Delhi. Over optical fibre we can deliver up to 100 Gbps at venues where it is feasible.'),
    ('We are organising from outside India. How do we start?',
     'Email sales@webpix.in with your venue, dates, expected attendees and what has to stay online, such as streams, registration and delegate WiFi. '
     'We work in English and Hindi on India Standard Time (UTC+5:30), and you can also reach us on WhatsApp or by phone.'),
]

# ---------------------------------------------------------------- homepage copy
HOME = dict(
    path='/',
    title='Temporary Internet Leased Line and Event WiFi in India | Webpix',
    description=('Temporary internet leased line and event WiFi in India: dedicated 1:1 lines over fibre or RF, '
                 'Ruckus WiFi and engineers on site, for Google, IBM and GSMA.'),
    h1='Temporary Internet Leased Line and Event WiFi in India',
    lead=('We arrange a dedicated internet line to your venue, build the WiFi and wired network around your room, '
          'and keep our own engineers on site until the event ends. For more than 15 years, across India.'),
    proof='Google, IBM, GSMA, YouTube, Amazon and Maruti Suzuki have run events in India on our lines.',
    intl=('Email us your venue and dates. We work in English and Hindi on India Standard Time (UTC+5:30), '
          'and we have run the internet for the India editions of events by GSMA, IBM and Google.'),
    reply='Share your dates and headcount, and we’ll come back with a bandwidth, camera and WiFi plan within a day.',
)

# ---------------------------------------------------------------- service page copy (from the live page, lightly edited)
SERVICE = dict(
    path='/services/temporary-internet-leased-line-event-wifi-india',
    title='Temporary Internet Leased Line and Event WiFi Services, India',
    description=('Temporary internet leased line and high-density event WiFi in India - Ruckus access points, '
                 'on-site controller and dedicated 1:1 bandwidth for every event.'),
    crumb='Temporary Internet Leased Line and Event WiFi',
    h1='Temporary Internet Leased Line and Event WiFi That Hold Up Under Real Attendee Load',
    lead=('Most “event WiFi” problems aren’t really internet problems. They’re enterprise wireless network design problems. '
          'A venue can have excellent internet and still deliver unusable WiFi if the access points, controller and channel planning '
          'aren’t built for hundreds of devices connecting in one room at once. This is the layer Webpix specialises in.'),
    how=('We deploy Ruckus access points managed by an on-site Ruckus ZoneDirector hardware controller, not a cloud-based controller, '
         'so the network keeps functioning locally even if there’s ever a hiccup upstream. Each access point is placed and configured, '
         'with wide, narrow or omni-directional antenna patterns, based on the actual shape of the room and expected device density, '
         'not a one-size-fits-all setting.'),
    included=[
        'Site-specific access point placement and channel planning to avoid co-channel interference in high-density rooms',
        'Ruckus ZoneDirector hardware controller, on site',
        'Dedicated, 1:1 bandwidth paired with the WiFi network, not shared pool bandwidth',
        'Wired backbone (CAT-5/fibre) engineered around your venue’s layout',
        'On-site engineers monitoring the network throughout the event, not just at setup',
    ],
    proven=('We have delivered enterprise WiFi for 7,000 visitors at IG Indoor Stadium, Delhi (the Maruti Ignis launch) and for IBM’s '
            'Global Think Forum India at The Leela Ambience, Gurugram, attended by Sunil Bharti Mittal, alongside WiFi and networking '
            'for Google for India, YouTube Brandcast and Google Developer Days.'),
    proven_keys=['ignis', 'ibm', 'gfi', 'gdd'],
    kinds_lead=('Different events stress a WiFi network in different ways. A wedding’s challenge, video streaming to family in one dense '
                'reception hall, is nothing like a trade show’s, with hundreds of exhibitor devices and all-day density. Each has its own page:'),
    outside=('Working outside Delhi? The {cities} shows where our Temporary Internet Leased Line and Event WiFi has already been deployed, '
             'city by city, with venues and dated records.'),
    own=('You do not have to take the internet line from us. If the venue or your own team has already arranged it, we can deploy and run '
         'just the WiFi and wired LAN on that connection; our page on {managed} explains both ways of working with us.'),
    short=('Not every event is planned months ahead. If yours is close, start with {s1} or {s2}. For a one-day or two-day event, our pages on '
           '{s3} and the {s4} cover the WiFi and the line separately.'),
    faq=[
        ('What is included in Webpix Temporary Internet Leased Line and Event WiFi?',
         'Site-specific Ruckus access point placement and channel planning, an on-site Ruckus ZoneDirector hardware controller, a dedicated 1:1 '
         'internet line paired with the WiFi, a wired CAT-5/fibre backbone and on-site engineers monitoring the network for the whole event, '
         'all from our own inventory.'),
        ('Why does event WiFi fail even when the venue has good internet?',
         'Because most event WiFi problems are wireless design problems, not internet problems. Hundreds of devices on too few access points, '
         'poor channel planning or a cloud controller that loses its link all cause drops, even on a fast line. We plan access points, channels '
         'and the controller around the room and the crowd.'),
        ('Does Webpix provide Temporary Internet Leased Line and Event WiFi outside Delhi?',
         'Yes. Webpix deploys Temporary Internet Leased Line and Event WiFi across India, with recorded events in Delhi NCR, Mumbai, Bengaluru, '
         'Hyderabad, Kolkata, Jaipur, Goa, Ahmedabad, Coimbatore and Odisha. Our own engineers travel with our own access points, controller '
         'and networking gear.'),
    ],
    related=('Two services sit closest to this one: {bw}, which covers the line itself, and {ap}, which covers the hardware in the room.'),
    infographic=dict(base='temporary-internet-leased-line-event-wifi-india-infographic', w=1080, h=1080,
                     alt=('What every Webpix deployment includes, from the dedicated 1:1 line and on-site Ruckus ZoneDirector controller '
                          'to the engineers who stay for the event.')),
)

# preview files sit flat inside each option folder (with that option's own assets/) so they open from disk in any browser
PREVIEW_PAGES = {'/': 'index.html', SERVICE['path']: 'temporary-internet-leased-line-event-wifi-india.html'}
