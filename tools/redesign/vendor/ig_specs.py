"""Infographic specs for the 71 pages that had no content image (20 Nov 2026).

Every figure here is taken from the page itself or from the event log / case studies on the site.
Each spec: path (page file), img (base name), where (insert rule), alt, cap + engine fields.
"""
import html

IMG_DIR = '/assets/img/infographics/'
esc = lambda t: html.escape(t, quote=True)

LEAD = ('panel', 'Time to go live', [('bars', [
    ('Existing fibre point', None, 2, 3, '2-3 days'),
    ('New fibre run', 'sometimes longer by location', 4, 8, '4-8 days'),
    ('RF link', 'weather and line of sight permitting', 2, 3, '2-3 days'),
], 11.5, 330)], {'cls': 'white', 'ic': 'clock'})

LEAD_STRIP = ('panel', 'Time to go live', [('strip', [
    ('2-3 days', 'existing fibre point'), ('4-8 days', 'new fibre run, sometimes longer'), ('2-3 days', 'RF link, line of sight permitting')])],
    {'cls': 'white', 'ic': 'clock'})

SPECS = []

def add(path, img, where='after_p', **kw):
    kw.update(path=path, img=img, where=where)
    SPECS.append(kw)

# ----------------------------------------------------------------------------------------- VENUES
def venue(stem, eyebrow, h1, sub, flow_title, spaces, pts, alt, cap, tag='Delivered here', h1cls='', ghost=False):
    add(f'venues/{stem}.html', f'{stem}-infographic', acc='blue', eyebrow=eyebrow, tag=tag, tagghost=ghost, h1=h1, h1cls=h1cls, sub=sub,
        body=[('cols',
               [('panel', flow_title, [('flow', [
                   [{'t': 'Fibre line', 's': 'up to 100 Gbps', 'ic': 'cable'},
                    {'t': 'RF link', 's': 'backup or fast start', 'ic': 'rf'}],
                   {'t': 'Router and firewall', 's': 'each network kept separate', 'ic': 'router'},
                   {'t': 'Ruckus WiFi + wired LAN', 's': spaces, 'ic': 'wifi'},
               ])], {'cls': 'grow'})],
               [('panel', 'What we plan for', [('pts', pts)], {'cls': 'plain grow'})],
               ('1.06fr', '1fr', True)),
              LEAD_STRIP],
        alt=alt, cap=cap)

venue('temporary-internet-leased-line-event-wifi-bharat-mandapam-delhi', 'Venue guide · New Delhi', 'Bharat Mandapam',
      'Pragati Maidan, Central Delhi · expos, trade fairs and summits', 'From line to hall',
      'halls, plenary, registration, press',
      [('Your own line and network', "not the complex's shared pool"), ('Registration wired first', 'queues peak in the first hour'),
       ('Second path for plenaries', 'keynotes and webcasts stay live')],
      'Bharat Mandapam infographic: Temporary Internet Leased Line and Event WiFi set-up at Pragati Maidan, from fibre or RF link to WiFi and LAN, with lead times',
      'How our dedicated line reaches a Bharat Mandapam hall, the three things we plan for first, and how long each type of connection takes to go live.')

venue('temporary-internet-leased-line-event-wifi-yashobhoomi-delhi', 'Venue guide · Dwarka, New Delhi', 'Yashobhoomi (IICC)',
      'Sector 25, Dwarka · exhibitions, launches and concerts', 'From line to hall',
      'exhibition halls, convention centre, stalls',
      [('Cable routes agreed at build-up', 'not on the morning of the show'), ('Wired ports for exhibitors', 'billing and demo machines off visitor WiFi'),
       ('A priority link for launches', 'the convention centre kept off show-floor traffic')],
      'Yashobhoomi (IICC) Dwarka infographic: how Webpix can provide a Temporary Internet Leased Line and Event WiFi for exhibitions, launches and concerts',
      'What Webpix can provide at Yashobhoomi: one dedicated line split into exhibitor, visitor and convention-centre networks, with cabling agreed during build-up.',
      tag='Can provide', ghost=True)

venue('temporary-internet-leased-line-event-wifi-india-expo-centre-mart-greater-noida', 'Venue guide · Greater Noida', 'India Expo Centre & Mart',
      'Knowledge Park II · lines and WiFi for Maruti, Honda and Hyundai', 'From line to stand',
      'pavilion screens, demo stations, press',
      [('One line per stand', 'its own firewall and WiFi name'), ('Configurators and LED walls wired', 'before the doors open'),
       ('A separate uplink for press', 'live coverage off visitor traffic')],
      'India Expo Centre & Mart, Greater Noida infographic: Temporary Internet Leased Line and Event WiFi for brand pavilions, as delivered for Maruti, Honda and Hyundai',
      'A brand pavilion at India Expo Mart treated as its own site - one line, one firewall and one WiFi name per stand - the way we set up Maruti, Honda and Hyundai.')

venue('temporary-internet-leased-line-event-wifi-nsic-exhibition-grounds-delhi', 'Venue guide · Okhla, South Delhi', 'NSIC Exhibition Grounds',
      'Okhla Phase III · consumer expos, conventions and fairs', 'From line to hall',
      'hangar halls, gates, food courts, stages',
      [('Gates and payments first', "scanners on a network visitors can't reach"), ('Access points angled hall by hall', 'metal hangar roofs reflect signal'),
       ('Weatherproof outdoor coverage', 'food courts and open-air stages')],
      'NSIC Exhibition Grounds Okhla infographic: Temporary Internet Leased Line and Event WiFi for hangar halls, ticket gates, payments and outdoor stages',
      'Setting up NSIC Grounds for a ticketed consumer show: gate scanners and payment points come first, then the hangar halls are covered one by one.')

venue('temporary-internet-leased-line-event-wifi-leela-ambience-convention-hotel-delhi', 'Venue guide · East Delhi', 'Leela Ambience Convention Hotel',
      'Shahdara · RBI-OECD symposium on financial education', 'From line to ballroom',
      'ballroom, breakouts, organiser, media',
      [('Three separate networks', 'delegates, organiser office, media table'), ('Our own access points', "placed for each session's seating"),
       ('Cover into the evening', 'dinners and late sessions included')],
      'Leela Ambience Convention Hotel Delhi infographic: Temporary Internet Leased Line and Event WiFi for summits, as supplied for the RBI-OECD symposium',
      'How we plan a summit at The Leela Ambience Convention Hotel, Shahdara, where we supplied internet and WiFi for the RBI-OECD symposium on financial education.',
      h1cls='m')

venue('temporary-internet-leased-line-event-wifi-pullman-aerocity-delhi', 'Venue guide · Aerocity, New Delhi', 'Pullman New Delhi Aerocity',
      'Next to IGI Airport · fly-in conferences, town halls, launches', 'From line to ballroom',
      'stage feed, delegates, press',
      [('A wired stage feed', 'steady upload for hybrid town halls'), ('Extra capacity near the stage', 'press and influencers post at once'),
       ('WiFi sized by devices', 'delegates carry several each')],
      'Pullman New Delhi Aerocity infographic: Temporary Internet Leased Line and Event WiFi for hybrid town halls, launches and fly-in conferences',
      'Hybrid town halls at Pullman Aerocity depend on upload, so the stage feed is wired to our line and the WiFi is sized by devices, not by the guest list.',
      h1cls='m')

venue('temporary-internet-leased-line-event-wifi-jw-marriott-aerocity-delhi', 'Venue guide · Aerocity, New Delhi', 'JW Marriott New Delhi Aerocity',
      'Executive summits, gala dinners and conferences', 'From line to ballroom',
      'presenters, demo stations, guests',
      [('Presenters and demos wired', 'a key talk never depends on WiFi'), ('A private guest network', 'apart from staff and vendor devices'),
       ('Discreet access points', 'clear of decor, stage and photo areas')],
      'JW Marriott New Delhi Aerocity infographic: Temporary Internet Leased Line and Event WiFi for executive summits and gala dinners',
      'For executive audiences at JW Marriott Aerocity, presenter laptops and demos are wired first and invited guests get a private network of their own.',
      h1cls='s')

venue('temporary-internet-leased-line-event-wifi-andaz-aerocity-delhi', 'Venue guide · Aerocity, New Delhi', 'Andaz Delhi',
      'Aerocity · conferences, product previews, smaller conventions', 'From line to room',
      'event rooms, demo devices, streams',
      [('More low-power access points', 'compact rooms fill quickly'), ('A closed demo network', 'guests cannot join it'),
       ('Encoder wired to the line', 'for any live stream')],
      'Andaz Delhi Aerocity infographic: Temporary Internet Leased Line and Event WiFi for product previews, conferences and live streams',
      "Andaz Delhi's compact event rooms suit more low-power access points, and product previews get a closed network for demo devices.")

venue('temporary-internet-leased-line-event-wifi-taj-palace-new-delhi', 'Venue guide · Chanakyapuri', 'Taj Palace, New Delhi',
      'Diplomatic Enclave · summits, showcases and lawn galas', 'From line to lawn',
      'halls, lawns, delegations, press rooms',
      [('Secured networks per delegation', 'press rooms get their own credentials'), ('Discreet outdoor access points', 'for events on the lawns'),
       ('Installs timed to protocol', 'around security checks and schedules')],
      'Taj Palace New Delhi infographic: Temporary Internet Leased Line and Event WiFi for diplomatic summits, brand showcases and lawn events',
      'At Taj Palace in the Diplomatic Enclave, delegations and press get separate secured networks, and our install windows follow the protocol schedule.')

venue('temporary-internet-leased-line-event-wifi-leela-ambience-gurugram', 'Venue guide · Gurugram', 'The Leela Ambience Gurugram',
      'NH-48 · GSMA Mobile 360 India and IBM Think Forum', 'From line to floor',
      'plenary, breakouts, registration, VIP',
      [('Capacity room by room', 'plenary, breakouts and registration'), ('Lines from two providers', 'cover for an outage at one ISP'),
       ('A quiet VIP network', 'for speaker and VIP areas')],
      'Leela Ambience Gurugram infographic: Temporary Internet Leased Line and Event WiFi for summits, as delivered for GSMA Mobile 360 India and IBM',
      "The Leela Ambience Gurugram, where GSMA Mobile 360 India and IBM's Global Think Forum ran on our lines: WiFi room by room and two internet providers.",
      h1cls='m')

venue('temporary-internet-leased-line-event-wifi-hyatt-regency-delhi', 'Venue guide · South Delhi', 'Hyatt Regency Delhi',
      'Bhikaiji Cama Place · where we ran Google for India', 'From line to ballroom',
      'seating, stage, pre-function area',
      [('Access points by seating and stage', 'the keynote is the peak'), ('Streams on their own path', 'separate from audience WiFi'),
       ('Pre-function coverage', 'registration and networking breaks')],
      'Hyatt Regency Delhi infographic: Temporary Internet Leased Line and Event WiFi for ballroom launches, as used for Google for India',
      'Ballroom launches at Hyatt Regency Delhi, where we ran Google for India, peak at the keynote, so access points cluster around the seating and stage.')

venue('temporary-internet-leased-line-event-wifi-crowne-plaza-okhla-delhi', 'Venue guide · Okhla, New Delhi', 'Crowne Plaza Okhla',
      'Corporate meetings, conferences and training days', 'From line to room',
      'trainers, attendees, client systems',
      [('Sized for all-day cloud use', 'not one keynote burst'), ("Trainers' laptops wired", 'screen sharing at the front'),
       ('Works with your VPN', 'for sessions on client systems')],
      'Crowne Plaza New Delhi Okhla infographic: Temporary Internet Leased Line and Event WiFi for training programmes, workshops and conferences',
      'Workshops at Crowne Plaza Okhla run on cloud tools all day, so the line is sized for steady use and trainer laptops are wired at the front of the room.')

venue('temporary-internet-leased-line-event-wifi-siri-fort-auditorium-delhi', 'Venue guide · South Delhi', 'Siri Fort Auditorium',
      'August Kranti Marg · concerts, film festivals, keynotes', 'From line to auditorium',
      'foyer desks, press, control booth',
      [('Foyer desks connected first', 'accreditation opens hours early'), ('Access points out of sight', 'clear of stage and projection paths'),
       ('Wired press positions', 'close to the control booth')],
      'Siri Fort Auditorium Delhi infographic: Temporary Internet Leased Line and Event WiFi for concerts, film festivals and keynote events',
      'Siri Fort Auditorium set-ups start with the foyer accreditation desks and keep every access point clear of stage sightlines and projection paths.')

venue('temporary-internet-leased-line-event-wifi-vigyan-bhawan-delhi', 'Venue guide · Central Delhi', 'Vigyan Bhawan',
      'Maulana Azad Road · policy conclaves and award ceremonies', 'From line to hall',
      'delegates, media centre, organiser',
      [('A wired media centre', 'its own uplink for broadcasters'), ('Segmented delegate WiFi', 'password-protected'),
       ('Backup path for ceremonies', 'kept ready to take over')],
      'Vigyan Bhawan New Delhi infographic: Temporary Internet Leased Line and Event WiFi for policy conclaves, media centres and live award ceremonies',
      'Official events at Vigyan Bhawan run to tight protocol windows: a wired media centre with its own uplink and a standby path for ceremonies broadcast live.')

venue('temporary-internet-leased-line-event-wifi-kamani-auditorium-delhi', 'Venue guide · Mandi House', 'Kamani Auditorium',
      'Mandi House · theatre festivals, concerts, cultural shows', 'From line to auditorium',
      'box office, control booth, green rooms',
      [('Box office wired', 'ticket validation keeps queues moving'), ('A reserved stream path', 'from the control booth'),
       ('A hidden staff network', 'green rooms and festival office')],
      'Kamani Auditorium Mandi House infographic: Temporary Internet Leased Line and Event WiFi for theatre festivals, recitals and live streams',
      'At Kamani Auditorium the audience needs little WiFi, so the line is planned around the box office, the festival office and any live stream.')

venue('temporary-internet-leased-line-event-wifi-manohar-parrikar-idsa-delhi', 'Venue guide · New Delhi', 'MP-IDSA',
      'Manohar Parrikar Institute for Defence Studies and Analyses', 'From line to seminar hall',
      'conference PC, guests, recording',
      [('Conference PC wired', 'remote speakers join over video'), ('Guest WiFi kept apart', 'from institute and organiser systems'),
       ('A reserved recording path', 'for recording and live streams')],
      'MP-IDSA New Delhi infographic: Temporary Internet Leased Line and Event WiFi for hybrid seminars, policy dialogues and recordings',
      'Hybrid seminars at MP-IDSA bring remote speakers in by video, so the conference PC is wired straight to the dedicated line.')

venue('temporary-internet-leased-line-event-wifi-jawaharlal-nehru-stadium-delhi', 'Venue guide · Lodhi Road, New Delhi', 'Jawaharlal Nehru Stadium',
      'Where we built the stadium-side network for Google for India', 'From line to stadium',
      'concourses, halls, control room',
      [('WiFi zone by zone', 'concourses and halls sized separately'), ('Fibre between zones', 'copper cannot span stadium distances'),
       ('Production and press wired', "plus the organiser's control room")],
      'Jawaharlal Nehru Stadium Delhi infographic: Temporary Internet Leased Line and Event WiFi zones and fibre runs, at the venue of Google for India',
      'Jawaharlal Nehru Stadium, where we built the stadium-side network for Google for India: how we plan WiFi zones, fibre runs and wired production links.',
      h1cls='m')

venue('temporary-internet-leased-line-event-wifi-indira-gandhi-arena-delhi', 'Venue guide · IP Estate, New Delhi', 'Indira Gandhi Arena',
      'IG Indoor Stadium · Maruti Ignis launch for 7,000 visitors', 'From line to arena',
      'seating bowl, floor, stage, social walls',
      [('Access points above the bowl', 'each serves its own block of seats'), ('Social media walls wired', 'kept off the audience network'),
       ('Separate floor and stage capacity', 'for crews and performers')],
      'Indira Gandhi Arena (IG Indoor Stadium) infographic: Temporary Internet Leased Line and Event WiFi for the seating bowl, as for the Maruti Ignis launch',
      'How we cover the IG Indoor Stadium bowl, where we connected the Maruti Ignis launch for 7,000 visitors: access points by seating block and wired social walls.')

venue('temporary-internet-leased-line-event-wifi-talkatora-stadium-delhi', 'Venue guide · Central Delhi', 'Talkatora Stadium',
      "Near President's Estate · concerts, comedy, fight nights", 'From line to arena',
      "gates, officials' table, broadcast",
      [('Gate scanners tested early', 'working before the doors open'), ('Scoring wired at the table', 'for tournament results'),
       ('A reserved broadcast path', 'for streams and recordings')],
      'Talkatora Stadium Delhi infographic: Temporary Internet Leased Line and Event WiFi for concerts, comedy shows and boxing tournaments',
      'Fight nights and comedy specials at Talkatora are often streamed, so the broadcast path is planned alongside the gate scanners and scoring tables.')

venue('temporary-internet-leased-line-event-wifi-arun-jaitley-stadium-delhi', 'Venue guide · New Delhi', 'Arun Jaitley Stadium',
      'Feroz Shah Kotla · cricket matches and ceremonies', 'From line to stands',
      'hospitality, sponsors, staff, media',
      [('Own WiFi for hospitality', 'boxes and sponsor zones'), ('Radio links between stands', 'where cables are impractical'),
       ('Weather-rated access points', 'secured against the crowd')],
      'Arun Jaitley Stadium Delhi infographic: Temporary Internet Leased Line and Event WiFi for cricket match days, hospitality boxes and sponsor zones',
      'An open-air cricket ground like Arun Jaitley Stadium needs weather-rated access points and point-to-point radio links between stands and outbuildings.')

venue('temporary-internet-leased-line-event-wifi-tau-devi-lal-sports-complex-gurugram', 'Venue guide · Gurugram', 'Tau Devi Lal Sports Complex',
      'Sector 38 · corporate tournaments and sports days', 'From line to grounds',
      'registration, scoring, stands, tent',
      [('Registration and scoring first', 'the day runs on their data'), ('Weatherproof access points', 'stands and hospitality tent'),
       ('Its own uplink for streams', 'if the event is streamed')],
      'Tau Devi Lal Sports Complex Gurugram infographic: Temporary Internet Leased Line and Event WiFi for corporate tournaments and sports days',
      'Corporate sports days at Tau Devi Lal move people between grounds, so we cover registration, scoring and the stands instead of the whole complex.',
      h1cls='m')

# ----------------------------------------------------------------------------------------- CITIES
def city(key, eyebrow, h1, sub, stats, title, tiles, rec, alt, cap, h1cls=''):
    stem = f'temporary-internet-leased-line-event-wifi-{key}'
    add(f'cities/{stem}.html', f'{stem}-infographic', where='after_citystats', acc='teal', eyebrow=eyebrow, h1=h1, h1cls=h1cls, sub=sub,
        body=[('stats', stats), ('panel', title, [('grid', 2, tiles, {'grow': True})], {'cls': 'grow'}), ('rec', rec, 'pin')],
        alt=alt, cap=cap)

city('ahmedabad-gandhinagar', 'City guide · Gujarat', 'Ahmedabad & Gandhinagar',
     'Temporary Internet Leased Line and Event WiFi for summits, fairs and hotels',
     [('200 Mbps', 'dedicated line readily available'), ('Up to 100 Gbps', 'at fibre-fed venues, Gandhinagar and GIFT City'), ('2 lines', 'with failover when the event needs it')],
     'How we connect events here',
     [('building', 'Fibre to convention venues', 'Gandhinagar government and business summits'), ('briefcase', 'Lines into SG Highway hotels', 'for corporate meetings'),
      ('rf', 'RF links for open grounds', 'across the twin cities'), ('wifi', 'High-density WiFi', 'as on our Ahmedabad record')],
     '<b>On record:</b> high-density WiFi in Ahmedabad, October 2020<br><b>Can plan for:</b> Mahatma Mandir, Helipad Exhibition Centre, Narendra Modi Stadium',
     'Ahmedabad and Gandhinagar infographic: Temporary Internet Leased Line and Event WiFi options - 200 Mbps lines, fibre up to 100 Gbps, RF links and venues',
     'Event internet across Ahmedabad and Gandhinagar, from SG Highway hotels to Mahatma Mandir and GIFT City: line sizes, delivery methods and venues we can plan for.')

city('coimbatore', 'City guide · Tamil Nadu', 'Event internet in Coimbatore',
     'Temporary Internet Leased Line and Event WiFi for plant halls and hotels',
     [('300 Mbps', 'dedicated line readily available'), ('Up to 100 Gbps', 'over fibre where feasible'), ('1:1 line', "carried Alstom's live stream")],
     'How we connect Coimbatore events',
     [('factory', 'Lines into plant halls', "kept off the site's own network"), ('video', 'Stream encoder on cable', 'presenters wired too'),
      ('wifi', 'Access points for big halls', 'high ceilings, metal and machinery'), ('building', 'Fibre into hotels', 'for conferences in the city')],
     '<b>Worked at:</b> Alstom plant hall, Coimbatore<br><b>Can plan for:</b> CODISSIA Trade Fair Complex, Le Méridien Coimbatore',
     'Coimbatore infographic: Temporary Internet Leased Line and Event WiFi for plant halls and hotels, with the Alstom live-stream set-up',
     "Coimbatore plant and hotel events: a 300 Mbps line is ready to deploy, and Alstom's plant-hall event streamed live over a dedicated 1:1 line.")

city('gurgaon', 'City guide · Haryana', 'Event internet in Gurgaon',
     'Temporary Internet Leased Line and Event WiFi for summits and corporate events',
     [('19+', 'event WiFi networks on record'), ('500 Mbps', 'largest link recorded, for Coca-Cola'), ('2 ISPs', 'for GSMA Mobile 360 India')],
     'How we connect Gurgaon events',
     [('repeat', 'Two-provider designs', 'one ISP outage does not stop the programme'), ('building', 'Fibre into NH-48 hotels', 'and along Golf Course Road'),
      ('rf', 'RF links for sports grounds', 'far from a fibre cabinet'), ('cable', 'Wired drops on every job', 'registration, production and VIP rooms')],
     '<b>Worked at:</b> The Leela Ambience Gurugram (GSMA, IBM), Tau Devi Lal Sports Complex<br><b>Can plan for:</b> The Oberoi, Hyatt Regency Gurgaon, the Trident',
     'Gurgaon infographic: Temporary Internet Leased Line and Event WiFi record - 19+ networks, 500 Mbps for Coca-Cola, two-ISP builds for GSMA and IBM',
     'Gurgaon by the numbers: 19+ event WiFi networks, a 500 Mbps link for Coca-Cola and two-provider builds for summits such as GSMA Mobile 360 India.')

city('jaipur', 'City guide · Rajasthan', 'Event internet in Jaipur',
     'Temporary Internet Leased Line and Event WiFi for hotels, palaces and weddings',
     [('250 Mbps', 'dedicated line readily available'), ('Up to 100 Gbps', 'where a venue has a good fibre route'), ('2 lines', 'with automatic failover')],
     'How we connect Jaipur events',
     [('wifi', 'Extra access points', 'stone walls and courtyards block signal'), ('rf', 'RF to lawns and pavilions', 'outlying spaces at palace hotels'),
      ('cable', 'Fibre into city hotels', 'around C-Scheme and Tonk Road'), ('eye', 'Discreet placement', 'for weddings and heritage interiors')],
     '<b>Worked at:</b> Fairmont Jaipur<br><b>Can plan for:</b> JECC Sitapura, Birla Auditorium, Rambagh Palace',
     'Jaipur infographic: Temporary Internet Leased Line and Event WiFi for palace hotels, heritage venues and destination weddings',
     "Jaipur's stone walls and spread-out palace grounds shape the plan: extra access points indoors and RF links out to the lawns and pavilions.")

city('kolkata', 'City guide · West Bengal', 'Event internet in Kolkata',
     'Temporary Internet Leased Line and Event WiFi for New Town and Salt Lake',
     [('150 Mbps', 'dedicated line readily available'), ('Up to 100 Gbps', 'over fibre after a route check'), ('2 lines', 'for failover where the event needs it')],
     'How we connect Kolkata events',
     [('building', 'Fibre into hotels', 'and convention venues in New Town and Salt Lake'), ('wifi', 'Dual-band dense WiFi', 'as at The Westin Kolkata Rajarhat'),
      ('rf', 'RF links for open grounds', 'fairs and festivals'), ('lock', 'Separate networks', 'registration, staff and guests')],
     '<b>Worked at:</b> The Westin Kolkata Rajarhat, New Town (Aug 2018)<br><b>Can plan for:</b> Biswa Bangla, Science City, Milan Mela, ITC Royal Bengal',
     'Kolkata infographic: Temporary Internet Leased Line and Event WiFi for New Town and Salt Lake venues, including The Westin Kolkata Rajarhat',
     'Kolkata events from New Town hotels to Milan Mela: a 150 Mbps line ready to deploy and the dual-band WiFi we ran at The Westin Kolkata Rajarhat.')

city('noida-greater-noida', 'City guide · Uttar Pradesh', 'Noida & Greater Noida',
     'Temporary Internet Leased Line and Event WiFi for expos and motorsport',
     [('500 + 300', 'Mbps fibre and RF backup, IRL 2026'), ('100 Mbps', 'Auto Expo for Maruti, Toyota, Honda'), ('Up to 100 Gbps', 'where the fibre route allows')],
     'How we connect events here',
     [('repeat', 'Fibre plus RF backup', 'separate paths, as at Buddh Circuit'), ('store', 'A line per pavilion', 'at India Expo Mart'),
      ('video', 'Low-latency SRT video', 'from the circuit to broadcasters'), ('wifi', 'WiFi across a large site', 'team, media and hospitality areas')],
     '<b>Worked at:</b> India Expo Centre & Mart (Maruti, Honda, Hyundai)<br>Buddh International Circuit (Indian Racing League 2026)',
     'Noida and Greater Noida infographic: Temporary Internet Leased Line and Event WiFi with fibre plus RF backup at Buddh Circuit and India Expo Mart',
     'Greater Noida work at a glance: 500 Mbps fibre with a 300 Mbps RF backup for the Indian Racing League 2026, and a line per pavilion at India Expo Mart.')

city('paradeep-odisha', 'City guide · Odisha', 'Event internet in Paradeep',
     'Event WiFi and plant networks for industrial sites and city venues',
     [('~110', 'access points at IFFCO Paradeep, 5 GHz only'), ('~150 min', 'live plant visit on camera'), ('350 Mbps', 'dedicated line readily available')],
     'How we connect Odisha events',
     [('wifi', 'Roaming WiFi', 'along plant roads and through buildings'), ('zap', '5 GHz-only designs', 'speed and low latency over range'),
      ('cable', 'Dedicated leased lines', 'for plants, ports and city venues'), ('rf', 'RF between buildings', 'on large industrial sites')],
     '<b>Worked at:</b> IFFCO Paradeep plant - roaming WiFi on internet supplied by IFFCO<br><b>Can plan for:</b> Kalinga Stadium, Janata Maidan',
     'Paradeep Odisha infographic: roaming event WiFi with about 110 access points at IFFCO Paradeep, plus Temporary Internet Leased Line options',
     "Odisha's headline job: roughly 110 access points on 5 GHz carried IFFCO Paradeep's live plant visit for about 150 minutes, on internet IFFCO supplied.")

city('prayagraj-uttar-pradesh', 'City guide · Uttar Pradesh', 'Event internet in Prayagraj & UP',
     'Temporary Internet Leased Line and Event WiFi for cities and plants',
     [('100 Mbps', 'dedicated line kept ready to deploy'), ('2 lines', 'paired for failover when needed'), ('Up to 100 Gbps', 'at feasible venues')],
     'How we connect UP events',
     [('building', 'Lines into hotels', 'and banquet venues, Prayagraj and Lucknow'), ('network', 'Event IT and networks', 'as at Milan Palace, Prayagraj'),
      ('factory', 'Roaming WiFi for plants', "IFFCO's Aonla and Phulpur units"), ('rf', 'RF links for grounds', 'and outlying venues')],
     '<b>Worked at:</b> Milan Palace, Prayagraj (July 2018); IFFCO Aonla and Phulpur<br><b>Can plan for:</b> Indira Gandhi Pratishthan, Ekana Stadium',
     'Prayagraj and Uttar Pradesh infographic: Temporary Internet Leased Line and Event WiFi for Prayagraj, Lucknow and IFFCO plant visits',
     "Uttar Pradesh at a glance: a 100 Mbps line ready to deploy, our Milan Palace set-up in Prayagraj and roaming WiFi at IFFCO's Aonla and Phulpur units.",
     h1cls='m')

# ----------------------------------------------------------------------------------------- CASE STUDIES
def case(stem, eyebrow, tag, h1, sub, stats, left, right, alt, cap, h1cls='', cols=('1fr', '1fr')):
    add(f'case-studies/{stem}.html', f'{stem}-infographic', acc='purple', eyebrow=eyebrow, tag=tag, h1=h1, h1cls=h1cls, sub=sub,
        body=[('stats', stats), ('cols', left, right, (cols[0], cols[1], True))], alt=alt, cap=cap)

def setup(title, rows):
    return [('panel', title, [('flow', rows)], {'cls': 'grow'})]

def did(items, title='What we delivered', extra=None):
    out = [('panel', title, [('ck', items)], {'cls': 'plain grow'})]
    if extra: out.append(extra)
    return out

case('amazon-fire-tv-stick-launch-internet-event-wifi-delhi', 'Case study · Delhi', 'April 2017', 'Amazon Fire TV Stick launch',
     'Temporary Internet Leased Line and Event WiFi for press and live demos',
     [('2 × 500', 'Mbps dedicated internet lines'), ('WiFi + LAN', 'complete network set-up'), ('Live demos', 'and press uploads on the network')],
     setup('The set-up', [[{'t': 'Line 1', 's': '500 Mbps', 'ic': 'cable'}, {'t': 'Line 2', 's': '500 Mbps', 'ic': 'cable'}],
                          {'t': 'Event WiFi and network', 's': 'complete set-up for the launch', 'ic': 'wifi'},
                          {'t': 'Press uploads, live demos', 'ic': 'video'}]),
     did(['Two dedicated 500 Mbps lines', 'Complete WiFi for the launch', 'Network set-up for demos and press', 'Our engineers on site']),
     'Amazon Fire TV Stick launch Delhi infographic: two dedicated 500 Mbps internet lines with WiFi and network set-up for press and live demos',
     'The Amazon Fire TV Stick launch in Delhi, April 2017: two dedicated 500 Mbps lines behind the WiFi and network used for press uploads and live demos.')

case('auto-expo-2014-2016-internet-event-wifi-greater-noida', 'Case study · Greater Noida', '2014 · 2016', 'Auto Expo 2014 and 2016',
     'Temporary Internet Leased Line, WiFi and LAN for Maruti, Toyota and Honda',
     [('1 of 2', 'providers on site, alongside TATA'), ('100 Mbps', 'dedicated internet bandwidth'), ('3 brands', 'Maruti, Toyota and Honda')],
     setup('The set-up', [{'t': 'Dedicated internet', 's': '100 Mbps', 'ic': 'cable'},
                          {'t': 'Event network design', 's': 'the LAN for the stands', 'ic': 'network'},
                          {'t': 'Event WiFi', 's': 'for Maruti, Toyota and Honda', 'ic': 'wifi'}]),
     did(['Dedicated internet bandwidth', 'WiFi set-up', 'LAN set-up', 'Two editions: 2014 and 2016']),
     'Auto Expo 2014 and 2016 Greater Noida infographic: 100 Mbps dedicated internet, WiFi and LAN for Maruti, Toyota and Honda',
     'At Auto Expo 2014 and 2016 in Greater Noida, Webpix was one of only two providers on site, delivering dedicated internet, WiFi and LAN to three car makers.')

add('case-studies/auto-expo-2018-maruti-event-wifi.html', 'auto-expo-2018-maruti-event-wifi-infographic', acc='purple',
    eyebrow='Case study · Auto Expo', tag='2018', h1='Maruti at Auto Expo 2018', sub='Complete event WiFi for a busy exhibition stand',
    body=[('cols',
           [('panel', 'Maruti and Webpix', [('tl', [
               ('2014', 'Auto Expo', 'internet, WiFi and LAN for the stand'),
               ('2016', 'Auto Expo', 'internet, WiFi and LAN again'),
               ('2017', 'Ignis launch', '7,000 visitors, IG Indoor Stadium'),
               ('2018', 'Auto Expo', 'complete WiFi set-up'),
           ])], {'cls': 'grow'})],
           [('panel', 'Why a stand is hard', [('pts', [
               ('Hundreds of devices', 'visitors crowd around one stand'),
               ('Not a quiet room', 'an exhibition hall full of signal'),
               ('Same standard', 'hall or 7,000-seat stadium'),
           ])], {'cls': 'plain grow'})],
           ('1.05fr', '1fr', True))],
    alt='Maruti at Auto Expo 2018 infographic: complete event WiFi for the stand, and the Maruti-Webpix timeline from Auto Expo 2014 to the Ignis launch',
    cap='Auto Expo 2018 extended a run of Maruti work that began at Auto Expo 2014 and included the Ignis launch for 7,000 visitors in January 2017.')

case('coca-cola-internet-event-wifi-gurgaon', 'Case study · Gurgaon', 'Coca-Cola', 'Coca-Cola event, Gurgaon',
     'Temporary Internet Leased Line, Event WiFi and LAN',
     [('500 Mbps', 'dedicated internet link'), ('1:1', 'not shared with tenants or venue traffic'), ('WiFi + LAN', 'complete set-up, managed by us')],
     setup('The set-up', [{'t': 'Dedicated link', 's': '500 Mbps, not shared', 'ic': 'cable'},
                          {'t': 'WiFi and LAN', 's': 'managed through the event', 'ic': 'wifi'},
                          {'t': 'The event window', 's': 'no competing tenants', 'ic': 'calendar'}]),
     did(['A 500 Mbps dedicated link', 'Complete WiFi set-up', 'Complete LAN set-up', 'Our engineers on site']),
     'Coca-Cola Gurgaon infographic: a 500 Mbps dedicated internet link with complete WiFi and LAN, not shared with other tenants or venue traffic',
     "Coca-Cola's Gurgaon event ran on a 500 Mbps dedicated link, so the WiFi and LAN we managed never competed with other tenants for bandwidth.")

add('case-studies/enterprise-internet-event-wifi-case-studies-india.html', 'enterprise-internet-event-wifi-case-studies-india-infographic', acc='purple',
    eyebrow='Case studies · 2014-2018', tag='Repeat clients', h1='Repeat enterprise clients',
    sub='Recurring Temporary Internet Leased Line and Event WiFi for major brands',
    body=[('grid', 2, [
        ('car', 'Auto Expo', '100 Mbps, WiFi and LAN, 2014 and 2016'),
        ('video', 'Hotstar', '3 cities and 7 locations, IPL 2018'),
        ('briefcase', 'Coca-Cola', '500 Mbps dedicated link, Gurgaon'),
        ('globe', 'IBM', '2 × 100 Mbps, Global Think Forum India'),
        ('monitor', 'LeTV', '250 Mbps line for a launch at Hyatt'),
        ('users', 'Novartis', '2 × 400 Mbps per city, July 2018'),
    ], {'grow': True}),
        ('rec', '<b>Locations:</b> Greater Noida, Gurgaon, Delhi NCR, Mumbai, Bangalore<br><b>Every job:</b> the same in-house engineering team', 'repeat')],
    alt='Enterprise case studies infographic: recurring Temporary Internet Leased Line and Event WiFi for Auto Expo, Hotstar, Coca-Cola, IBM, LeTV and Novartis',
    cap="Six repeat enterprise programmes from 2014 to 2018 and the line delivered for each, from LeTV's 250 Mbps launch line to two 400 Mbps lines per city for Novartis.")

case('gsma-mobile-360-india-internet-event-wifi-leela-ambience-gurgaon', 'Case study · Gurgaon · 2016', '24-26 Oct', 'GSMA Mobile 360 India',
     'Temporary Internet Leased Line and Event WiFi at The Leela Ambience',
     [('80 Mbps', 'dedicated 1:1 internet'), ('2 ISPs', 'lines from two providers'), ('3 days', '24-26 October 2016')],
     setup('The set-up', [[{'t': 'ISP 1', 'ic': 'cable'}, {'t': 'ISP 2', 'ic': 'cable'}],
                          {'t': '80 Mbps, 1:1', 's': 'dedicated, not shared', 'ic': 'gauge'},
                          {'t': 'WiFi and LAN', 's': 'complete set-up for the summit', 'ic': 'wifi'}]),
     did(['1:1 bandwidth from two ISPs', 'Complete WiFi for the summit', 'Complete LAN set-up', 'Our engineers on site'],
         extra=('rec', '<b>Same hotel:</b> IBM Global Think Forum India, July 2015', 'pin')),
     'GSMA Mobile 360 India infographic: 80 Mbps dedicated 1:1 internet from two ISPs with WiFi and LAN at The Leela Ambience Gurgaon, October 2016',
     'GSMA Mobile 360 India, 24-26 October 2016: 80 Mbps of 1:1 internet from two ISPs, with the WiFi and LAN for the summit at The Leela Ambience, Gurgaon.')

add('case-studies/hotstar-ipl-2018-internet-event-wifi-3-cities.html', 'hotstar-ipl-2018-internet-event-wifi-3-cities-infographic', acc='purple',
    eyebrow='Case study · IPL 2018', tag='June 2018', h1='Hotstar during IPL 2018',
    sub='Temporary Internet Leased Line and Event WiFi at several sites at once',
    body=[('stats', [('3', 'cities'), ('7', 'locations'), ('1 standard', 'the same build at every site')]),
          ('panel', 'Running many sites at once', [('cards', [
              ('cable', 'A line at each site', 'dedicated internet bandwidth at every location'),
              ('wifi', 'One WiFi build', 'the same Temporary Internet Leased Line and Event WiFi design'),
              ('calendar', 'In parallel', 'locations live during the tournament'),
              ('users', 'One team', 'our own engineers coordinating every site'),
          ], {'grow': True, 'cls': 'plain'})], {'cls': 'white grow'})],
    alt='Hotstar IPL 2018 infographic: internet and WiFi delivered at 7 locations across 3 cities in June 2018, with dedicated bandwidth at each site',
    cap="Hotstar's IPL 2018 work in June 2018 meant running internet and WiFi at seven locations in three cities at the same time.")

case('ibm-global-think-forum-india-internet-event-wifi-leela-ambience-gurgaon', 'Case study · Gurgaon', 'July 2015', 'IBM Global Think Forum India',
     'Temporary Internet Leased Line and Event WiFi at The Leela Ambience',
     [('2 × 100', 'Mbps dedicated internet lines'), ('1st floor', 'covered end to end by WiFi and LAN'), ('VIP guests', 'including Sunil Bharti Mittal')],
     setup('The set-up', [[{'t': 'Line 1', 's': '100 Mbps', 'ic': 'cable'}, {'t': 'Line 2', 's': '100 Mbps', 'ic': 'cable'}],
                          {'t': 'WiFi and LAN', 's': 'access points across the floor', 'ic': 'wifi'},
                          {'t': 'The whole 1st floor', 's': 'of The Leela Ambience', 'ic': 'building'}]),
     did(['Two dedicated 100 Mbps lines', 'WiFi across the entire 1st floor', 'LAN for the forum', 'Our engineers on site']),
     'IBM Global Think Forum India infographic: two dedicated 100 Mbps lines with WiFi and LAN across the first floor of The Leela Ambience Gurgaon',
     "IBM's Global Think Forum India, July 2015: two dedicated 100 Mbps lines and WiFi and LAN covering the whole first floor of The Leela Ambience, Gurgaon.",
     h1cls='m')

case('iffco-paradeep-virtual-plant-visit-roaming-wifi-odisha', 'Case study · Paradeep, Odisha', '2020-2021', 'IFFCO Paradeep plant visit',
     'Roaming event WiFi across a fertiliser plant, live on camera',
     [('~110', 'access points, plus reserves'), ('5 GHz only', 'for speed and low latency'), ('~150 min', 'live visit on the move')],
     setup('The live feed', [{'t': '2-3 wireless HD cameras', 's': 'on a cart moving through the plant', 'ic': 'video'},
                             {'t': 'Video switcher', 's': 'with audio and talk-back', 'ic': 'monitor'},
                             {'t': 'Zoom call on 3 laptops', 's': 'the MD joining from Delhi', 'ic': 'users'}]),
     [('panel', 'Five IFFCO units', [('tl', [('1', 'Aonla', 'where the project started'), ('2-4', 'Kalol, Phulpur, Kandla', 'the same deployment'),
                                             ('5', 'Paradeep', 'the largest and most complex')])], {'cls': 'plain grow'}),
      ('rec', 'Internet supplied by IFFCO; WiFi built by Webpix', 'wifi')],
     'IFFCO Paradeep infographic: about 110 access points on 5 GHz giving roaming event WiFi for a 150-minute live virtual plant visit on Zoom',
     'How the IFFCO Paradeep visit stayed live for about 150 minutes: camera feeds from a moving cart, carried over roughly 110 access points on 5 GHz only.',
     h1cls='m')

case('iffco-sadan-elections-4k-cctv-delhi', 'Case study · Saket, Delhi', '2024 · 2025', 'IFFCO internal elections',
     '20 Ultra HD CCTV cameras at IFFCO Sadan, the headquarters',
     [('20', 'Ultra HD cameras'), ('2', 'elections: 2024 and 2025'), ('8MP', 'true 4K, not 2MP or 4MP')],
     setup('The coverage', [{'t': '20 Ultra HD cameras', 's': 'placed across the proceedings', 'ic': 'cctv'},
                            {'t': 'NVR recording', 's': 'sized for the event', 'ic': 'server'},
                            {'t': 'Footage for review', 's': 'sharp enough to identify faces', 'ic': 'search'}]),
     did(['20 Ultra HD cameras', 'Comprehensive coverage of the proceedings', 'Deployed in 2024 and again in 2025', 'Cameras and NVR from our inventory']),
     'IFFCO Sadan elections infographic: 20 Ultra HD 4K CCTV cameras covering IFFCO internal elections in Saket, Delhi, in 2024 and 2025',
     'IFFCO used the same 20-camera Ultra HD set-up for its internal elections at IFFCO Sadan in both 2024 and 2025.')

add('case-studies/internet-wifi-indian-racing-league-chennai-hyderabad.html', 'internet-wifi-indian-racing-league-chennai-hyderabad-infographic', acc='purple',
    eyebrow='Case study · Motorsport', tag='2022 · 2023', h1='Indian Racing League',
    sub='Temporary Internet Leased Line and Event WiFi in Chennai and Hyderabad',
    body=[('stats', [('2 cities', 'Chennai and Hyderabad'), ('100 Mbps', 'dedicated bandwidth'), ('6 days', 'multi-city event')]),
          ('cols',
           [('panel', 'The series with Webpix', [('tl', [
               ('2022', 'Chennai and Hyderabad', '100 Mbps, WiFi and LAN at each stop'),
               ('2023', 'Chennai and Hyderabad', 'the same standard again'),
               ('2026', 'Buddh Circuit, Greater Noida', '500 Mbps fibre with 300 Mbps RF backup'),
           ])], {'cls': 'grow'})],
           [('panel', 'At every stop', [('ck', ['Dedicated internet', 'Complete WiFi', 'Complete LAN', 'One standard in each city'])], {'cls': 'plain grow'})],
           ('1.25fr', '1fr', True))],
    alt='Indian Racing League Chennai and Hyderabad infographic: 100 Mbps dedicated internet with WiFi and LAN at each stop of a six-day event, 2022-2023',
    cap="The Indian Racing League's Chennai and Hyderabad rounds in 2022 and 2023, and where the series went next: Buddh International Circuit in 2026.")

case('letv-launch-internet-event-wifi-hyatt', 'Case study · Product launch', 'LeTV', 'LeTV launch at Hyatt',
     'Temporary Internet Leased Line, Event WiFi and LAN for a live demo',
     [('250 Mbps', 'dedicated internet line'), ('WiFi + LAN', 'complete set-up'), ('Live demo', 'no room for a stalled connection')],
     setup('The set-up', [{'t': 'Dedicated line', 's': '250 Mbps', 'ic': 'cable'},
                          {'t': 'WiFi and LAN', 's': 'complete set-up', 'ic': 'wifi'},
                          {'t': 'Stage demo and guests', 'ic': 'rocket'}]),
     did(['A 250 Mbps dedicated line', 'Complete WiFi set-up', 'Complete LAN set-up', 'Our engineers on site']),
     'LeTV launch at Hyatt infographic: a 250 Mbps dedicated internet line with complete WiFi and LAN for a live product demonstration',
     "LeTV's launch at Hyatt ran its live demo on a 250 Mbps dedicated line, with the WiFi and LAN for the event set up by our team.")

case('maruti-ignis-launch-internet-event-wifi-ig-indoor-stadium-delhi', 'Case study · Delhi', 'January 2017', 'Maruti Ignis launch',
     'Temporary Internet Leased Line and Event WiFi at IG Indoor Stadium',
     [('7,000', 'visitors'), ('2 × 150', 'Mbps dedicated internet lines'), ('Webcast', 'and video production on the same network')],
     setup('The set-up', [[{'t': 'Line 1', 's': '150 Mbps', 'ic': 'cable'}, {'t': 'Line 2', 's': '150 Mbps', 'ic': 'cable'}],
                          {'t': 'Stadium-wide WiFi', 's': 'for 7,000 visitors', 'ic': 'wifi'},
                          {'t': 'Wired LAN', 's': 'event team, Twitter walls', 'ic': 'network'}]),
     did(['Two dedicated 150 Mbps lines', 'WiFi across the whole stadium', 'Ethernet for the event team and Twitter walls', 'Webcast on the same network']),
     'Maruti Ignis launch IG Indoor Stadium infographic: two dedicated 150 Mbps lines, stadium-wide WiFi for 7,000 visitors and LAN for Twitter walls',
     'The Maruti Ignis launch at IG Indoor Stadium, January 2017: two 150 Mbps lines feeding stadium-wide WiFi for 7,000 visitors and wired Twitter walls.')

case('novartis-multi-city-internet-event-wifi-india', 'Case study · Multi-city', 'July 2018', 'Novartis multi-city event',
     'Temporary Internet Leased Line and Event WiFi at every stop',
     [('2 × 400', 'Mbps dedicated lines in each city'), ('Every stop', 'the same WiFi and network build'), ('July 2018', 'multi-city programme')],
     setup('In each city', [[{'t': 'Line 1', 's': '400 Mbps', 'ic': 'cable'}, {'t': 'Line 2', 's': '400 Mbps', 'ic': 'cable'}],
                            {'t': 'WiFi and networking', 's': 'set up at the venue', 'ic': 'wifi'},
                            {'t': 'Same standard', 's': 'city after city', 'ic': 'repeat'}]),
     did(['Two dedicated 400 Mbps lines per city', 'WiFi at every stop', 'Networking set-up at every stop', 'Our engineers on site']),
     'Novartis multi-city event infographic: two dedicated 400 Mbps internet lines per city with WiFi and networking at every stop, July 2018',
     'Novartis, July 2018: in every city on the programme we installed two dedicated 400 Mbps lines and the same WiFi and network set-up.')

# ----------------------------------------------------------------------------------------- SCENARIOS
def scen(stem, eyebrow, h1, sub, cards, strip, alt, cap, h1cls=''):
    add(f'scenarios/{stem}.html', f'{stem}-infographic', acc='magenta', eyebrow=eyebrow, h1=h1, h1cls=h1cls, sub=sub,
        body=[('cards', cards, {'grow': True}), ('strip', strip)], alt=alt, cap=cap)

scen('temporary-internet-event-wifi-concerts-music-festivals-india', 'Event type · Concerts and festivals', 'Internet and WiFi for concerts',
     'Temporary Internet Leased Line and Event WiFi on open grounds',
     [('wifi', 'Stage-front density', 'more access points at lower power, not a few loud ones'), ('rf', 'RF to the field', 'dedicated bandwidth where no fibre exists'),
      ('cctv', 'CCTV on open ground', '4K crowd monitoring with no building to anchor to'), ('sun', 'Weather and terrain', 'planned from the site survey onward')],
     [('3 years', 'Rider Mania, Goa, built on open ground'), ('2-3 days', 'to go live on an RF link'), ('4K', 'crowd monitoring')],
     'Concerts and music festivals infographic: Temporary Internet Leased Line and Event WiFi for stage-front crowds, RF links to open grounds and 4K CCTV',
     'What an outdoor concert network needs: dense low-power WiFi at the stage, an RF line where there is no fibre, and cameras across open ground.')

scen('temporary-internet-event-wifi-corporate-conferences-summits-india', 'Event type · Conferences and summits', 'Internet and WiFi for conferences',
     'Temporary Internet Leased Line and Event WiFi for every room at once',
     [('users', 'Sized by devices', 'concurrent load, not headcount, room by room'), ('cable', 'Dedicated bandwidth', 'registration, streams and WiFi kept apart'),
      ('repeat', 'Multiple ISPs', 'failover for multi-day or high-stakes summits'), ('cctv', '4K at desks and VIP zones', 'without slowing the flow of the event')],
     [('2.7 Gbps', 'three ISPs, Google Developer Days'), ('5,000+', 'attendees at BIEC, Bangalore'), ('2 ISPs', 'GSMA Mobile 360 India')],
     'Corporate conferences and summits infographic: Temporary Internet Leased Line and Event WiFi sized by devices, with multi-ISP failover and 4K CCTV',
     'A conference network planned as one system: WiFi per room, dedicated lines from more than one ISP for big summits and CCTV at the desks.',
     h1cls='m')

scen('temporary-internet-event-wifi-government-public-sector-events-india', 'Event type · Government and public sector', 'Internet and WiFi for official events',
     'Temporary Internet Leased Line and Event WiFi with segmentation',
     [('lock', 'Segmented WiFi', 'attendees, staff and secure systems apart'), ('repeat', 'Redundant bandwidth', 'multiple ISPs with failover'),
      ('cctv', 'CCTV for proceedings', '20 Ultra HD cameras for IFFCO elections'), ('users', 'Engineers on site', 'not on call from off-site')],
     [('20', 'Ultra HD cameras, IFFCO Sadan'), ('2024 · 2025', 'elections covered'), ('On site', 'engineers throughout')],
     'Government and public sector events infographic: segmented Temporary Internet Leased Line and Event WiFi, multi-ISP failover and 4K CCTV for proceedings',
     'Official events allow no second attempt, so the network is segmented, backed by more than one ISP and watched by engineers in the room.',
     h1cls='m')

scen('temporary-internet-event-wifi-product-launches-india', 'Event type · Product launches', 'Internet and WiFi for launches',
     'Temporary Internet Leased Line and Event WiFi for press, stage and demos',
     [('zap', 'High-priority bandwidth', 'from 100 Mbps to 2.7 Gbps, sized to the launch'), ('wifi', 'Press, stage, demos', 'coverage where the launch happens'),
      ('cctv', 'CCTV for prototypes', 'demo units and press credentialing'), ('users', 'Rehearsal to reveal', 'engineers on site for both')],
     [('850 Mbps', 'Google for India, 1,200 attendees'), ('7,000', 'visitors, Maruti Ignis launch'), ('2 × 500 Mbps', 'Amazon Fire TV Stick')],
     'Product launch infographic: Temporary Internet Leased Line and Event WiFi from 100 Mbps to 2.7 Gbps for press, stage demos and live streams',
     'Launch connectivity in practice: 850 Mbps for Google for India, two 500 Mbps lines for Amazon and WiFi for 7,000 visitors at the Maruti Ignis reveal.')

scen('temporary-internet-event-wifi-sports-events-marathons-india', 'Event type · Sports and marathons', 'Internet and WiFi for sports events',
     'Temporary Internet Leased Line and Event WiFi for timing and broadcast',
     [('activity', 'Timing and broadcast', 'kept off spectator traffic'), ('wifi', 'Spectators and operations', 'different priority and placement'),
      ('cctv', 'CCTV across the venue', 'entries and operational areas'), ('repeat', 'Same build every stop', 'our team travels with the deployment')],
     [('6 days', 'IRL, Chennai and Hyderabad'), ('100 Mbps', 'dedicated at each stop'), ('500 + 300', 'Mbps fibre and RF, IRL 2026')],
     'Sports events and marathons infographic: Temporary Internet Leased Line and Event WiFi for live timing, broadcast feeds and spectators, rebuilt at every stop',
     'Sports connectivity puts timing and broadcast ahead of spectator WiFi, and a multi-city series like the Indian Racing League needs the same build at every stop.',
     h1cls='m')

scen('temporary-internet-event-wifi-trade-shows-exhibitions-india', 'Event type · Trade shows and exhibitions', 'Internet and WiFi for trade shows',
     'Temporary Internet Leased Line and Event WiFi for exhibition floors',
     [('store', 'Planned by booth density', 'and hall geometry, with channel spacing'), ('calendar', 'Sized for the whole run', 'every day of the show, not one peak'),
      ('cctv', 'CCTV across the floor', 'entries and high-value stands'), ('tool', 'Adjusted daily', 'as stands and traffic change')],
     [('1 of 2', 'providers on site, Auto Expo 2014 and 2016'), ('3 brands', 'Maruti, Toyota and Honda'), ('2018', "complete WiFi for Maruti's stand")],
     'Trade shows and exhibitions infographic: Temporary Internet Leased Line and Event WiFi planned around booth density, multi-day runs and 4K CCTV',
     'An exhibition floor changes every day, so the WiFi plan follows booth density and our team adjusts it through the run, as at the Auto Expo.',
     h1cls='m')

scen('temporary-internet-event-wifi-weddings-destination-weddings-india', 'Event type · Weddings', 'Internet and WiFi for weddings',
     'Temporary Internet Leased Line and Event WiFi for receptions and destination weddings',
     [('wifi', 'Ruckus WiFi', 'the access points we use at corporate events, sized to the guest count'), ('rf', 'RF where no fibre', 'farmhouses, resorts and heritage venues get a dedicated line'),
      ('video', 'Streams for family', 'live streams to relatives abroad do not depend on local broadband'), ('cctv', 'Discreet 4K CCTV', 'guest and property areas covered without feeling intrusive')],
     [('Ruckus', 'enterprise access points'), ('2-3 days', 'RF link to a farmhouse or resort'), ('Every function', 'engineers stay throughout')],
     'Weddings and destination weddings infographic: Temporary Internet Leased Line and Event WiFi with Ruckus access points, RF internet and discreet 4K CCTV',
     'Wedding connectivity is about one dense hall and family watching from abroad: Ruckus WiFi, an RF line where there is no fibre and discreet cameras.')

scen('temporary-internet-leased-line-construction-sites-remote-locations-india', 'Event type · Construction and remote sites', 'Internet for sites with nothing in place',
     'Temporary Internet Leased Line for construction and remote locations',
     [('rf', 'RF in 2-3 days', 'instead of 4-8 days for a new fibre run'), ('wifi', 'Coverage that follows you', 'along roads and inside buildings'),
      ('cctv', 'Round-the-clock 4K CCTV', 'before permanent security exists'), ('network', 'Designed for the site', 'network design built for the terrain')],
     [('5 units', 'IFFCO: Aonla to Paradeep'), ('~110', 'access points at Paradeep, 5 GHz'), ('~150 min', 'live video on the move')],
     'Construction sites and remote locations infographic: Temporary Internet Leased Line by RF in 2-3 days, roaming WiFi along roads and 24-hour 4K CCTV',
     'For a site with no network, an RF link is live in 2-3 days, and WiFi has to follow people and vehicles across roads and buildings.',
     h1cls='s')

# ----------------------------------------------------------------------------------------- SERVICES
add('services/temporary-internet-leased-line-event-wifi-india.html', 'temporary-internet-leased-line-event-wifi-india-infographic', acc='blue',
    eyebrow='Service · Across India', h1='Temporary Internet Leased Line and Event WiFi', h1cls='s', sub='What every deployment includes',
    body=[('cols',
           [('panel', 'From line to device', [('flow', [
               [{'t': 'Fibre line', 's': 'up to 100 Gbps', 'ic': 'cable'}, {'t': 'RF link', 's': 'live in 2-3 days', 'ic': 'rf'}],
               {'t': 'Router and firewall', 's': 'static IPs, automatic failover', 'ic': 'router'},
               {'t': 'Ruckus ZoneDirector', 's': 'on-site controller, not cloud', 'ic': 'server'},
               {'t': 'Ruckus access points', 's': 'omni, wide or narrow per spot', 'ic': 'wifi'},
           ])], {'cls': 'grow'})],
           [('panel', "What's included", [('ck', ['AP placement and channel planning for the room', 'On-site Ruckus ZoneDirector controller', 'Dedicated 1:1 bandwidth',
                                                   'CAT-5/fibre backbone for the layout', 'Engineers on site all event'])], {'cls': 'plain grow'})],
           ('1.08fr', '1fr', True))],
    alt='Temporary Internet Leased Line and Event WiFi service infographic: dedicated 1:1 line, on-site Ruckus ZoneDirector, Ruckus access points and CAT-5/fibre backbone',
    cap='What every Webpix deployment includes, from the dedicated 1:1 line and on-site Ruckus ZoneDirector controller to the engineers who stay for the event.')

add('services/temporary-internet-event-wifi-access-points-india.html', 'temporary-internet-event-wifi-access-points-india-infographic', acc='blue',
    eyebrow='Service · Access points', h1='Access points shaped to the room', h1cls='m', sub='Ruckus enterprise WiFi, placed and tuned AP by AP',
    body=[('panel', 'Three antenna patterns', [('antenna', [
        ('omni', 'Omni', 'even signal for open, square rooms'),
        ('wide', 'Wide pattern', 'down long halls and corridors'),
        ('narrow', 'Narrow pattern', 'a seating block or a stage crowd'),
    ])], {'cls': 'grow'}),
        ('stats', [('50+', 'Ruckus access points, Google Developer Days, BIEC'), ('~110', 'access points on 5 GHz, IFFCO Paradeep'), ('On site', 'Ruckus ZoneDirector controller, not cloud')])],
    alt='WiFi access points infographic: Ruckus omni, wide and narrow antenna patterns, 50+ APs at Google Developer Days and about 110 at IFFCO Paradeep',
    cap="Omni, wide or narrow: how we match each Ruckus access point's antenna pattern to its spot, with the numbers from two of our largest builds.")

add('services/temporary-internet-event-wifi-network-design-india.html', 'temporary-internet-event-wifi-network-design-india-infographic', acc='blue',
    eyebrow='Service · Network design', h1='Network design around your venue', h1cls='m', sub='The backbone behind a Temporary Internet Leased Line and Event WiFi',
    body=[('cols',
           [('panel', 'How the backbone is laid', [('flow', [
               {'t': 'Internet line', 's': 'fibre, CAT-6 or point-to-point RF', 'ic': 'cable'},
               {'t': 'Router, firewall, switches', 's': 'no single point of failure', 'ic': 'router'},
               [{'t': 'Stage, press', 's': 'wired drops', 'ic': 'mic'}, {'t': 'Desks, breakouts', 's': 'wired drops', 'ic': 'network'}],
               {'t': 'Access points', 's': 'each on a clean uplink', 'ic': 'wifi'},
           ])], {'cls': 'grow'})],
           [('panel', "What's included", [('ck', ['Site survey and cabling plan before setup day', 'CAT-5/6 and fibre backbone', 'Switches placed to avoid single points of failure',
                                                   'Radio links where cable cannot run', 'Engineers on site for install and fixes'])], {'cls': 'plain grow'})],
           ('1fr', '1fr', True))],
    alt='Event network design infographic: site survey, fibre and CAT-6 backbone, switch placement and wired drops for stage, press and registration',
    cap='How an event backbone is laid out: the line feeds the router and switches, critical areas get wired drops, and every access point gets a clean uplink.')

add('services/temporary-internet-event-wifi-in-house-engineers-india.html', 'temporary-internet-event-wifi-in-house-engineers-india-infographic', acc='blue',
    eyebrow='Service · In-house team', h1='One team, our own equipment', h1cls='m', sub='In-house engineers for internet, event WiFi and 4K CCTV',
    body=[('cmp', ('', 'Broker model', 'Webpix model'), [
        ('Equipment', 'rented from a partner for the day', 'from our own inventory'),
        ('Install crew', 'subcontracted', 'our own engineers'),
        ('Mid-event fix', 'call a third party and wait', 'the installers are in the room'),
        ('Accountability', 'two companies', 'one point of contact'),
    ], 220),
        ('panel', 'From our inventory', [('chips', [('Ruckus', 'access points'), ('ZoneDirector', 'controllers'), ('Dedicated', 'internet lines'), ('8MP', 'cameras and NVRs'), ('Switches', 'and networking gear')])], {'cls': 'plain grow mid'})],
    alt='In-house engineers infographic: Webpix uses its own Ruckus access points, internet lines, 8MP cameras and NVRs, installed and monitored by its own team',
    cap='Why there is no subcontractor in a Webpix job: the equipment comes from our inventory and the people who install it stay on site to run it.')

add('services/4k-cctv-surveillance-for-events-across-india.html', '4k-cctv-surveillance-for-events-across-india-infographic', acc='blue',
    eyebrow='Service · 4K CCTV', h1='True 4K CCTV for events', sub='8MP Ultra HD cameras, not downscaled "HD"',
    body=[('panel', 'Resolution on playback', [('bars', [
        ('2MP', 'often sold as HD', None, 2, '2 megapixels'),
        ('4MP', 'often sold as HD', None, 4, '4 megapixels'),
        ('True 4K', 'the cameras we deploy', None, 8, '8 megapixels'),
    ], 10.8, 230)], {'cls': 'white', 'ic': 'cctv'}),
        ('cols',
         [('panel', None, [('ck', ['Large sensors for low light', 'NVR storage sized to the event', 'Placed around entries, stages, crowds', 'Our engineers on site'])], {'cls': 'plain grow'})],
         [('stats', [('20', 'Ultra HD cameras for IFFCO elections, 2024 and 2025')]), ('rec', 'Cameras and NVRs from our own inventory', 'package')],
         ('1.1fr', '1fr', True))],
    alt='True 4K CCTV for events infographic: 8MP Ultra HD cameras compared with 2MP and 4MP HD, with NVR storage and 20 cameras at IFFCO Sadan',
    cap="Why megapixels matter on playback: much 'HD' event CCTV is 2MP or 4MP, while true 4K is 8MP - the standard behind our 20-camera IFFCO Sadan set-up.")

# ----------------------------------------------------------------------------------------- ARTICLES
add('articles/event-cctv-surveillance-guide-india.html', 'event-cctv-surveillance-guide-india-infographic', acc='orange',
    eyebrow='Guide · Event CCTV', h1='Plan CCTV from the venue map', h1cls='m', sub='Map first, then count cameras and size storage',
    body=[('cols',
           [('panel', 'Map these first', [('ck', ['Every entrance and exit, service and fire doors too', 'Registration, cash counters, cloak rooms',
                                                   'Stages, VIP areas, unattended equipment', 'Parking areas and loading bays', 'Blind spots behind pillars and decor'])], {'cls': 'grow'})],
           [('panel', 'Size the NVR by', [('pts', [('Cameras and resolution', None), ('Event duration', None), ('Retention needed', None), ('Recording mode', None)])], {'cls': 'plain grow'})],
           ('1.12fr', '1fr', True)),
          ('strip', [('8MP', 'native Ultra HD cameras'), ('AI alerts', 'people and vehicles, not shadows'), ('Backup power', 'for cameras and the NVR')])],
    alt='Event CCTV planning guide infographic: venue mapping checklist, NVR storage factors and true 4K 8MP cameras for events in India',
    cap='The order we plan event CCTV in: map entrances, desks, stages and blind spots first, then size NVR storage for the full run of the event.')

add('articles/internet-bandwidth-planning-for-events-india.html', 'internet-bandwidth-planning-for-events-india-infographic', acc='orange',
    eyebrow='Guide · Bandwidth', h1='How much bandwidth does an event need?', h1cls='s', sub='Size by concurrent devices, not headcount',
    body=[('formula', [('Devices', 'online at once'), ('Mbps', 'per activity'), ('30-40%', 'headroom')], ['×', '+']),
          ('table', ('Activity, per device', 'Minimum', 'Recommended'), [
              ('Email, browsing, social', '0.5 Mbps', '1 Mbps'),
              ('Video calls', '2 Mbps', '4 Mbps'),
              ('Live stream (upload)', '6 Mbps', '15 Mbps'),
              ('HD video playback', '5 Mbps', '8 Mbps'),
          ], '1.5fr 1fr 1fr'),
          ('chips', [('1 access point', 'per 60-80 densely packed attendees'), ('Payments', 'on their own network segment')])],
    alt='Event bandwidth planning infographic: concurrent devices × Mbps per activity + 30-40% headroom, with per-device figures for browsing, calls, streaming and video',
    cap='The sizing formula from the guide with its per-device table: 1 Mbps for browsing, 4 Mbps for video calls and 15 Mbps of upload for a live stream.')

add('articles/internet-event-wifi-access-points-for-large-venues-india.html', 'internet-event-wifi-access-points-for-large-venues-india-infographic', acc='orange',
    eyebrow='Guide · Access points', h1='Capacity, not coverage', sub='Choosing access points for large venues in India',
    body=[('cards', [
        ('users', 'Capacity first', '300 phones on an access point built for 50 is "connected" but unusable'),
        ('rf', 'Match the pattern', 'omni, wide or narrow antennas, chosen AP by AP'),
        ('server', 'On-site controller', 'management survives an internet hiccup'),
        ('building', 'Materials and crowds', 'metal, glass, concrete and bodies absorb signal'),
    ], {'grow': True, 'cls': 'plain'}),
        ('rec', '<b>Ask your provider:</b> how many APs for this layout? a pattern per AP? on-site controller? a survey of this venue?', 'search')],
    alt='Access points for large venues infographic: capacity not coverage, antenna patterns, on-site controllers and how crowds and materials absorb WiFi',
    cap='Four rules for large-venue WiFi from the guide, starting with the one most often missed: one access point can reach a hall but cannot serve it.')

add('articles/temporary-internet-leased-line-vs-venue-wifi-for-events-india.html', 'temporary-internet-leased-line-vs-venue-wifi-for-events-india-infographic', acc='orange',
    eyebrow='Guide · Venue WiFi', h1='Venue WiFi or a dedicated line?', h1cls='m', sub="What 'WiFi included' usually means at Indian venues",
    body=[('cmp', ('', 'Shared venue WiFi', 'Dedicated event line'), [
        ('Bandwidth', 'split with rooms, tenants, back office', 'reserved for your event'),
        ('Check-in', 'times out in the arrival burst', 'on its own network'),
        ('Live stream', 'no dedicated upload', 'upload sized for the stream'),
        ('Support', 'the venue helpdesk', 'our team in the room'),
    ], 190),
        ('panel', 'Worth a dedicated line when', [('chips', [('150-200+', 'online at once'), ('Live', 'stream or webcast'), ('Payments', 'or registration'),
                                                            ('Cloud', 'decks and demos'), ('Multi-day', 'events'), ('Press', 'or VIP guests')])], {'cls': 'plain grow mid'})],
    alt='Venue WiFi vs Temporary Internet Leased Line infographic: shared venue bandwidth compared with a dedicated event line, and when the extra line is worth it',
    cap='Shared venue WiFi against a dedicated event line, row by row, with the six signs from the guide that an event needs its own connection.')

# ----------------------------------------------------------------------------------------- ABOUT
add('about/internet-event-wifi-cctv-industries-served-india.html', 'internet-event-wifi-cctv-industries-served-india-infographic', acc='teal',
    eyebrow='About · Sectors', h1='Sectors we connect', sub='Temporary Internet Leased Line, Event WiFi and CCTV across industries',
    body=[('grid', 2, [
        ('globe', 'Technology', 'Google, YouTube'), ('network', 'Telecom and enterprise IT', 'GSMA Mobile 360 India, IBM'),
        ('car', 'Automotive and motorsport', 'Maruti, Royal Enfield, Indian Racing League'), ('factory', 'Agri-cooperative', 'IFFCO'),
        ('search', 'Pharma and life sciences', 'Thermo Fisher Scientific, Novartis'), ('monitor', 'Consumer technology', 'Amazon, Vivo, LeTV'),
        ('video', 'Media and streaming', 'Hotstar'), ('briefcase', 'Food and beverage', 'Coca-Cola'),
    ], {'grow': True})],
    alt='Sectors served infographic: Temporary Internet Leased Line, Event WiFi and CCTV for technology, telecom, automotive, agri-cooperative, pharma, consumer tech, media and beverage clients',
    cap='Eight sectors and the clients behind them, from Google and GSMA to Maruti, IFFCO, Thermo Fisher Scientific and Coca-Cola.')

add('about/internet-event-wifi-cctv-infrastructure-experience-india.html', 'internet-event-wifi-cctv-infrastructure-experience-india-infographic', acc='teal',
    eyebrow='About · 15+ years', h1='15+ years of event connectivity', h1cls='m', sub='How the work has scaled since our early events',
    body=[('pts', [
        ('WiFi', 'from early WiFi standards to enterprise Ruckus access points', 'wifi'),
        ('CCTV', 'from standard definition to true 4K, 8MP cameras', 'cctv'),
        ('Bandwidth', 'from single lines to multi-Gbps across several ISPs', 'cable'),
        ('Crowds', 'from small gatherings to stadium-scale events', 'users'),
    ], {'icons': True}),
        ('stats', [('7,000', 'attendees, IG Indoor Stadium'), ('5,000+', 'attendees, BIEC Bangalore'), ('2.7 Gbps', 'across three ISPs')])],
    main='sb',
    alt='15+ years experience infographic: how Webpix Temporary Internet Leased Line, Event WiFi and CCTV grew from early WiFi and SD cameras to Ruckus, 4K and multi-Gbps',
    cap='Fifteen years in four shifts: Ruckus enterprise WiFi, true 4K cameras, multi-Gbps lines from several ISPs, and crowds of 5,000 to 7,000 people.')

add('about/internet-event-wifi-cctv-portfolio-india.html', 'internet-event-wifi-cctv-portfolio-india-infographic', acc='teal',
    eyebrow='About · Portfolio', h1='Hundreds of events, one standard', h1cls='m', sub='Highlights from the event log',
    body=[('grid', 2, [
        (None, 'Google for India', 'Hyatt and JLN Stadium, Delhi', '1,200'),
        (None, 'Maruti Ignis launch', 'IG Indoor Stadium, Delhi', '7,000+'),
        (None, 'Google Developer Days', 'three ISPs, 5,000+ attendees', '2.7 Gbps'),
        (None, 'IFFCO Paradeep', 'roaming WiFi for a live video call', '150+ min'),
        (None, 'IBM Global Think Forum', 'The Leela Ambience, Gurgaon', '2 × 100'),
        (None, 'Event WiFi networks', 'across 13 cities and regions', '185+'),
    ], {'grow': True}),
        ('strip', [('Dedicated', 'bandwidth'), ('Enterprise', 'access points'), ('Our own', 'engineers on site')])],
    alt='Event portfolio infographic: Google for India, IBM Think Forum, IFFCO Paradeep, Maruti Ignis and Google Developer Days delivered to one standard',
    cap='Portfolio highlights in numbers: 1,200 attendees for Google for India, 7,000+ at the Maruti Ignis launch and 2.7 Gbps at Google Developer Days.')

# ----------------------------------------------------------------------------------------- HUBS AND UTILITY PAGES
add('cities.html', 'temporary-internet-leased-line-event-wifi-cities-india-infographic', where='after_citystats', acc='teal',
    eyebrow='Cities · India', h1='Event internet across 13 cities', h1cls='m', sub='Event WiFi networks on record, with the largest link in each city',
    body=[('panel', None, [('bars', [
        ('Delhi NCR', '850 Mbps largest link', None, 85, '85+'),
        ('Mumbai', '2 × 400 Mbps', None, 44, '44+'),
        ('Gurgaon', '500 Mbps', None, 19, '19+'),
        ('Bangalore', '2.7 Gbps', None, 10, '10+'),
        ('Hyderabad', '2 × 200 Mbps', None, 3, '3+'),
        ('Noida & Gr. Noida', '500 Mbps', None, 3, '3+'),
    ], 96, 270)], {'cls': 'white grow mid'}),
        ('rec', '<b>Also on record:</b> Coimbatore, Prayagraj & UP, Kolkata, Jaipur, Goa, Ahmedabad & Gandhinagar, Paradeep', 'pin')],
    alt='Temporary Internet Leased Line and Event WiFi by city infographic: 185+ event WiFi networks across 13 Indian cities, led by Delhi NCR and Mumbai',
    cap='Event WiFi networks on record by city, with the largest link in each: 85+ in Delhi NCR, 44+ in Mumbai and 2.7 Gbps at Google Developer Days, Bangalore.')

add('contact.html', 'temporary-internet-leased-line-event-wifi-cctv-quote-contact-delhi-infographic', where='after_ctablock', acc='blue',
    eyebrow='Contact · Delhi', h1='Get an event internet quote', h1cls='m', sub='Temporary Internet Leased Line, Event WiFi and 4K CCTV',
    body=[('panel', 'Send us three things', [('grid', 3, [
        ('pin', 'Venue', 'hall, hotel or ground'), ('calendar', 'Dates', 'event days and set-up'), ('users', 'Attendees', 'and what must stay online'),
    ], {'grow': True})], {'cls': 'plain grow'}),
        LEAD,
        ('strip', [('Call', '+91 98184 06080'), ('WhatsApp', '+91 89209 86080'), ('Email', 'sales@webpix.in')])],
    alt='Webpix contact infographic: share venue, dates and attendee count for a Temporary Internet Leased Line, Event WiFi and CCTV quote, or call +91 98184 06080',
    cap='What to send us for a quote, the numbers to call or WhatsApp, and how soon a line can be live once the venue is confirmed.')

add('event-log.html', 'temporary-internet-leased-line-event-wifi-event-log-india-infographic', acc='purple',
    eyebrow='Event log · 2014-2026', h1='A decade of deployments', sub='Temporary Internet Leased Line and Event WiFi milestones',
    body=[('panel', None, [('tl', [
        ('2014 · 2016', 'Auto Expo, Greater Noida', 'internet, WiFi and LAN for Maruti, Toyota and Honda'),
        ('2015', 'IBM Global Think Forum India', '2 × 100 Mbps, The Leela Ambience, Gurgaon'),
        ('2017', 'Google Developer Days, BIEC', '2.7 Gbps from three ISPs, 50+ access points'),
        ('2017', 'Maruti Ignis launch', '7,000 visitors, IG Indoor Stadium, Delhi'),
        ('2019 · 2020', 'Google for India', '850 Mbps for 1,200 attendees, Delhi'),
        ('2020-21', 'IFFCO, five units', 'about 110 access points at Paradeep alone'),
        ('2024 · 2025', 'IFFCO elections', '20 Ultra HD CCTV cameras'),
        ('2026', 'Indian Racing League', '500 Mbps fibre with 300 Mbps RF backup'),
    ])], {'cls': 'white grow mid'})],
    alt='Webpix event log infographic: Temporary Internet Leased Line and Event WiFi milestones from Auto Expo 2014 to the Indian Racing League 2026',
    cap='Eight milestones from the event log, from the Auto Expo stands of 2014 to the Indian Racing League at Buddh International Circuit in 2026.')

add('faq/internet-event-wifi-cctv-faq-india.html', 'internet-event-wifi-cctv-faq-india-infographic', where='prepend', acc='blue',
    eyebrow='FAQ · In brief', h1='Event internet, WiFi and CCTV, in brief', h1cls='s', sub='The short answers organisers ask us for most',
    body=[LEAD,
          ('cmp', ('', 'What to watch for', 'What Webpix provides'), [
              ('Bandwidth', 'a pool shared with other tenants', 'provisioned only for your event'),
              ('CCTV', '"HD" that is really 2MP or 4MP', 'true 4K, 8 megapixels'),
              ('Engineers', 'on site for set-up only', 'on site through the event'),
          ], 180),
          ('rec', '<b>Cities:</b> Delhi NCR, Mumbai, Bengaluru, Gurgaon and other locations across India', 'pin')],
    main='sb',
    alt='FAQ infographic: lead times for a Temporary Internet Leased Line - 2-3 days, 4-8 days, RF 2-3 days - plus shared vs dedicated bandwidth and HD vs true 4K CCTV',
    cap='The FAQ at a glance: how much notice a line needs, how dedicated bandwidth differs from a shared venue pool, and what true 4K CCTV means.')

add('guides.html', 'temporary-internet-leased-line-event-wifi-cctv-guides-india-infographic', where='after_ul', acc='orange',
    eyebrow='Guides · From 15+ years on site', h1='Six guides for event organisers', h1cls='m', sub='Temporary Internet Leased Line, Event WiFi and CCTV decisions',
    body=[('grid', 2, [
        ('gauge', 'Bandwidth planning', 'size by devices online at once, plus 30-40% headroom'),
        ('cable', 'Temporary leased lines', 'fibre or RF, and how fast each goes live'),
        ('rf', 'SIM bonding vs leased line', 'what our lab and venue stress tests found'),
        ('cctv', 'Event CCTV', 'true 4K and planning from the venue map'),
        ('wifi', 'Access points for large venues', 'capacity, antenna patterns, on-site control'),
        ('building', 'Venue WiFi vs dedicated', 'how to tell which one you are offered'),
    ], {'grow': True})],
    alt='Event connectivity guides infographic: bandwidth planning, temporary leased lines, SIM bonding, CCTV, access points and venue WiFi vs dedicated internet',
    cap='The six Webpix guides and the decision each one helps an organiser make, from sizing bandwidth to judging whether venue WiFi is enough.')

add('internet-event-wifi-cctv-pricing-scoping-india.html', 'internet-event-wifi-cctv-pricing-scoping-india-infographic', where='after_factors', acc='orange',
    eyebrow='Pricing · India', h1='What event internet costs', sub='Temporary Internet Leased Line, Event WiFi and 4K CCTV budgets',
    body=[('tiers', [
        ('Entry level', '₹50,000 – ₹1.5L', 'single-day WiFi/LAN; internet from the venue or client'),
        ('Mid-scale', '₹2L – ₹10L', 'launches, conferences, exhibitions with dedicated bandwidth, APs and 4K CCTV'),
        ('Large venues / festivals', '₹15L – ₹80L', 'stadium or outdoor events, multi-Gbps lines, heavy cabling'),
    ]),
        ('panel', 'What moves the quote', [('grid', 3, [
            ('building', 'Venue', 'how easily a line can be terminated'), ('wifi', 'Hardware', 'access points, 4K cameras, LAN drops'),
            ('cable', 'Bandwidth', 'whether we supply 1:1 lines'),
        ])], {'cls': 'plain grow mid'})],
    alt='Event internet pricing infographic India: Temporary Internet Leased Line, Event WiFi and 4K CCTV from ₹50,000 to ₹80 lakh, and what moves the quote',
    cap='Typical budgets by event scale, from a ₹50,000 single-day WiFi set-up to ₹15-80 lakh stadium and festival builds, and the three factors behind every quote.')

add('scenarios.html', 'temporary-internet-leased-line-event-wifi-by-event-type-india-infographic', where='after_ul', acc='magenta',
    eyebrow='Event types', h1='One network, eight kinds of event', h1cls='m', sub='Temporary Internet Leased Line and Event WiFi, planned per event type',
    body=[('grid', 2, [
        ('briefcase', 'Conferences', 'breakouts, desks and press at once'), ('heart', 'Weddings', 'one dense hall or a remote venue'),
        ('rocket', 'Product launches', 'streams and demos that cannot buffer'), ('store', 'Trade shows', 'hundreds of exhibitor devices for days'),
        ('music', 'Concerts and festivals', 'open grounds, no fixed network'), ('activity', 'Sports and marathons', 'timing, broadcast and spectators'),
        ('landmark', 'Government events', 'secure, segmented networks'), ('hardhat', 'Remote sites', 'connectivity where nothing exists yet'),
    ], {'grow': True})],
    alt='Event types infographic: Temporary Internet Leased Line and Event WiFi for conferences, weddings, launches, trade shows, concerts, sports, government and remote sites',
    cap='Eight event types and the connectivity problem each one brings, from a single packed wedding hall to a construction site with no network at all.')

add('venues.html', 'temporary-internet-leased-line-event-wifi-delhi-ncr-venues-infographic', acc='blue',
    eyebrow='Venues · Delhi NCR', h1='21 venue guides for Delhi NCR', h1cls='m', sub='Temporary Internet Leased Line and Event WiFi, venue by venue',
    body=[('grid', 2, [
        (None, 'Convention centres', 'Bharat Mandapam, Yashobhoomi*, India Expo Mart, NSIC Grounds', '4'),
        (None, 'Hotels', 'Leela Ambience Delhi and Gurugram, Pullman, JW Marriott, Andaz, Taj Palace, Hyatt Regency, Crowne Plaza', '8'),
        (None, 'Auditoriums', 'Siri Fort, Vigyan Bhawan, Kamani, MP-IDSA', '4'),
        (None, 'Stadiums', 'JLN, IG Arena, Talkatora, Arun Jaitley, Tau Devi Lal', '5'),
    ], {'grow': True}),
        ('rec', '<b>Delivered at 20 of the 21.</b> *Yashobhoomi is a venue we can provide for.', 'check')],
    alt='Delhi NCR venues infographic: 21 venue guides for Temporary Internet Leased Line and Event WiFi - convention centres, hotels, auditoriums and stadiums',
    cap='The 21 Delhi NCR venues with their own guide, grouped by type: four convention centres, eight hotels, four auditoriums and five stadiums.')


def by_path():
    return {s['path']: s for s in SPECS}

def urls(spec):
    base = IMG_DIR + spec['img']
    return base + '-540.webp', base + '-1080.webp', base + '-1080.png'

def markup(spec):
    w540, w1080, png = urls(spec)
    return (f'<div class=diagram><picture><source sizes="(min-width:800px) 712px,100vw" srcset="{w540} 540w,{w1080} 1080w" type=image/webp>'
            f'<img alt="{esc(spec["alt"])}" decoding=async height=1080 loading=lazy src={png} width=1080></picture>'
            f'<p class=diagram-cap>{esc(spec["cap"])}</div>')

if __name__ == '__main__':
    print(len(SPECS), 'specs')
    import collections
    print(collections.Counter(s['path'].split('/')[0] if '/' in s['path'] else 'root' for s in SPECS))
    dup = [k for k, v in collections.Counter(s['img'] for s in SPECS).items() if v > 1]
    print('dup imgs', dup)
    dupc = [k for k, v in collections.Counter(s['cap'] for s in SPECS).items() if v > 1]
    print('dup caps', dupc)
    print('max alt', max(len(s['alt']) for s in SPECS), 'max cap', max(len(s['cap']) for s in SPECS))
