"""SEO map for the overhauled webpix.in: one primary keyword per URL, unique titles (<=60 chars),
unique meta descriptions (140-158 chars) and H1s aligned with the title.

Policy (decided 30 Nov 2026):
- Keep every existing URL (they are already descriptive, lowercase-hyphenated and partly indexed);
  renaming 90 URLs would reset signals for little gain.
- Consolidate the urgent / short-notice cluster: three pages fold into
  /services/urgent-temporary-internet-for-event-india (301 at go-live). The short-term leased line page stays
  for the separate "for a few days" intent.
- Titles lead with the page's own keyword (place, venue, event type or brand), not the shared long phrase,
  so results stop looking identical and nothing important is cut off at ~60 characters.
- The full name "Temporary Internet Leased Line and Event WiFi" stays in the homepage title and in body copy,
  H1s of the city/venue pages and the footer, so the brand term remains everywhere on the site.
"""

# path (site path, no .html) -> (title, meta description or None to keep the live one, h1 or None to keep)
MAP = {
'/': (
  'Temporary Internet Leased Line & Event WiFi India | Webpix',
  'Temporary internet leased line and event WiFi in India: 1:1 lines over fibre or RF, Ruckus WiFi and our own engineers on site, for Google, IBM and GSMA.',
  'Temporary Internet Leased Line and Event WiFi for Your Event Day'),

# ---------------------------------------------------------------- services
'/services/temporary-internet-leased-line-event-wifi-india': (
  'Event WiFi Services & Rental in India | Webpix',
  'Event WiFi services and rental in India: Ruckus access points, an on-site controller and a dedicated 1:1 line, planned around your crowd by our engineers.',
  None),
'/services/dedicated-internet-bandwidth-for-events-across-india': (
  'Temporary Internet for Events in India: 1:1 Leased Lines',
  None, None),
'/services/temporary-internet-event-wifi-access-points-india': (
  'High-Density Event WiFi Access Points (Ruckus) | Webpix',
  'High-density event WiFi in India: Ruckus access points placed one by one around your venue layout and device count, with wide, narrow or omni antennas.',
  'High-Density Event WiFi Access Points, Shaped Around the Room'),
'/services/temporary-internet-event-wifi-network-design-india': (
  'Event Network Design: Fibre, LAN Cabling & PtP Radio',
  'Event network design in India: optical fibre, CAT-5/6 cabling and point-to-point radio, with switches and WiFi engineered around your venue layout and crowd.',
  'End-to-End Event Network Design, Engineered Around Your Venue'),
'/services/temporary-internet-event-wifi-in-house-engineers-india': (
  'On-Site Event Network Engineers & Own Inventory | Webpix',
  'Our own engineers install, monitor and stay through your event, with every access point, switch, controller and camera from our own inventory across India.',
  'In-House Engineers and Our Own Inventory: Every AP, Camera and Cable'),
'/services/managed-event-wifi-wired-lan-deployment-india': (
  'Managed Event WiFi & Wired LAN on Your Internet | Webpix',
  'Already have internet at the venue? We deploy and run managed event WiFi and a wired LAN on it: Ruckus access points, controller, cabling and engineers.',
  None),
'/services/4k-cctv-surveillance-for-events-across-india': (
  '4K CCTV for Events in India: 8MP Cameras & NVR | Webpix',
  '4K CCTV surveillance for events in India: true 8MP Ultra HD cameras, NVR storage sized for multi-day recording and engineers on site, alongside event WiFi.',
  None),
'/services/urgent-temporary-internet-for-event-india': (
  'Urgent Event Internet & WiFi in India, on Short Notice',
  'Urgent event internet and WiFi in India: a dedicated line in 2–3 days on an existing fibre point or RF link, WiFi from our own stock and engineers on site.',
  'Urgent Event Internet and WiFi in India: What We Can Set Up in the Time You Have'),
'/services/internet-leased-line-for-short-term-india': (
  'Short-Term Internet Leased Line in India | Webpix',
  'Short-term internet leased line in India for events and temporary sites: dedicated 1:1 bandwidth on fibre or RF for your dates, one day or a multi-day run.',
  None),

'/services': ('Event Internet, WiFi & CCTV Services in India | Webpix',
  'All Webpix services in one place: temporary internet leased lines, event WiFi, access points, network design, 4K CCTV, on-site engineers and urgent setups.',
  'Temporary Internet Leased Line, Event WiFi and CCTV Services'),

# ---------------------------------------------------------------- hubs and company pages
'/cities': ('Temporary Internet & Event WiFi by City in India | Webpix',
  'Temporary internet leased line and event WiFi by city: Delhi NCR, Mumbai, Bengaluru, Hyderabad, Kolkata, Jaipur, Goa, Ahmedabad, Coimbatore and more.', None),
'/venues': ('Internet & Event WiFi at Delhi NCR Event Venues | Webpix',
  'Temporary internet and event WiFi at Delhi NCR venues we have served: Bharat Mandapam, India Expo Mart, Aerocity hotels, Vigyan Bhawan and stadiums.', None),
'/scenarios': ('Internet & Event WiFi by Event Type in India | Webpix', None, None),
'/guides': ('Event Internet, WiFi & CCTV Planning Guides | Webpix', None,
  'Guides to Temporary Internet Leased Line, Event WiFi and CCTV, From 15+ Years on Site'),
'/event-log': ('Event Internet & WiFi Case Studies and Deployment Log',
  'Dated case studies of Webpix work across India: temporary internet leased lines, event WiFi and 4K CCTV for conferences, launches, plants and motorsport.',
  'Case Studies and Deployment Log: Temporary Internet Leased Line, Event WiFi and CCTV'),
'/clients': ('Event Internet & WiFi Clients in India | Webpix', None,
  'Clients: Brands That Ran Their Events in India on Our Lines and WiFi'),
'/contact': ('Contact Webpix: Event Internet, WiFi & CCTV Quote', None,
  'Get a Quote for Temporary Internet, Event WiFi and CCTV: Tell Us About Your Event'),
'/faq/internet-event-wifi-cctv-faq-india': ('Event Internet, WiFi & CCTV FAQs, India | Webpix', 'Answers about temporary internet leased lines, event WiFi and 4K CCTV for conferences, weddings and large events in India: lead times, bandwidth, coverage.',
  'Questions About Temporary Internet Leased Line, Event WiFi and CCTV Rental'),
'/internet-event-wifi-cctv-pricing-scoping-india': ('Event Internet, WiFi & CCTV Pricing in India | Webpix', None, None),
'/about/internet-event-wifi-cctv-industries-served-india': ('Event Internet, WiFi & CCTV by Industry in India | Webpix', None,
  'Temporary Internet, Event WiFi and CCTV Across Sectors, From Auto Launches to Tech Summits'),
'/about/internet-event-wifi-cctv-infrastructure-experience-india': ('About Webpix: 15+ Years of Event Internet, WiFi & CCTV',
  'Webpix has built temporary internet leased lines, event WiFi and CCTV for events across India for 15+ years: sectors, portfolio and clients.',
  'About Webpix: 15+ Years of Temporary Internet Leased Line, Event WiFi and CCTV in India'),
'/about/internet-event-wifi-cctv-portfolio-india': ('Event Internet & WiFi Portfolio: Hundreds of Events', None,
  'Temporary Internet, Event WiFi and CCTV Portfolio: Hundreds of Events, One Standard'),
'/404': ('Page Not Found | Webpix', None, None),

# ---------------------------------------------------------------- guides (articles)
'/articles/internet-bandwidth-planning-for-events-india': ('Internet Bandwidth Planning for Events in India | Webpix',
  'How to size internet and event WiFi bandwidth in India by concurrent devices, usage and headroom, so conferences, launches and expos do not buffer.', None),
'/articles/temporary-internet-leased-line-for-events-across-india': ('Temporary Leased Lines for Events: What You Need to Know',
  'Temporary internet leased lines for events in India: fibre or RF, lead times, dedicated versus shared bandwidth and up to 100 Gbps where the venue allows it.', None),
'/articles/rf-wireless-link-vs-optical-fibre-internet-for-events-india': ('RF Wireless Link vs Optical Fibre for Event Internet', None, None),
'/articles/sim-bonding-vs-temporary-internet-leased-line-events-india': ('SIM Bonding vs Leased Line for Events: Lab Test Findings',
  'What our lab tests found when SIM-bonding routers met crowded venues in India: congestion, jitter and upload drops, compared with a 1:1 temporary leased line.',
  'Why SIM Bonding Is Not Ideal for Critical Events: Findings From Our Lab Tests'),
'/articles/temporary-internet-leased-line-vs-venue-wifi-for-events-india': ('Leased Line vs Venue WiFi for Events: Which One? | Webpix',
  'Temporary internet leased line or the venue WiFi? How event organisers in India can tell when a dedicated event line is worth it, and what changes on the day.', None),
'/articles/internet-event-wifi-access-points-for-large-venues-india': ('Event WiFi Access Points for Large Venues: A Guide',
  'How to choose and place event WiFi access points for large venues in India: capacity per access point, antenna patterns, controllers and what crowds change.',
  'Choosing Event WiFi Access Points for Large Venues in India'),
'/articles/event-cctv-surveillance-guide-india': ('Event CCTV Surveillance Guide for Organisers in India', None, None),

# ---------------------------------------------------------------- event types
'/scenarios/temporary-internet-event-wifi-corporate-conferences-summits-india': ('Internet & WiFi for Conferences and Summits in India', None, None),
'/scenarios/temporary-internet-event-wifi-product-launches-india': ('Internet & WiFi for Product Launches in India | Webpix', None, None),
'/scenarios/temporary-internet-event-wifi-trade-shows-exhibitions-india': ('Internet & WiFi for Trade Shows and Exhibitions, India',
  'Temporary internet and event WiFi for trade shows and exhibitions in India, planned across large halls with hundreds of exhibitor and visitor devices.', None),
'/scenarios/temporary-internet-event-wifi-sports-events-marathons-india': ('Internet & WiFi for Sports Events and Marathons, India',
  'Temporary internet and event WiFi for sports events and marathons in India: live timing systems, broadcast feeds and spectator zones, planned per venue.', None),
'/scenarios/temporary-internet-event-wifi-concerts-music-festivals-india': ('Internet & WiFi for Concerts and Music Festivals, India', None, None),
'/scenarios/temporary-internet-event-wifi-weddings-destination-weddings-india': ('Internet & WiFi for Weddings and Destination Weddings',
  'Temporary internet and event WiFi for weddings and destination weddings in India, including farmhouse and resort venues with no network infrastructure.', None),
'/scenarios/temporary-internet-event-wifi-government-public-sector-events-india': ('Internet & WiFi for Government and Public Sector Events',
  'Secure temporary internet leased lines and event WiFi for government and public sector events, summits and official gatherings across India.', None),
'/scenarios/temporary-internet-leased-line-construction-sites-remote-locations-india': ('Temporary Internet for Construction and Remote Sites',
  'Temporary internet leased line, WiFi and CCTV for construction sites and remote locations in India, where no network infrastructure exists yet.', None),

# ---------------------------------------------------------------- case studies
'/case-studies/amazon-fire-tv-stick-launch-internet-event-wifi-delhi': ('Amazon Fire TV Stick Launch: Internet & Event WiFi, Delhi', None, None),
'/case-studies/auto-expo-2014-2016-internet-event-wifi-greater-noida': ('Auto Expo 2014 & 2016: Internet & Event WiFi, Greater Noida', '100 Mbps dedicated internet with event WiFi and LAN for Maruti, Toyota and Honda at Auto Expo 2014 and 2016, Greater Noida: one of two providers on site.', None),
'/case-studies/auto-expo-2018-maruti-event-wifi': ('Auto Expo 2018: Event WiFi for Maruti | Webpix',
  'Complete event WiFi setup for Maruti at Auto Expo 2018, built for an exhibition floor where hundreds of visitor devices compete for the same signal.', None),
'/case-studies/coca-cola-internet-event-wifi-gurgaon': ('Coca-Cola, Gurgaon: 500 Mbps Internet & Event WiFi | Webpix', None, None),
'/case-studies/enterprise-internet-event-wifi-case-studies-india': ('Enterprise Event Internet & WiFi Case Studies, India', None, None),
'/case-studies/google-developer-days-internet-event-wifi-biec-bangalore': ('Google Developer Days: 2.7 Gbps Internet & WiFi, BIEC', None, None),
'/case-studies/google-for-india-internet-event-wifi-delhi': ('Google for India: 850 Mbps Internet & Event WiFi, Delhi', None, None),
'/case-studies/gsma-mobile-360-india-internet-event-wifi-leela-ambience-gurgaon': ('GSMA Mobile 360 India: Internet & Event WiFi, Gurgaon', None, None),
'/case-studies/hotstar-ipl-2018-internet-event-wifi-3-cities': ('Hotstar IPL 2018: Internet & Event WiFi in 3 Cities', None, None),
'/case-studies/ibm-global-think-forum-india-internet-event-wifi-leela-ambience-gurgaon': ('IBM Global Think Forum India: Internet & WiFi, Gurgaon', None, None),
'/case-studies/iffco-paradeep-virtual-plant-visit-roaming-wifi-odisha': ('IFFCO Paradeep, Odisha: Zero-Handoff Roaming WiFi | Webpix', None, None),
'/case-studies/iffco-sadan-elections-4k-cctv-delhi': ('IFFCO Elections, Delhi: 20 Ultra HD CCTV Cameras | Webpix',
  '20 Ultra HD CCTV cameras set up by Webpix at IFFCO Sadan, Saket, Delhi, IFFCO’s headquarters, for IFFCO’s internal elections in 2024 and in 2025.', None),
'/case-studies/internet-wifi-buddh-international-circuit-greater-noida-delhi-ncr': ('Internet & Event WiFi at Buddh International Circuit', None, None),
'/case-studies/internet-wifi-indian-racing-league-chennai-hyderabad': ('Indian Racing League: Internet & WiFi, Chennai & Hyderabad',
  'Dedicated internet and event WiFi for the Indian Racing League in Chennai and Hyderabad, rebuilt to the same standard at each stop by our own engineers.', None),
'/case-studies/letv-launch-internet-event-wifi-hyatt': ('LeTV Launch, Hyatt Regency Delhi: Leased Line in One Day', None, None),
'/case-studies/maruti-ignis-launch-internet-event-wifi-ig-indoor-stadium-delhi': ('Maruti Ignis Launch: Event WiFi for 7,000 Visitors, Delhi', None, None),
'/case-studies/novartis-multi-city-internet-event-wifi-india': ('Novartis Multi-City Event: Internet & Event WiFi, India',
  'Two 400 Mbps dedicated internet lines per city, with event WiFi and networking, for a multi-city Novartis event in India in July 2018, one standard per stop.', None),
'/case-studies/royal-enfield-rider-mania-event-wifi-goa': ('Royal Enfield Rider Mania, Goa: Event WiFi | Webpix',
  'Event WiFi for Royal Enfield Rider Mania in Goa, planned across a large open-air ground at Vagator where there was no fixed network infrastructure to rely on.', None),
'/case-studies/thermo-fisher-internet-event-wifi-leonia-holistic-destination-hyderabad': ('Thermo Fisher, Hyderabad: Internet & Event WiFi | Webpix', None, None),
'/case-studies/vivo-mobile-launch-internet-event-wifi': ('Vivo Mobile Launch: Internet & Event WiFi | Webpix', None, None),
'/case-studies/youtube-brandcast-internet-event-wifi-nsci-dome-mumbai': ('YouTube Brandcast, NSCI Dome Mumbai: Internet & WiFi', None, None),
}

# ---------------------------------------------------------------- cities and venues follow one pattern each
CITY_NAMES = {
 'ahmedabad-gandhinagar': 'Ahmedabad & Gandhinagar', 'bangalore': 'Bangalore', 'coimbatore': 'Coimbatore',
 'delhi-ncr': 'Delhi NCR', 'goa': 'Goa', 'gurgaon': 'Gurgaon', 'hyderabad': 'Hyderabad', 'jaipur': 'Jaipur',
 'kolkata': 'Kolkata', 'mumbai': 'Mumbai', 'noida-greater-noida': 'Noida & Greater Noida',
 'paradeep-odisha': 'Paradeep, Odisha', 'prayagraj-uttar-pradesh': 'Prayagraj & Uttar Pradesh'}
CITY_META_FIX = {
 'hyderabad': 'Temporary internet leased line and event WiFi in Hyderabad: 2 × 200 Mbps for Thermo Fisher, racing-circuit networks and fibre up to 100 Gbps where feasible.',
 'jaipur': 'Temporary internet leased line and event WiFi in Jaipur, delivered at the Fairmont Jaipur; lines from 250 Mbps to 100 Gbps for hotels, weddings, conferences.',
 'mumbai': 'Temporary internet leased line and event WiFi in Mumbai: 44+ recorded networks, 2 × 400 Mbps for YouTube Brandcast, fibre up to 100 Gbps where feasible.',
 'prayagraj-uttar-pradesh': 'Temporary internet leased line and event WiFi in Prayagraj and Uttar Pradesh: event networks at Milan Palace and IFFCO units, lines up to 100 Gbps.',
 'bangalore': 'Temporary internet leased line and event WiFi in Bengaluru: 2.7 Gbps from 3 ISPs for Google Developer Days at BIEC, up to 100 Gbps where feasible.',
}
for slug, name in CITY_NAMES.items():
    t = f'Temporary Internet & Event WiFi in {name}'
    if len(t) + 9 <= 60:
        t += ' | Webpix'
    MAP[f'/cities/temporary-internet-leased-line-event-wifi-{slug}'] = (t, CITY_META_FIX.get(slug), None)

VENUE_TITLES = {
 'andaz-aerocity-delhi': 'Andaz Delhi, Aerocity',
 'arun-jaitley-stadium-delhi': 'Arun Jaitley Stadium, Delhi',
 'bharat-mandapam-delhi': 'Bharat Mandapam, Delhi',
 'crowne-plaza-okhla-delhi': 'Crowne Plaza Okhla, Delhi',
 'hyatt-regency-delhi': 'Hyatt Regency Delhi',
 'india-expo-centre-mart-greater-noida': 'India Expo Mart, Greater Noida',
 'indira-gandhi-arena-delhi': 'Indira Gandhi Arena, Delhi',
 'jawaharlal-nehru-stadium-delhi': 'Jawaharlal Nehru Stadium, Delhi',
 'jw-marriott-aerocity-delhi': 'JW Marriott Aerocity, Delhi',
 'kamani-auditorium-delhi': 'Kamani Auditorium, Delhi',
 'leela-ambience-convention-hotel-delhi': 'Leela Ambience Convention Hotel',
 'leela-ambience-gurugram': 'The Leela Ambience Gurugram',
 'manohar-parrikar-idsa-delhi': 'MP-IDSA, New Delhi',
 'nsic-exhibition-grounds-delhi': 'NSIC Exhibition Grounds, Delhi',
 'pullman-aerocity-delhi': 'Pullman Aerocity, Delhi',
 'siri-fort-auditorium-delhi': 'Siri Fort Auditorium, Delhi',
 'taj-palace-new-delhi': 'Taj Palace, New Delhi',
 'talkatora-stadium-delhi': 'Talkatora Stadium, Delhi',
 'tau-devi-lal-sports-complex-gurugram': 'Tau Devi Lal Sports Complex',
 'vigyan-bhawan-delhi': 'Vigyan Bhawan, Delhi',
 'yashobhoomi-delhi': 'Yashobhoomi, Delhi',
}
VENUE_META_FIX = {
 'bharat-mandapam-delhi': 'Temporary internet leased line and event WiFi at Bharat Mandapam, Pragati Maidan, Delhi: dedicated lines and WiFi for expos, trade fairs and summits.',
 'hyatt-regency-delhi': 'Temporary internet leased line and event WiFi at Hyatt Regency Delhi, Bhikaiji Cama Place: delivered for Google for India and the one-day LeTV launch.',
 'indira-gandhi-arena-delhi': 'Temporary internet leased line and event WiFi at Indira Gandhi Arena, IP Estate, Delhi: arena-wide WiFi for 7,000 visitors at the Maruti Ignis launch.',
 'jawaharlal-nehru-stadium-delhi': 'Temporary internet leased line and event WiFi at Jawaharlal Nehru Stadium, New Delhi, delivered for Google for India alongside Hyatt Regency Delhi.',
 'arun-jaitley-stadium-delhi': 'Temporary internet leased line and event WiFi at Arun Jaitley Stadium, New Delhi, for cricket match days, IPL fixtures and sporting ceremonies.',
 'kamani-auditorium-delhi': 'Temporary internet leased line and event WiFi at Kamani Auditorium, Mandi House, Delhi, for theatre festivals, recitals, seminars and live streams.',
 'talkatora-stadium-delhi': 'Temporary internet leased line and event WiFi at Talkatora Stadium, Central Delhi, for concerts, comedy shows, conventions and boxing tournaments.',
 'manohar-parrikar-idsa-delhi': 'Temporary internet leased line and event WiFi at MP-IDSA, New Delhi: dedicated connectivity for seminars, conferences and strategic policy dialogues.',
 'leela-ambience-convention-hotel-delhi': 'Temporary internet leased line and event WiFi at The Leela Ambience Convention Hotel, Delhi, delivered for the RBI-OECD financial education symposium.',
}
for slug, name in VENUE_TITLES.items():
    t = f'Internet & Event WiFi at {name}'
    if len(t) + 9 <= 60:
        t += ' | Webpix'
    MAP[f'/venues/temporary-internet-leased-line-event-wifi-{slug}'] = (t, VENUE_META_FIX.get(slug), None)

# ---------------------------------------------------------------- consolidation (301 at go-live)
MERGED = {
 '/services/temporary-internet-on-short-notice-india': '/services/urgent-temporary-internet-for-event-india',
 '/services/urgent-event-wifi-for-short-duration-india': '/services/urgent-temporary-internet-for-event-india',
 '/services/rapid-deployment-event-internet-connectivity-india': '/services/urgent-temporary-internet-for-event-india',
 # 3 Dec 2026: short case studies folded into the event log; About, Portfolio, Industries and Clients joined into one About page
 '/case-studies/internet-wifi-indian-racing-league-chennai-hyderabad': '/event-log',
 '/case-studies/royal-enfield-rider-mania-event-wifi-goa': '/event-log',
 '/case-studies/iffco-sadan-elections-4k-cctv-delhi': '/event-log',
 '/case-studies/google-for-india-internet-event-wifi-delhi': '/event-log',
 '/case-studies/youtube-brandcast-internet-event-wifi-nsci-dome-mumbai': '/event-log',
 '/case-studies/vivo-mobile-launch-internet-event-wifi': '/event-log',
 '/case-studies/thermo-fisher-internet-event-wifi-leonia-holistic-destination-hyderabad': '/event-log',
 '/case-studies/novartis-multi-city-internet-event-wifi-india': '/event-log',
 '/case-studies/hotstar-ipl-2018-internet-event-wifi-3-cities': '/event-log',
 '/case-studies/auto-expo-2018-maruti-event-wifi': '/event-log',
 '/case-studies/auto-expo-2014-2016-internet-event-wifi-greater-noida': '/event-log',
 '/case-studies/enterprise-internet-event-wifi-case-studies-india': '/event-log',
 '/case-studies/google-developer-days-internet-event-wifi-biec-bangalore': '/event-log',
 '/case-studies/amazon-fire-tv-stick-launch-internet-event-wifi-delhi': '/event-log',
 '/case-studies/maruti-ignis-launch-internet-event-wifi-ig-indoor-stadium-delhi': '/event-log',
 '/case-studies/ibm-global-think-forum-india-internet-event-wifi-leela-ambience-gurgaon': '/event-log',
 '/case-studies/gsma-mobile-360-india-internet-event-wifi-leela-ambience-gurgaon': '/event-log',
 '/case-studies/letv-launch-internet-event-wifi-hyatt': '/event-log',
 '/case-studies/coca-cola-internet-event-wifi-gurgaon': '/event-log',
 '/clients': '/about/internet-event-wifi-cctv-infrastructure-experience-india',
 '/about/internet-event-wifi-cctv-portfolio-india': '/about/internet-event-wifi-cctv-infrastructure-experience-india',
 '/about/internet-event-wifi-cctv-industries-served-india': '/about/internet-event-wifi-cctv-infrastructure-experience-india',
}
