"""Infographics for the three pages from the 20 Nov 2026 brief (rapid deployment, RF vs fibre, managed WiFi & LAN only).
Figures: LeTV at Hyatt Regency Delhi (fibre leased line, within one day) and IRL 2026 at BIC (within three days) come from the
user's brief; bandwidths, lead times and AP counts come from the verified records already on the site."""
import sys
sys.path.insert(0, '/home/claude/work/tools')
from ig_specs import LEAD, esc, IMG_DIR  # noqa: F401

SPECS = []

def add(path, img, **kw):
    kw.update(path=path, img=img)
    SPECS.append(kw)

# v2 (3 Dec 2026): the November 2026 return to Buddh International Circuit added; new file name so the
# year-long immutable cache on /assets/img/ never serves the two-deployment version
add('services/rapid-deployment-event-internet-connectivity-india.html', 'rapid-deployment-event-internet-connectivity-india-infographic-v2',
    acc='teal', eyebrow='Rapid deployment · India', tag='Delivered', h1='How fast we have delivered', h1cls='m',
    sub='Speed depends on the venue: its existing connectivity, ISP availability and technical feasibility',
    body=[('stats', [('< 1 day', 'IRL 2026, Buddh International Circuit, Nov: a 10:30 PM call, live by the next evening'),
                     ('1 day', 'LeTV launch, Hyatt Regency Delhi: fibre leased line arranged and terminated'),
                     ('3 days', 'Indian Racing League 2026, Buddh International Circuit: fibre + RF')]),
          LEAD,
          ('rec', 'Send the venue, dates and bandwidth first: we confirm the fastest route available there', 'pin')],
    alt='Rapid deployment infographic: Webpix had everything set up at Buddh International Circuit within a day of a 10:30 PM call in '
        'November 2026, terminated a fibre leased line for LeTV at Hyatt Regency Delhi within one day and delivered connectivity for '
        'IRL 2026 at Buddh International Circuit within three days, with typical lead times by route',
    cap='Three deployments under tight deadlines, and our typical lead time for each route to a venue.')

add('articles/rf-wireless-link-vs-optical-fibre-internet-for-events-india.html', 'rf-wireless-link-vs-optical-fibre-internet-for-events-india-infographic',
    acc='blue', eyebrow='Connectivity guide', tag='Event internet', h1='RF wireless link vs optical fibre', h1cls='m',
    sub='Two ways to bring a dedicated temporary internet line to an event venue',
    body=[('table', ['', 'RF wireless link', 'Optical fibre'], [
              ('Carries data as', 'radio waves between two antennas', 'pulses of light through glass'),
              ('Typical time to go live', '2-3 days, weather and line of sight permitting', '2-3 days at a fibre point, 4-8 days for a new run'),
              ('Bandwidth', 'depends on the radios and spectrum', 'very high: up to 100 Gbps where feasible'),
              ('Line of sight', 'needed, with a clear Fresnel zone', 'not needed'),
              ('Interference', 'can be affected by RF congestion', 'immune to electromagnetic interference'),
              ('Best for', 'hard-to-cable sites, fast starts, backup', 'high bandwidth, streaming, the primary line'),
          ], '1fr 1.25fr 1.25fr'),
          ('rec', 'Critical events: fibre primary + RF backup on a separate path, as at IRL 2026', 'check')],
    alt='RF wireless link vs optical fibre infographic for event internet in India: how each carries data, time to go live, bandwidth, '
        'line of sight, interference and best use',
    cap='RF and fibre side by side, and the combination we use when a dropped connection is not an option.')

add('services/managed-event-wifi-wired-lan-deployment-india.html', 'managed-event-wifi-wired-lan-deployment-india-infographic',
    acc='purple', eyebrow='Managed WiFi and wired LAN', tag='Your internet, our network', h1='Already have internet? We build the network', h1cls='m',
    sub='Ruckus WiFi and wired LAN, deployed and run by our engineers',
    body=[('panel', 'From your line to every user', [('flow', [
              {'t': 'Your internet connection', 's': 'arranged by you or the venue', 'ic': 'cable'},
              {'t': 'Webpix switches + Ruckus controller', 's': 'separate networks for each group', 'ic': 'router'},
              [{'t': 'Managed Ruckus WiFi', 's': 'guests, staff, exhibitors', 'ic': 'wifi'},
               {'t': 'Wired LAN drops', 's': 'registration, POS, production, media', 'ic': 'network'}],
          ])], {'cls': 'grow'}),
          ('strip', [('Option 1', 'we arrange the internet as well'), ('Option 2', 'you bring the internet; we do WiFi and LAN')])],
    alt='Managed event WiFi and wired LAN infographic: the client\'s own internet connection feeding Webpix switches and a Ruckus controller, '
        'then managed WiFi and wired LAN for registration, POS, production and media',
    cap='How our WiFi and wired LAN sit on an internet connection you have already arranged.')

def by_path():
    return {s['path']: s for s in SPECS}

def markup(spec):
    base = IMG_DIR + spec['img']
    return (f'<div class=diagram><picture><source sizes="(min-width:800px) 712px,100vw" srcset="{base}-540.webp 540w,{base}-1080.webp 1080w" type=image/webp>'
            f'<img alt="{esc(spec["alt"])}" decoding=async height=1080 loading=lazy src={base}-1080.png width=1080></picture>'
            f'<p class=diagram-cap>{esc(spec["cap"])}</div>')

if __name__ == '__main__':
    import ig_engine, os, shutil
    out = '/tmp/claude-0/-home-claude/6c010c21-ae73-5538-98fd-8e27cabfba3d/scratchpad/ig_nov20/'
    rep = ig_engine.render(SPECS, out)
    print(rep)
    dest = '/home/claude/work/prod/site/assets/img/infographics/'
    for s in SPECS:
        print(s['img'], ig_engine.export(out + s['img'] + '-raw.png', dest + s['img']))
