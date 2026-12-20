#!/usr/bin/env python3
"""Builds the town pages under /areas/ plus /areas/index.html and sitemap.xml.

Run from the repository root:  python3 _build/generate_areas.py
GitHub Pages does not publish folders that start with "_", so this script stays private.
To add a town, add an entry to TOWNS and run the script again.
"""
import html, json, os, datetime

SITE = "https://anchoryourproperty.com"
PHONE_DISPLAY = "(508) 685-5658"
PHONE_TEL = "+15086855658"
TODAY = datetime.date.today().isoformat()

# Each town gets its own wording so the pages aren't copies of each other.
TOWNS = [
    dict(slug="attleboro", name="Attleboro", st="MA", county="Bristol County", kind="city",
         intro="From downtown and South Attleboro to the neighborhoods off Route 123 and Route 152, Attleboro is our home base, and we're usually the closest crew to your driveway.",
         homes="Attleboro has everything from older homes with tight, sloped driveways near downtown to newer subdivisions with long, wide ones. Older asphalt here often has years of freeze-thaw cracking that needs filling before it's sealed.",
         winter="Being based right here means we're on Attleboro routes first when a storm starts, and back out for cleanup passes as it winds down.",
         nearby=["north-attleborough", "seekonk", "rehoboth", "norton", "mansfield", "pawtucket"]),
    dict(slug="north-attleborough", name="North Attleborough", st="MA", county="Bristol County", kind="town",
         intro="From the Route 1 retail corridor to the neighborhoods around Attleborough Falls and the I-95/I-295 interchange, we keep North Attleborough driveways and lots in shape all year.",
         homes="North Attleborough mixes older village homes with newer cul-de-sac neighborhoods. Many driveways here get heavy road-salt exposure from nearby main roads, which dries asphalt out faster.",
         winter="Route 1 businesses need lots open before the first customer arrives, so commercial stops are cleared early and re-checked through long storms.",
         nearby=["attleboro", "plainville", "mansfield", "wrentham", "cumberland"]),
    dict(slug="seekonk", name="Seekonk", st="MA", county="Bristol County", kind="town",
         intro="From the busy Route 6 and Route 114A corridors to quiet neighborhoods near the Rhode Island line, we sealcoat and plow all over Seekonk.",
         homes="Seekonk homes tend to sit on larger lots with longer driveways, so crack filling before sealcoating matters: small cracks spread across a long run of asphalt fast.",
         winter="With big retail lots on Route 6 and long residential driveways, Seekonk storms call for both truck plowing and hand shoveling of walkways and steps.",
         nearby=["rehoboth", "attleboro", "pawtucket"]),
    dict(slug="rehoboth", name="Rehoboth", st="MA", county="Bristol County", kind="town",
         intro="Rehoboth's long rural driveways and back roads off Route 44 and Route 118 are exactly the kind of pavement we like protecting, and plowing.",
         homes="Rehoboth driveways are often long, sometimes with farm or equipment traffic, and they take a beating from sun, water and frost. Sealcoating and crack filling add years before a costly repave.",
         winter="Long rural driveways fill in quickly when snow drifts across open fields, so we plan Rehoboth routes to get back for follow-up passes.",
         nearby=["seekonk", "attleboro", "norton", "taunton"]),
    dict(slug="norton", name="Norton", st="MA", county="Bristol County", kind="town",
         intro="From neighborhoods along Route 123 and Route 140 to the I-495 area, Anchor serves homes and businesses across Norton.",
         homes="Norton has a lot of wooded lots where shade and moisture keep driveways damp, which speeds up cracking. Sealcoating seals that moisture out.",
         winter="Shaded Norton driveways hold ice longer after a storm, so we offer salting and ice-melt treatment along with plowing.",
         nearby=["mansfield", "attleboro", "taunton", "rehoboth"]),
    dict(slug="mansfield", name="Mansfield", st="MA", county="Bristol County", kind="town",
         intro="From downtown Mansfield and the Route 140 and Route 106 area to the I-95 and I-495 area, we handle sealcoating and snow plowing all over town.",
         homes="Mansfield's mix of downtown homes and newer neighborhoods means driveways of every size and age. We match the prep, from simple cleaning to full crack filling, to what yours actually needs.",
         winter="Commercial lots need to be clear before the workday starts, so we schedule Mansfield commercial stops for early-morning clearing.",
         nearby=["norton", "foxborough", "north-attleborough", "attleboro"]),
    dict(slug="plainville", name="Plainville", st="MA", county="Norfolk County", kind="town",
         intro="Along Route 1 and Route 106 and in the neighborhoods off I-495, Plainville homeowners and businesses count on us for summer sealcoating and winter plowing.",
         homes="Plainville has plenty of mid-size suburban driveways that are right at the age where sealcoating pays off most: before small cracks become potholes.",
         winter="Route 1 lots and neighborhood driveways are both on our Plainville routes, with commercial lots salted to keep them safe after plowing.",
         nearby=["north-attleborough", "wrentham", "foxborough"]),
    dict(slug="foxborough", name="Foxborough", st="MA", county="Norfolk County", kind="town",
         intro="From the town common to the Route 1 corridor near Patriot Place, Anchor keeps Foxborough pavement sealed in summer and clear in winter.",
         homes="Foxborough driveways range from historic homes near the common to large newer properties, and many see heavy traffic. Regular sealcoating keeps them looking sharp and holding up.",
         winter="Foxborough storms often bring heavy, wet snow, so we plow early and come back to keep driveways and lots from icing over.",
         nearby=["mansfield", "plainville", "wrentham"]),
    dict(slug="wrentham", name="Wrentham", st="MA", county="Norfolk County", kind="town",
         intro="From Route 1 and Route 1A to the neighborhoods around Lake Pearl and the commercial areas near I-495, we sealcoat and plow throughout Wrentham.",
         homes="Wrentham's larger lots and longer driveways benefit from regular sealcoating, which protects a big investment in asphalt for far less than repaving.",
         winter="Longer Wrentham driveways are plowed by truck, with walkways and steps shoveled by hand on request.",
         nearby=["plainville", "foxborough", "north-attleborough", "cumberland"]),
    dict(slug="taunton", name="Taunton", st="MA", county="Bristol County", kind="city",
         intro="From the Taunton Green area to commercial lots along Route 44 and Route 140 and the Route 24 corridor, Anchor serves homes and businesses across the city.",
         homes="Taunton has a lot of older city driveways alongside newer neighborhoods. Older asphalt often needs crack filling and patching before it's ready for sealer, and we handle both.",
         winter="Taunton commercial lots need lanes and spaces cleared fast, and we offer seasonal plans or per-storm service.",
         nearby=["norton", "rehoboth"]),
    dict(slug="pawtucket", name="Pawtucket", st="RI", county="Providence County", kind="city",
         intro="Just over the line from Attleboro, we sealcoat and plow Pawtucket driveways and commercial lots near I-95.",
         homes="Pawtucket has many tightly packed city driveways and shared lots. Clean edges and careful sealing matter when space is tight.",
         winter="City driveways leave little room to pile snow, so in Pawtucket we plow carefully and shovel walkways and steps by hand.",
         nearby=["cumberland", "seekonk", "attleboro"]),
    dict(slug="cumberland", name="Cumberland", st="RI", county="Providence County", kind="town",
         intro="From the Route 114 and Route 120 neighborhoods to the Diamond Hill area's hillside driveways, Anchor serves homes and businesses across Cumberland.",
         homes="Hillside driveways in Cumberland shed a lot of water, which washes out edges and opens cracks. Crack filling plus sealcoating keeps that water out of the base.",
         winter="Sloped Cumberland driveways get slick fast, so plowing is paired with salting or ice melt where you need traction.",
         nearby=["pawtucket", "north-attleborough", "wrentham", "attleboro"]),
]

# Extra per-town content (titles, second paragraphs, lists, notes and town-specific FAQs).
# Kept separate from TOWNS above so each town's wording is easy to find and edit.
TOWN_EXTRA = {
    'attleboro': {'title': 'Sealcoating & Snow Removal Attleboro, MA | Anchor',
         'desc': 'Attleboro-based crew for driveway sealcoating, crack filling and line striping, plus 24/7 snow plowing and salting. Free estimates: (508) '
                 '685-5658.',
         'seal_h2': 'Driveway & Parking Lot Sealcoating in Attleboro',
         'homes2': "Because we're based in town, an Attleboro estimate is a short drive for us, and no job is too small, from a single driveway to a handful "
                   'of cracks before they spread.',
         'seal_list': [('Tight downtown driveways', 'hand-edged along walks, curbs and foundations'),
                       ('Long subdivision driveways', "crack filling first so small cracks don't spread"),
                       ('Hebronville, Dodgeville & Briggs Corner', 'older pavement patched before sealing'),
                       ('Small business lots', 'sealcoating and fresh line striping in one visit')],
         'snow_h2': '24/7 Snow Plowing & Salting in Attleboro',
         'winter2': 'Steep driveways near downtown get salted as well as plowed, and South Attleboro commercial lots are cleared ahead of the morning rush '
                    'along Route 1 and Route 1A.',
         'notes_h': 'Good to know in Attleboro',
         'notes': ['<b>Closest crew:</b> our home base, so Attleboro is first on the route',
                   '<b>Sloped driveways:</b> ask about salting along with plowing',
                   '<b>Book sealcoating early:</b> getting on the spring schedule early gets you the best dates'],
         'faqs': [('Are you actually based in Attleboro?',
                   'Yes. Anchor Sealcoating is locally owned and based in Attleboro, so Attleboro driveways and lots are the closest stops on our routes in '
                   'every season.'),
                  ('Do you plow steep driveways near downtown Attleboro?',
                   'Yes. We plow sloped driveways and pair them with salting or ice melt so they have traction once the snow is cleared. Mention the slope '
                   "when you sign up and we'll plan for it."),
                  ('Can you sealcoat and stripe a small business lot in Attleboro?',
                   'Yes. We clean, crack-fill, sealcoat and then restripe parking stalls, handicap spaces and arrows, so a small lot is finished in one '
                   'project. Call (508) 685-5658 for a free estimate.'),
                  ('Do you serve South Attleboro, Hebronville and Briggs Corner?',
                   'Yes. We cover all of Attleboro, including South Attleboro, Hebronville, Dodgeville and Briggs Corner, for both sealcoating and snow '
                   'removal.')]},
    'north-attleborough': {'title': 'Sealcoating & Snow Plowing North Attleborough, MA | Anchor',
         'desc': 'Sealcoating, crack filling and striping for North Attleborough driveways and Route 1 lots, plus 24/7 snow plowing and salting. Call (508) '
                 '685-5658.',
         'seal_h2': 'Sealcoating & Crack Filling in North Attleborough',
         'homes2': 'Salt-dried asphalt turns gray and brittle at the edges first. A fresh sealcoat restores the binder on top, and we fill edge cracks '
                   'before they let water under the driveway.',
         'seal_list': [('Salt-exposed driveways', 'resealed before gray, brittle edges crack'),
                       ('Cul-de-sac neighborhoods', 'wide turnaround driveways sealed in one visit'),
                       ('Attleborough Falls & Adamsdale', 'older village asphalt patched before sealing'),
                       ('Route 1 retail lots', 'crack filling, sealcoating and restriping')],
         'snow_h2': 'Commercial & Residential Snow Plowing in North Attleborough',
         'winter2': 'In the neighborhoods, we plow driveways and shovel walkways and steps so you can get out of the house the morning after a storm.',
         'notes_h': 'Good to know in North Attleborough',
         'notes': ['<b>Road salt:</b> driveways near main roads usually need sealing more often',
                   '<b>Retail lots:</b> plowed before opening and re-checked in long storms',
                   '<b>Homes:</b> driveway plowing with walkway shoveling and salting add-ons'],
         'faqs': [('How often should I sealcoat a North Attleborough driveway near a main road?',
                   'Most driveways do well with a coat every 2 to 3 years, but driveways that take a lot of road salt dry out faster and may need it on the '
                   "shorter end. We'll tell you honestly at the estimate whether yours is due."),
                  ('Do you plow retail and office lots on Route 1 in North Attleborough?',
                   'Yes. We plow, salt and clear entrances for commercial lots along Route 1, scheduled so lots are open before business hours, with '
                   'seasonal contracts or per-push pricing.'),
                  ('Can I add walkway shoveling to my North Attleborough driveway plan?',
                   'Yes. Walkway and step shoveling and salting can be added to any residential snow plan in North Attleborough.'),
                  ('Do you work in Attleborough Falls and Adamsdale?',
                   'Yes. We serve all of North Attleborough, including Attleborough Falls, Adamsdale and the neighborhoods off Route 1 and Route 152.')]},
    'seekonk': {'title': 'Sealcoating & Snow Removal Seekonk, MA | Anchor',
         'desc': 'Long-driveway sealcoating and crack filling in Seekonk, plus 24/7 plowing for Route 6 lots and homes near the RI line. Free estimates: '
                 '(508) 685-5658.',
         'seal_h2': 'Long-Driveway Sealcoating in Seekonk',
         'homes2': 'On a long driveway, we look closely at the apron by the street and the turnaround near the garage, where tires twist and wear asphalt '
                   'fastest, and patch those spots before sealing.',
         'seal_list': [('Long residential driveways', 'cracks filled along the full length first'),
                       ('Aprons & turnarounds', 'worn, high-traffic spots patched before sealing'),
                       ('Route 6 commercial lots', 'sealcoating plus crisp new stall striping'),
                       ('Homes near the RI line', 'same crew and pricing as the rest of Seekonk')],
         'snow_h2': 'Driveway & Parking Lot Plowing in Seekonk',
         'winter2': 'Long driveways take more passes to keep open in a heavy storm, so seasonal Seekonk customers get repeat visits rather than one push at '
                    'the end.',
         'notes_h': 'Good to know in Seekonk',
         'notes': ['<b>Long driveways:</b> priced by size, with crack filling quoted separately',
                   '<b>Heavy storms:</b> seasonal plans include repeat passes',
                   '<b>Walkways:</b> hand shoveling available with plowing'],
         'faqs': [('How do you price sealcoating for a long Seekonk driveway?',
                   'Price depends on the size and condition of the driveway and how much crack filling or patching it needs. We measure it at a free '
                   'estimate and give you a clear price. Call (508) 685-5658.'),
                  ('Do you plow Route 6 retail lots in Seekonk?',
                   'Yes. We plow, salt and clear entrances and sidewalks for commercial lots on Route 6 and Route 114A, on seasonal contracts or per-push '
                   'pricing.'),
                  ('Will you come back during a long storm for my long driveway?',
                   'Yes. Seasonal customers get repeat passes in long or heavy storms so the driveway never gets too deep to plow, plus a cleanup pass when '
                   'it ends.'),
                  ('Can you shovel walkways and steps in Seekonk too?',
                   'Yes. Walkway, step and stair shoveling and salting are available along with driveway plowing.')]},
    'rehoboth': {'title': 'Driveway Sealcoating & Snow Plowing Rehoboth, MA | Anchor',
         'desc': 'Sealcoating and crack filling for long rural Rehoboth driveways, plus 24/7 plowing with follow-up passes for drifting snow. Call (508) '
                 '685-5658.',
         'seal_h2': 'Sealcoating & Crack Filling for Rural Rehoboth Driveways',
         'homes2': 'Open, sunny driveways fade fastest, and edges along lawns and fields crumble as water gets underneath. We fill and patch the edges first '
                   'so the sealer has solid pavement to protect.',
         'seal_list': [('Long country driveways', 'full-length crack filling before sealing'),
                       ('Sunny, open pavement', 'sealed to block the UV that fades and dries it'),
                       ('Crumbling edges', 'patched where lawn and field water gets under'),
                       ('Farm stands & small lots', 'sealcoating and simple line striping')],
         'snow_h2': 'Rural Snow Plowing in Rehoboth',
         'winter2': 'Long, open driveways also refreeze after a storm, so salting and ice melt are worth adding where your driveway meets the road or climbs '
                    'a slope.',
         'notes_h': 'Good to know in Rehoboth',
         'notes': ['<b>Drifting snow:</b> follow-up passes are planned into Rehoboth routes',
                   '<b>Equipment traffic:</b> tell us if trucks or tractors use the driveway',
                   '<b>Edges:</b> crumbling edges are patched before sealing'],
         'faqs': [('Do you plow long rural driveways in Rehoboth?',
                   'Yes. Long driveways are a big part of our Rehoboth route. Because open fields cause drifting, we plan to come back for follow-up passes '
                   'after the first push.'),
                  ('Can sealcoating help a Rehoboth driveway that carries farm equipment?',
                   'Sealcoating protects the surface from water, sun and fuel spills, but heavy equipment can still crack weak spots. We fill cracks and '
                   "patch damaged sections first, and we'll tell you honestly if a section needs more than sealing."),
                  ('Do you salt rural driveways after plowing?',
                   'Yes. Salting and ice melt are available after plowing, which helps most where a driveway meets the road or runs up a slope.'),
                  ('Do you serve all of Rehoboth?',
                   'Yes. We cover Rehoboth along Route 44, Route 118 and the back roads in between, for both sealcoating and snow removal.')]},
    'norton': {'title': 'Sealcoating & Snow Removal Norton, MA | Anchor',
         'desc': 'Sealcoating for shaded, damp Norton driveways and 24/7 snow plowing with salting and ice-melt treatment. Free estimates: (508) 685-5658.',
         'seal_h2': 'Sealcoating Shaded Driveways in Norton',
         'homes2': 'Shaded driveways also collect leaves, pine needles and moss, which hold water against the asphalt. We clean all of that off and let the '
                   'surface dry before any crack filler or sealer goes down.',
         'seal_list': [('Wooded, shaded driveways', 'cleaned of leaves and moss so sealer bonds'),
                       ('Damp, cracking asphalt', 'cracks filled to keep moisture out of the base'),
                       ('Root-heaved sections', "assessed and patched where they've broken up"),
                       ('I-495 area businesses', 'lot sealcoating and line striping')],
         'snow_h2': 'Snow Plowing & Ice Control in Norton',
         'winter2': 'A driveway that never sees sun can stay icy for days, so for those properties we recommend adding ice control to a seasonal plan rather '
                    'than calling after the fact.',
         'notes_h': 'Good to know in Norton',
         'notes': ['<b>Shade:</b> shaded driveways stay icy longer, so add salting',
                   '<b>Leaves &amp; moss:</b> cleared before any sealcoating',
                   '<b>Tree roots:</b> heaved sections are patched, not just sealed over'],
         'faqs': [('Why does my shaded Norton driveway crack faster?',
                   'Shade keeps asphalt damp, and leaves and moss hold water against it. That moisture gets into small cracks and widens them as it freezes. '
                   'Filling cracks and sealcoating keeps the water out.'),
                  ('Do you salt shaded driveways in Norton after plowing?',
                   'Yes. Shaded driveways hold ice longer, so we offer salting and ice melt after plowing, and recommend adding it to a seasonal plan for '
                   "driveways that don't get much sun."),
                  ('Can you sealcoat over tree-root bumps?',
                   "Sealer won't fix heaved or broken pavement. We assess root damage at the estimate and patch sections that have broken up before sealing "
                   'the rest.'),
                  ('Do you plow businesses near I-495 in Norton?',
                   'Yes. We plow, salt and clear entrances for commercial lots across Norton, on seasonal contracts or per-push pricing.')]},
    'mansfield': {'title': 'Sealcoating & Snow Plowing Mansfield, MA | Anchor',
         'desc': 'Mansfield driveway sealcoating and crack filling, plus early-morning commercial snow plowing near I-95 and I-495. Call (508) 685-5658.',
         'seal_h2': 'Driveway & Commercial Lot Sealcoating in Mansfield',
         'homes2': 'For commercial and industrial lots near I-95 and I-495, we schedule sealcoating and striping in sections so part of the lot stays open '
                   'while the rest cures.',
         'seal_list': [('Downtown homes', 'older driveways crack-filled and patched first'),
                       ('Newer neighborhoods', 'first sealcoat to protect young asphalt'),
                       ('Commercial & industrial lots', 'sealed in sections to keep the lot open'),
                       ('Line striping', 'stalls, handicap spaces and arrows repainted')],
         'snow_h2': 'Early-Morning Snow Removal in Mansfield',
         'winter2': 'Commuters need their driveways open early too, so residential customers on a seasonal plan are cleared without having to call, and can '
                    'add walkway shoveling and salting.',
         'notes_h': 'Good to know in Mansfield',
         'notes': ['<b>Business lots:</b> sealcoating can be done in sections',
                   '<b>Early starts:</b> commercial stops are cleared before the workday',
                   '<b>Commuters:</b> seasonal plans clear your driveway without a call'],
         'faqs': [('Can you sealcoat my Mansfield business lot without closing it?',
                   "Usually, yes. We can sealcoat and stripe a commercial lot in sections so part of it stays open while the rest cures. We'll plan the "
                   'phasing with you at the estimate.'),
                  ('Will my Mansfield lot be plowed before employees arrive?',
                   "That's how we plan commercial routes in Mansfield: lots, entrances and sidewalks cleared early, then re-checked and salted during long "
                   'storms.'),
                  ('Does a newer Mansfield driveway need sealcoating?',
                   'New asphalt should cure for a while before the first coat. After that, sealing every 2 to 3 years keeps it from drying out and cracking. '
                   "Ask at your estimate and we'll tell you if it's ready."),
                  ('Do you clear walkways for Mansfield homes?', 'Yes. Walkway, step and stair shoveling and salting can be added to residential plowing.')]},
    'plainville': {'title': 'Sealcoating & Snow Plowing Plainville, MA | Anchor',
         'desc': 'Timely sealcoating and crack filling for Plainville driveways, plus 24/7 plowing and salting for Route 1 lots and homes. Call (508) '
                 '685-5658.',
         'seal_h2': 'Sealcoating Plainville Driveways at the Right Time',
         'homes2': "The warning signs are easy to spot: gray, faded asphalt, hairline cracks, and loose stones on the surface. If you're seeing them, a "
                   'crack fill and sealcoat now costs far less than patching later.',
         'seal_list': [('Faded, gray driveways', 'sealed back to a deep black finish'),
                       ('Hairline cracks', 'filled before they turn into potholes'),
                       ('Loose surface stones', 'sealed to lock the surface back down'),
                       ('Route 1 business lots', 'sealcoating and restriping')],
         'snow_h2': 'Snow Plowing & Salting in Plainville',
         'winter2': 'For homes, we plow driveways and can add walkway shoveling so the path to your door is clear too.',
         'notes_h': 'Good to know in Plainville',
         'notes': ['<b>Timing:</b> seal at the first signs of fading and hairline cracks',
                   '<b>Commercial lots:</b> salted after every plow',
                   '<b>Homes:</b> driveway plowing with walkway shoveling available'],
         'faqs': [('How do I know my Plainville driveway is ready for sealcoating?',
                   "Faded gray color, hairline cracks and loose stones on the surface are the usual signs. If you see them, it's a good time to crack-fill "
                   'and seal before the damage spreads.'),
                  ('Do you salt Route 1 parking lots in Plainville?',
                   'Yes. Commercial lots on our Plainville route are salted after plowing, and re-checked during long storms.'),
                  ('Can you shovel my walkway as well as plow the driveway?',
                   'Yes. Walkway, step and stair shoveling and salting can be added to driveway plowing in Plainville.'),
                  ('Do you cover the neighborhoods near I-495 in Plainville?',
                   'Yes. We serve all of Plainville, along Route 1 and Route 106 and the neighborhoods off I-495.')]},
    'foxborough': {'title': 'Sealcoating & Snow Removal Foxborough, MA | Anchor',
         'desc': 'Sealcoating for Foxborough driveways near the common and on newer properties, plus 24/7 plowing for heavy, wet snow. Free estimates: (508) '
                 '685-5658.',
         'seal_h2': 'Driveway Sealcoating in Foxborough',
         'homes2': 'On older properties near the common, we take extra care with edges along granite curbs, walkways and brick, so the sealer goes where it '
                   'should and nowhere else.',
         'seal_list': [('Historic homes near the common', 'careful edging along curbs and walks'),
                       ('Large newer properties', 'big driveways sealed in a single visit'),
                       ('High-traffic driveways', 'worn tire paths patched before sealing'),
                       ('Route 1 businesses', 'lot sealcoating and line striping')],
         'snow_h2': 'Snow Plowing for Heavy, Wet Foxborough Storms',
         'winter2': 'Heavy snow is hard on backs and snowblowers, so many Foxborough homeowners add walkway and step shoveling to their plan and skip the '
                    'shovel entirely.',
         'notes_h': 'Good to know in Foxborough',
         'notes': ['<b>Wet snow:</b> plowed early, before it packs down and freezes',
                   '<b>Historic properties:</b> careful edging along granite and brick',
                   '<b>Walkways:</b> shoveling add-on for steps and paths'],
         'faqs': [('Do you sealcoat driveways at historic homes near Foxborough common?',
                   'Yes. We hand-edge carefully along granite curbs, brick and walkways so sealer stays on the asphalt.'),
                  ('How do you handle heavy, wet snow in Foxborough?',
                   "We plow early, before wet snow packs down and freezes into ice, then return for cleanup passes and salting so driveways and lots don't "
                   'ice over.'),
                  ('Do you plow businesses along Route 1 in Foxborough?',
                   'Yes. We plow, salt and clear entrances and sidewalks for Foxborough commercial lots, on seasonal contracts or per-push pricing.'),
                  ('Can you shovel steps and walkways in Foxborough?',
                   'Yes. Walkway, step and stair shoveling and salting are available with residential plowing.')]},
    'wrentham': {'title': 'Sealcoating & Snow Plowing Wrentham, MA | Anchor',
         'desc': 'Sealcoating and crack filling for long Wrentham driveways, plus 24/7 truck plowing and hand shoveling near Route 1 and I-495. Call (508) '
                 '685-5658.',
         'seal_h2': 'Protecting Larger Driveways in Wrentham',
         'homes2': 'On a long driveway, the cost of repaving adds up fast. Keeping it crack-filled and sealed every few years is the cheapest way to make '
                   'the asphalt you have last.',
         'seal_list': [('Long driveways', 'regular sealing to delay costly repaving'),
                       ('Homes near Lake Pearl', 'edges sealed where water runs off lawns'),
                       ('Cracked sections', 'hot-pour crack filling before every coat'),
                       ('Commercial lots near I-495', 'sealcoating and line striping')],
         'snow_h2': 'Truck Plowing & Hand Shoveling in Wrentham',
         'winter2': 'On a seasonal plan, long driveways get repeat passes in heavy storms so they never get too deep to clear, plus salting where they slope '
                    'toward the road.',
         'notes_h': 'Good to know in Wrentham',
         'notes': ['<b>Long driveways:</b> sealing every few years beats repaving',
                   '<b>Storms:</b> repeat passes on seasonal plans',
                   '<b>Walkways:</b> hand shoveling on request'],
         'faqs': [('Is sealcoating worth it for a long Wrentham driveway?',
                   'Usually, yes. Sealcoating and crack filling cost a fraction of repaving, and on a long driveway that difference is large. Keeping it '
                   'sealed every 2 to 3 years helps the existing asphalt last much longer.'),
                  ('Do you shovel walkways in Wrentham as well as plow?',
                   'Yes. Driveways are plowed by truck, and walkways, steps and stairs can be shoveled by hand and salted on request.'),
                  ('Do you plow commercial properties near I-495 in Wrentham?',
                   'Yes. We plow, salt and clear entrances for Wrentham commercial lots, on seasonal contracts or per-push pricing.'),
                  ('Do you serve the Lake Pearl area?',
                   'Yes. We cover all of Wrentham, including the neighborhoods around Lake Pearl and along Route 1 and Route 1A.')]},
    'taunton': {'title': 'Sealcoating & Snow Removal Taunton, MA | Anchor',
         'desc': 'Crack filling, patching and sealcoating for older Taunton driveways and lots, plus fast 24/7 commercial snow removal. Free estimates: '
                 '(508) 685-5658.',
         'seal_h2': 'Patching, Crack Filling & Sealcoating in Taunton',
         'homes2': "We'll tell you straight whether a Taunton driveway is a good candidate for sealcoating or has broken up too far. Sealer protects good "
                   "asphalt; it can't hold together pavement that's already failing.",
         'seal_list': [('Older city driveways', 'patched and crack-filled before sealing'),
                       ('Newer neighborhoods', 'sealed early to keep them looking new'),
                       ('Route 44 & Route 140 lots', 'sealcoating and fresh striping'),
                       ('Honest assessments', "we'll say if repair beats sealing")],
         'snow_h2': 'Commercial Snow Removal in Taunton',
         'winter2': 'For businesses, we clear drive lanes and entrances first so traffic can move, then push back the spaces and salt, with repeat visits '
                    'through long storms.',
         'notes_h': 'Good to know in Taunton',
         'notes': ['<b>Older asphalt:</b> usually needs patching before sealing',
                   '<b>Business lots:</b> lanes and entrances cleared first',
                   "<b>Straight answers:</b> we'll tell you if sealing won't help"],
         'faqs': [('Can you sealcoat an old, cracked driveway in Taunton?',
                   "Often, yes, after the cracks are filled and broken sections patched. If a driveway has failed too far for sealing to help, we'll tell "
                   'you at the free estimate.'),
                  ('How do you plow a busy Taunton commercial lot?',
                   'We clear drive lanes and entrances first so traffic can move, then clear spaces and sidewalks, salt, and come back during long storms.'),
                  ('Do you offer per-storm snow removal in Taunton?',
                   'Yes. Seasonal plans clear you automatically, or call or text (508) 685-5658 for one-time plowing, shoveling or salting.'),
                  ('Do you stripe parking lots in Taunton?',
                   'Yes. After sealcoating we repaint stalls, handicap spaces, arrows and curb markings for commercial lots.')]},
    'pawtucket': {'title': 'Sealcoating & Snow Removal Pawtucket, RI | Anchor',
         'desc': 'Careful sealcoating for tight Pawtucket city driveways and shared lots, plus 24/7 plowing and hand shoveling. Free estimates: (508) '
                 '685-5658.',
         'seal_h2': 'Sealcoating Tight City Driveways in Pawtucket',
         'homes2': "When a driveway runs right along a house, a fence or a neighbor's property, we hand-edge the borders and keep sealer off siding, walls "
                   'and walkways.',
         'seal_list': [('Narrow city driveways', 'hand-edged along houses and fences'),
                       ('Shared driveways', 'sealed in one job, with all owners agreed'),
                       ('Multifamily lots', 'sealcoating plus fresh stall striping'),
                       ('Business lots near I-95', 'sealcoating and line striping')],
         'snow_h2': 'Snow Plowing & Shoveling in Pawtucket',
         'winter2': "Where there's nowhere to push snow, we plan where it goes before the season starts, so the driveway is clear without burying cars, "
                    'walks or the street.',
         'notes_h': 'Good to know in Pawtucket',
         'notes': ['<b>Tight spaces:</b> careful plowing plus hand shoveling',
                   '<b>Shared driveways:</b> one estimate covers the whole driveway',
                   '<b>Close by:</b> just over the line from our Attleboro base'],
         'faqs': [("Do you work in Pawtucket even though you're based in Massachusetts?",
                   "Yes. Pawtucket is just over the line from our Attleboro base, and it's a regular part of our sealcoating and snow routes."),
                  ('Can you sealcoat a shared driveway in Pawtucket?',
                   'Yes. We can seal a shared driveway in one job. Everyone who uses it should agree on the timing, since it has to stay closed for about 24 '
                   'to 48 hours while it cures.'),
                  ('Where does the snow go on a small Pawtucket driveway?',
                   'We plan that before the season: where snow can be piled, what needs to be hand-shoveled, and what we have to avoid, like cars, walkways '
                   'and the street.'),
                  ('Do you plow multifamily and commercial lots in Pawtucket?',
                   'Yes. We plow, salt and shovel entrances and walkways for multifamily and commercial properties, on seasonal plans or per storm.')]},
    'cumberland': {'title': 'Sealcoating & Snow Plowing Cumberland, RI | Anchor',
         'desc': 'Crack filling and sealcoating for hillside Cumberland driveways, plus 24/7 plowing with salting for sloped drives. Call (508) 685-5658.',
         'seal_h2': 'Sealcoating Hillside Driveways in Cumberland',
         'homes2': 'On a slope, water follows every crack downhill. We fill cracks from top to bottom and patch washed-out edges first, so runoff stays on '
                   'top of the asphalt instead of under it.',
         'seal_list': [('Sloped driveways', 'cracks filled top to bottom before sealing'),
                       ('Washed-out edges', 'patched where runoff has undercut them'),
                       ('Diamond Hill & Arnold Mills', 'hillside and rural driveways'),
                       ('Valley Falls lots', 'commercial sealcoating and striping')],
         'snow_h2': 'Snow Plowing & Salting for Sloped Cumberland Driveways',
         'winter2': 'On a hill, the bottom of the driveway is where cars lose grip, so we pay extra attention to clearing and salting the stretch where it '
                    'meets the road.',
         'notes_h': 'Good to know in Cumberland',
         'notes': ['<b>Slopes:</b> salting is strongly recommended with plowing',
                   '<b>Runoff:</b> washed-out edges get patched before sealing',
                   '<b>Nearby:</b> just across the line from North Attleborough'],
         'faqs': [('Do you plow steep driveways in Cumberland?',
                   'Yes. We plow sloped driveways and pair them with salting or ice melt, especially near the bottom where the driveway meets the road.'),
                  ('Why do Cumberland hillside driveways crack along the edges?',
                   'Runoff from the slope washes under the edges and into cracks, then freezes and widens them. Patching the edges and filling cracks before '
                   'sealcoating keeps that water out of the base.'),
                  ('Do you serve Diamond Hill, Valley Falls and Arnold Mills?',
                   'Yes. We cover Cumberland along Route 114 and Route 120, including Diamond Hill, Valley Falls, Cumberland Hill and Arnold Mills.'),
                  ('Do you plow commercial lots in Cumberland?',
                   'Yes. We plow, salt and clear entrances for Cumberland businesses, on seasonal contracts or per-push pricing.')]},
}
for _t in TOWNS:
    _t.update(TOWN_EXTRA[_t['slug']])

BY_SLUG = {t["slug"]: t for t in TOWNS}

def esc(s): return html.escape(s, quote=True)
def place(t): return f'{t["name"]}, {t["st"]}'

LOGO_SVG = '<svg viewBox="0 0 64 64" aria-hidden="true"><g fill="none" stroke="#7cc6ff" stroke-width="5" stroke-linecap="round"><circle cx="32" cy="12" r="5"/><path d="M32 17v35M20 27h24M12 37c2 10 10 16 20 16s18-6 20-16"/><path d="M8 40l4-4 4 4M48 40l4-4 4 4"/></g></svg>'

def head(title, desc, url, extra_schema):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<!-- Google Analytics (G-Z7694HGKLV) + Google Tag Manager (GTM-MG8ZN7DN) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-Z7694HGKLV"></script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-MG8ZN7DN"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-Z7694HGKLV');
</script>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#0d1b2a">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Anchor Sealcoating">
<meta property="og:image" content="{SITE}/images/anchor-sealcoating-attleboro-ma.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="512x512" href="/images/anchor-sealcoating-logo.png">
<link rel="apple-touch-icon" href="/images/anchor-sealcoating-logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@400;500;600&display=swap" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@400;500;600&display=swap"></noscript>
<link rel="stylesheet" href="/css/site.css">
{extra_schema}
</head>
<body>
<header>
  <nav class="wrap nav" aria-label="Main">
    <a href="/" class="brand" aria-label="Anchor Sealcoating home">
      {LOGO_SVG}
      <span class="brand-name">Anchor<small>Sealcoating</small><em class="brand-town">Attleboro, MA</em></span>
    </a>
    <button class="menu-toggle" aria-label="Open menu" aria-expanded="false">☰</button>
    <ul id="menu">
      <li><a href="/snow-removal/">Snow Removal</a></li>
      <li><a href="/commercial-snow-removal/">Commercial</a></li>
      <li><a href="/sealcoating/">Asphalt</a></li>
      <li><a href="/areas/">Areas</a></li>
      <li><a href="/#faq">FAQ</a></li>
      <li><a href="#contact">Contact</a></li>
      <li><a href="tel:{PHONE_TEL}" class="btn btn-primary">☎ {PHONE_DISPLAY}</a></li>
    </ul>
  </nav>
</header>
'''

def footer():
    links = " · ".join(f'<a href="/areas/{t["slug"]}/">{esc(t["name"])}</a>' for t in TOWNS)
    return f'''
<a href="tel:{PHONE_TEL}" class="call-bar" aria-label="Call Anchor Sealcoating">☎ Call Now: {PHONE_DISPLAY}</a>

<footer>
  <div class="wrap">
    <span>© <span id="year"></span> Anchor Sealcoating · Attleboro, MA · <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span>
    <span><b class="trust-foot">✓ Fully Insured &amp; Licensed</b> · <a href="/sealcoating/">Sealcoating</a> · Crack Filling · Patching · Line Striping · <a href="/snow-removal/">24/7 Snow Removal</a> · <a href="/commercial-snow-removal/">Commercial Snow Removal</a></span>
    <nav class="footer-towns" aria-label="Towns we serve">{links}</nav>
  </div>
</footer>

<script>
  document.getElementById("year").textContent = new Date().getFullYear();
  const toggle = document.querySelector(".menu-toggle");
  const menu = document.getElementById("menu");
  toggle.addEventListener("click", () => {{
    const open = menu.classList.toggle("open");
    toggle.setAttribute("aria-expanded", open);
  }});
  menu.querySelectorAll("a").forEach(a => a.addEventListener("click", () => menu.classList.remove("open")));
  // Count taps on the phone number (shows up in Google Tag Manager / Analytics as "phone_call_click")
  document.addEventListener("click", e => {{
    const a = e.target.closest('a[href^="tel:"]');
    if (!a) return;
    const data = {{ link_url: a.getAttribute("href"), link_text: a.textContent.trim().slice(0, 60), page_path: location.pathname }};
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push(Object.assign({{ event: "phone_call_click" }}, data));
    if (typeof gtag === "function") gtag("event", "phone_call_click", data);
  }});
</script>
</body>
</html>
'''

def faqs(t):
    return t["faqs"]

def town_page(t):
    n, p = t["name"], place(t)
    url = f"{SITE}/areas/{t['slug']}/"
    title = t["title"]
    desc = t["desc"]
    fq = faqs(t)
    schema = [
        {"@context": "https://schema.org", "@type": "Service",
         "name": f"Sealcoating and Snow Plowing in {p}",
         "serviceType": ["Asphalt Sealcoating", "Crack Filling", "Line Striping", "Snow Plowing", "Snow Removal", "Snow Management", "Salting", "Ice Control"],
         "provider": {"@type": "HomeAndConstructionBusiness", "@id": f"{SITE}/#business", "name": "Anchor Sealcoating", "telephone": "+1-508-685-5658", "url": f"{SITE}/"},
         "areaServed": {"@type": "City", "name": p, "containedInPlace": {"@type": "AdministrativeArea", "name": f"{t['county']}, {t['st']}"}},
         "url": url},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Areas", "item": f"{SITE}/areas/"},
            {"@type": "ListItem", "position": 3, "name": p, "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in fq]},
    ]
    schema_html = "\n".join(f'<script type="application/ld+json">\n{json.dumps(s, indent=1)}\n</script>' for s in schema)
    nearby = "".join(f'<li><a href="/areas/{s}/">{esc(place(BY_SLUG[s]))}</a></li>' for s in t["nearby"])
    faq_html = "\n".join(f'        <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in fq)
    seal_li = "\n".join(f'          <li><b>{esc(b)}</b>: {esc(r)}</li>' for b, r in t["seal_list"])
    notes_li = "\n".join(f'          <li>{x}</li>' for x in t["notes"])  # notes contain trusted <b> markup
    return head(title, desc, url, schema_html) + f'''
<main id="top">
  <section class="hero page-hero">
    <div class="wrap">
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/areas/">Areas</a> › <span>{esc(p)}</span></nav>
        <span class="eyebrow">{esc(t["county"])} · Homes &amp; Businesses</span>
        <h1>Sealcoating &amp; Snow Plowing <span>in {esc(p)}</span></h1>
        <p class="lead">{esc(t["intro"])}</p>
        <div class="hero-ctas">
          <a href="tel:{PHONE_TEL}" class="btn btn-primary">☎ Call for a Free Estimate</a>
          <a href="#sealcoating" class="btn btn-ghost">Sealcoating</a>
          <a href="#snow-plowing" class="btn btn-ghost">Snow Plowing</a>
        </div>
        <div class="hero-badges">
          <div><b>✓</b> Fully Insured &amp; Licensed</div>
          <div><b>✓</b> 24/7 Storm Response</div>
          <div><b>✓</b> Free Estimates</div>
        </div>
      </div>
    </div>
  </section>

  <section id="sealcoating">
    <div class="wrap two-col">
      <div>
        <span class="eyebrow">Spring – Fall</span>
        <h2>{esc(t["seal_h2"])}</h2>
        <p class="body-text">{esc(t["homes"])}</p>
        <p class="body-text">{esc(t["homes2"])}</p>
        <p class="body-text"><a href="/sealcoating/#process">See our sealcoating process and before-and-after photos →</a></p>
      </div>
      <div class="town-card">
        <h3>What we do most in {esc(n)}</h3>
        <ul class="check-list">
{seal_li}
        </ul>
      </div>
    </div>
  </section>

  <section id="snow-plowing" class="snow">
    <div class="wrap two-col">
      <div>
        <span class="badge-247">24/7 Storm Response</span>
        <h2>{esc(t["snow_h2"])}</h2>
        <p class="body-text light">{esc(t["winter"])}</p>
        <p class="body-text light">{esc(t["winter2"])}</p>
        <p class="body-text light"><a href="/snow-removal/" style="color:#7cc6ff">Seasonal plans, one-time service and how our storm service works →</a></p>
        <p class="body-text light"><a href="/commercial-snow-removal/" style="color:#7cc6ff">Commercial snow removal and parking lot plowing in {esc(n)} →</a></p>
      </div>
      <div class="snow-grid one">
        <article class="snow-card"><div class="body">
          <h3>{esc(t["notes_h"])}</h3>
          <ul>
{notes_li}
          </ul>
        </div></article>
      </div>
    </div>
  </section>

  <section>
    <div class="wrap two-col">
      <div>
        <span class="eyebrow">FAQ</span>
        <h2>{esc(n)} Sealcoating &amp; Plowing Questions</h2>
{faq_html}
      </div>
      <div>
        <span class="eyebrow">Nearby</span>
        <h2>We also serve</h2>
        <ul class="areas town-links">{nearby}</ul>
        <p class="body-text" style="margin-top:1.2rem"><a href="/areas/">See every town we serve →</a></p>
      </div>
    </div>
  </section>

  <section id="contact" class="quote single">
    <div class="wrap">
      <div>
        <span class="eyebrow">Free Estimate</span>
        <h2>Call for a free estimate in {esc(n)}</h2>
        <p style="opacity:.85;font-size:1.1rem">One quick call gets you a straight answer and a price for sealcoating or snow plowing at your {esc(n)} property.</p>
        <a href="tel:{PHONE_TEL}" class="call-big" aria-label="Call Anchor Sealcoating at 508-685-5658">
          <span class="ic">☎</span>
          <span><small>Tap to call</small>{PHONE_DISPLAY}</span>
        </a>
        <p class="trust-line">✓ Fully insured &amp; licensed &nbsp;·&nbsp; ✓ Free estimates</p>
        <p class="est-link">Prefer not to call? <a href="/estimate/">Request a free estimate online →</a></p>
      </div>
    </div>
  </section>
</main>
''' + footer()

def areas_index():
    url = f"{SITE}/areas/"
    title = "Areas We Serve | Sealcoating & Snow Plowing | Anchor"
    desc = "Anchor Sealcoating serves Attleboro, North Attleborough, Seekonk, Rehoboth, Norton, Mansfield, Plainville, Foxborough, Wrentham, Taunton, Pawtucket and Cumberland."
    groups = {}
    for t in TOWNS: groups.setdefault(f'{t["county"]}, {t["st"]}', []).append(t)
    cards = ""
    for g, ts in groups.items():
        items = "".join(f'''
          <a class="area-card" href="/areas/{t["slug"]}/"><b>{esc(place(t))}</b><span>Sealcoating &amp; snow plowing</span></a>''' for t in ts)
        cards += f'''
      <h2 class="group-title">{esc(g)}</h2>
      <div class="area-grid">{items}
      </div>'''
    schema = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": "Areas", "item": url}]}
    return head(title, desc, url, f'<script type="application/ld+json">\n{json.dumps(schema, indent=1)}\n</script>') + f'''
<main id="top">
  <section class="hero page-hero">
    <div class="wrap">
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <span>Areas</span></nav>
        <span class="eyebrow">Massachusetts &amp; Rhode Island</span>
        <h1>Towns We Serve <span>Across New England</span></h1>
        <p class="lead">Sealcoating from spring through fall and 24/7 snow plowing all winter, for homes and businesses in these towns and the communities between them. Don't see yours? Call. We probably cover it.</p>
        <div class="hero-ctas"><a href="tel:{PHONE_TEL}" class="btn btn-primary">☎ Call {PHONE_DISPLAY}</a></div>
        <div class="hero-badges"><div><b>✓</b> Fully Insured &amp; Licensed</div><div><b>✓</b> 24/7 Storm Response</div><div><b>✓</b> Free Estimates</div></div>
      </div>
    </div>
  </section>
  <section>
    <div class="wrap">{cards}
    </div>
  </section>''' + call_section("Call for snow removal or a free estimate", "One quick call gets you on our plow route or gets you a price, wherever you are in our service area.") + '''
</main>
''' + footer()


# ---------- Service pages (/snow-removal/ and /sealcoating/) ----------
def town_link_list():
    return "".join(f'<li><a href="/areas/{t["slug"]}/">{esc(place(t))}</a></li>' for t in TOWNS)

def faq_block(items):
    html_items = "\n".join(f'        <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in items)
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return html_items, schema

def service_schema(name, types, url, crumb):
    return [
        {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": types,
         "provider": {"@type": "HomeAndConstructionBusiness", "@id": f"{SITE}/#business", "name": "Anchor Sealcoating", "telephone": "+1-508-685-5658", "url": f"{SITE}/"},
         "areaServed": [{"@type": "City", "name": place(t)} for t in TOWNS], "url": url},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]},
    ]

def schema_tags(items):
    return "\n".join(f'<script type="application/ld+json">\n{json.dumps(x, indent=1)}\n</script>' for x in items)

def tiles(items):
    return "".join(f'\n        <article class="service"><h3>{esc(h)}</h3><p>{esc(b)}</p></article>' for h, b in items)

def steps(items):
    return "".join(f'<div class="step"><h3>{esc(h)}</h3><p>{esc(b)}</p></div>' for h, b in items)

def call_section(heading, text):
    return (
        '\n  <section id="contact" class="quote single">\n    <div class="wrap">\n      <div>\n'
        '        <span class="eyebrow">Free Estimate</span>\n'
        f'        <h2>{esc(heading)}</h2>\n'
        f'        <p style="opacity:.85;font-size:1.1rem">{esc(text)}</p>\n'
        f'        <a href="tel:{PHONE_TEL}" class="call-big" aria-label="Call Anchor Sealcoating at 508-685-5658">\n'
        '          <span class="ic">☎</span>\n'
        f'          <span><small>Tap to call</small>{PHONE_DISPLAY}</span>\n'
        '        </a>\n'
        '        <p class="trust-line">✓ Fully insured &amp; licensed &nbsp;·&nbsp; ✓ Free estimates</p>\n'
        '        <p class="est-link">Prefer not to call? <a href="/estimate/">Request a free estimate online →</a></p>\n'
        '      </div>\n    </div>\n  </section>')

def page_hero(crumb, eyebrow, h1a, h1b, lead, buttons):
    btns = "".join(f'\n          <a href="{h}" class="btn btn-ghost">{esc(l)}</a>' for l, h in buttons)
    return (
        '\n  <section class="hero page-hero">\n    <div class="wrap">\n      <div>\n'
        f'        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <span>{esc(crumb)}</span></nav>\n'
        f'        <span class="eyebrow">{esc(eyebrow)}</span>\n'
        f'        <h1>{esc(h1a)} <span>{esc(h1b)}</span></h1>\n'
        f'        <p class="lead">{esc(lead)}</p>\n'
        '        <div class="hero-ctas">\n'
        f'          <a href="tel:{PHONE_TEL}" class="btn btn-primary">☎ Call {PHONE_DISPLAY}</a>{btns}\n'
        '        </div>\n'
        '        <div class="hero-badges">\n'
        '          <div><b>✓</b> Fully Insured &amp; Licensed</div>\n'
        '          <div><b>✓</b> 24/7 Storm Response</div>\n'
        '          <div><b>✓</b> Free Estimates</div>\n'
        '        </div>\n'
        '      </div>\n    </div>\n  </section>')

def towns_section(title):
    return (
        '\n  <section>\n    <div class="wrap">\n'
        '      <span class="eyebrow">Service Area</span>\n'
        f'      <h2>{esc(title)}</h2>\n'
        f'      <ul class="areas town-links">{town_link_list()}</ul>\n'
        f'      <p class="body-text" style="margin-top:1.2rem">Don\'t see your town? Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>. We probably cover it.</p>\n'
        '    </div>\n  </section>')

def asphalt_page():
    url = f"{SITE}/sealcoating/"
    title = "Sealcoating, Crack Filling & Line Striping | Anchor"
    desc = f"Driveway and parking lot sealcoating, hot-pour crack filling, patching and line striping in Attleboro and surrounding towns. Free estimates: {PHONE_DISPLAY}."
    faq_items = [
        ("How often should I sealcoat my driveway?",
         "With Massachusetts freeze-thaw cycles, most driveways do best with a fresh coat every 2 to 3 years. Busy commercial lots may need it more often."),
        ("When is sealcoating season?",
         "Sealer needs warm, dry weather to cure, so we sealcoat from late spring through early fall. Booking early gets you the best dates."),
        ("How long before I can drive on it?",
         "You can usually walk on it after a few hours and drive on it after 24 to 48 hours, depending on the weather."),
        ("Do you fill cracks before sealcoating?",
         "Yes. Cracks are cleaned and filled first so water can't get under the sealer and into the base. Sealing over open cracks just hides them for a season."),
        ("How much does sealcoating cost?",
         f"It depends on the size and condition of your driveway or lot and how much crack filling or patching it needs. Call {PHONE_DISPLAY} for a free, no-obligation estimate."),
    ]
    faq_html, faq_schema = faq_block(faq_items)
    schema = schema_tags(service_schema("Asphalt Sealcoating & Repair",
        ["Asphalt Sealcoating", "Crack Filling", "Asphalt Patching", "Line Striping"], url, "Sealcoating") + [faq_schema])
    services = tiles([
        ("Sealcoating", "A commercial-grade sealer applied in even coats that blocks sun, water, salt and oil and restores a deep black finish."),
        ("Crack Filling", "Hot-pour rubberized filler keeps water out of the base so small cracks don't spread into potholes."),
        ("Patching & Repair", "Potholes and broken sections cut out and patched so the surface is safe and smooth again."),
        ("Line Striping", "Crisp parking stalls, handicap spaces, arrows and curb markings for commercial lots."),
    ])
    how = steps([
        ("Free Estimate", "We look at your pavement, measure it and give you a clear price with no pressure."),
        ("Clean & Prep", "We clean and edge the surface and treat oil and gas stains so the sealer bonds."),
        ("Fill & Repair", "Cracks are filled and damaged spots patched before any sealer goes down."),
        ("Seal & Cure", "Sealer goes on in even coats. Stay off it for about 24 to 48 hours while it cures."),
    ])
    body = page_hero("Sealcoating", "Asphalt Care · Homes & Businesses", "Sealcoating, Crack Filling &", "Line Striping",
        "Protect your driveway or parking lot from sun, water, salt and freeze-thaw damage, and make it look new again, for a fraction of what repaving costs.",
        [("Free estimate online", "/estimate/?service=sealcoating"), ("Our process", "#process")])
    body += f"""

  <section id="services">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">What We Do</span>
        <h2>Asphalt Services</h2>
        <p>Every service it takes to keep asphalt sealed, smooth and looking sharp, for driveways and commercial lots.</p>
      </div>
      <div class="services-grid">{services}
      </div>
    </div>
  </section>

  <section id="before-after" class="compare" aria-label="Before and after sealcoating photos">
    <div class="wrap">
      <div class="pane before"><img src="/images/cracked-asphalt-before-sealcoating.webp" alt="Cracked, faded asphalt pavement before sealcoating" width="820" height="548" loading="lazy" decoding="async"><h3>Before Sealcoating</h3><p>Faded, gray and cracking: open to water and stains.</p></div>
      <div class="pane after"><img src="/images/sealcoated-driveway-after.webp" alt="Freshly sealcoated black asphalt driveway" width="1000" height="691" loading="lazy" decoding="async"><h3>After Sealcoating</h3><p>Deep black and sealed tight against water, salt and sun.</p></div>
    </div>
  </section>

  <section id="process">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">Our Process</span>
        <h2>How We Sealcoat Your Driveway or Lot</h2>
        <p>Good sealcoating is mostly prep. We do it right so the sealer bonds and lasts.</p>
      </div>
      <div class="steps">{how}</div>
    </div>
  </section>

  <section style="padding-top:0">
    <div class="wrap two-col">
      <div>
        <span class="eyebrow">FAQ</span>
        <h2>Sealcoating Questions</h2>
{faq_html}
      </div>
      <div class="town-card">
        <h3>Why sealcoat?</h3>
        <ul class="check-list">
          <li><b>Blocks UV rays</b> that fade and dry out asphalt</li>
          <li><b>Seals out water</b> before it turns into cracks and potholes</li>
          <li><b>Resists</b> gas, oil and road salt</li>
          <li><b>Restores</b> a rich, like-new black finish</li>
          <li><b>Costs far less</b> than repaving down the road</li>
        </ul>
        <p class="body-text" style="margin-top:1rem">In winter, we keep that pavement clear too. <a href="/snow-removal/">See snow removal →</a></p>
      </div>
    </div>
  </section>
"""
    body += towns_section("Sealcoating Across Our Service Area")
    body += call_section("Call for a free sealcoating estimate", "One quick call gets you a straight answer and a price for your driveway or parking lot.")
    return head(title, desc, url, schema) + '\n<main id="top">' + body + "\n</main>\n" + footer()

def snow_page():
    url = f"{SITE}/snow-removal/"
    title = "Snow Plowing & Snow Removal Attleboro, MA | Anchor"
    desc = "24/7 snow plowing, shoveling, salting and ice control for driveways and parking lots in Attleboro and nearby towns. Seasonal plans or one-time service."
    faq_items = [
        ("What's the difference between a seasonal plan and per-storm service?",
         f"A seasonal plan puts your property on our route for the whole winter, so you're cleared automatically every storm without calling. Per-storm (one-time) service is for when you only need help occasionally: call or text {PHONE_DISPLAY} during or after a storm and we schedule you as soon as our route allows."),
        ("How much snow has to fall before you plow?",
         "You decide. When you sign up, we agree on how much snow should be on the ground before we start and whether you want salting or ice control afterward. Then we watch the forecast and come out on that plan, day or night."),
        ("Do you come back during long storms?",
         "Yes. In long or heavy storms we make repeat passes so snow doesn't pile up past what a plow can handle, then a cleanup pass when it ends, followed by salting or ice control if it's part of your plan."),
        ("Do you shovel walkways and steps too?",
         "Yes. Walkway, front-step and stair shoveling is available for homes, and sidewalk and entrance clearing for businesses, along with salting and ice melt so they stay safe as snow melts and refreezes."),
        ("Will my business lot be clear before we open?",
         "That's the goal for every commercial stop. We plan commercial routes around opening times, clear lots, entrances and sidewalks first, and come back to salt and re-check during long storms."),
        ("Can I still sign up after winter has started?",
         f"Often, yes. Seasonal spots are limited and fill up as winter goes on, so call {PHONE_DISPLAY} or sign up online and we'll check whether there's room on the route for your street or lot."),
    ]
    faq_html, faq_schema = faq_block(faq_items)
    schema = schema_tags(service_schema("Snow Plowing & Snow Removal",
        ["Snow Plowing", "Snow Removal", "Snow Management", "Salting", "Ice Control", "Walkway Shoveling"], url, "Snow Removal") + [faq_schema])
    plans = tiles([
        ("Seasonal Snow Management", "Cleared automatically every storm, all winter, on a plan made for your property. Salting and ice control included or added on. Best for most homes and businesses."),
        ("One-Time Storm Service", "Call or text during or after any storm for plowing, shoveling or salting. Scheduled as soon as our route allows, with no commitment for the season."),
        ("Salting & Ice Control", "Salt, sand and ice melt for lots, entrances, walkways and steps, after plowing or on its own when a storm leaves ice instead of snow."),
        ("Shoveling & Walkways", "Hand shoveling and snow blowing for walkways, steps, stairs, sidewalks and building entrances that a truck can't reach."),
    ])
    how = steps([
        ("Walk the Property", "We note curbs, islands, drainage and where snow can be piled, and agree on when service starts."),
        ("Watch the Forecast", "We track every storm ahead of time so trucks and crews are ready before the snow starts."),
        ("Plow & Shovel", "We clear on your plan, day or night, and come back during long storms to keep up."),
        ("Salt & Clean Up", "Cleanup passes, salting and ice control so everything stays safe as it melts and refreezes."),
    ])
    body = page_hero("Snow Removal", "24/7 Storm Response · Homes & Businesses", "Snow Plowing & Snow Removal", "in Attleboro, MA & Nearby Towns",
        "Driveways, parking lots, walkways and entrances cleared day or night, then salted and treated so they stay safe. Seasonal plans that clear you automatically every storm, or one-time service when you need it.",
        [("Sign Up Online", "/#signup"), ("Plans", "#plans")])
    body += f"""

  <section id="residential-commercial" class="snow">
    <div class="wrap">
      <div class="section-head">
        <span class="badge-247">Residential &amp; Commercial</span>
        <h2>Snow Removal for Homes and Businesses</h2>
        <p>A home needs a clear driveway and safe steps before work. A business needs an open lot before the first customer. We plan each route around both.</p>
      </div>
      <div class="snow-grid">
        <article class="snow-card">
          <img src="/images/residential-driveway-snow-plowing-attleboro-ma.webp" alt="Plow truck pushing snow during driveway snow removal" width="1000" height="600" loading="lazy" decoding="async">
          <div class="body">
          <h3>Residential Snow Plowing</h3>
          <p class="sub">Driveways · Walkways · Steps · Mailbox access</p>
          <ul>
            <li>Driveway plowing at any hour, nights and weekends included</li>
            <li>Walkway, front-step and stair shoveling</li>
            <li>Salt and ice melt where you need traction</li>
            <li>Cleared automatically on a seasonal plan, or call for one storm</li>
          </ul>
          </div>
        </article>
        <article class="snow-card">
          <img src="/images/commercial-snow-plowing-attleboro-ma.webp" alt="Pickup truck with a red plow clearing snow outside a commercial building" width="1000" height="600" loading="lazy" decoding="async">
          <div class="body">
          <h3>Commercial Snow Removal</h3>
          <p class="sub">Parking lots · Entrances · Sidewalks · Access roads</p>
          <ul>
            <li>Parking lot and access-road plowing, timed around your opening</li>
            <li>Sidewalk and entrance shoveling and snow blowing</li>
            <li>Salting and sanding for lots, entrances and walkways</li>
            <li>Repeat passes and ice control through long storms</li>
            <li>Seasonal snow management contracts or per-push pricing</li>
          </ul>
          <p class="more-link" style="margin-top:.8rem"><a href="/commercial-snow-removal/">More on commercial snow removal →</a></p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section id="process">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">How It Works</span>
        <h2>From the First Flake to the Last Refreeze</h2>
        <p>A plan made before the storm means no frantic 3 AM phone calls. You wake up to a cleared driveway or an open lot.</p>
      </div>
      <div class="steps">{how}</div>
    </div>
  </section>

  <section id="plans" style="padding-top:0">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">Plans</span>
        <h2>Seasonal Snow Management or One-Time Plowing</h2>
        <p>Choose what fits. Seasonal customers are on our route automatically; one-time customers can call or text any time.</p>
      </div>
      <div class="services-grid">{plans}
      </div>
      <p class="body-text" style="margin-top:1.4rem;text-align:center"><a href="/#signup">Reserve your spot online in about a minute →</a> or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
    </div>
  </section>

  <section>
    <div class="wrap two-col">
      <div>
        <span class="eyebrow">FAQ</span>
        <h2>Snow Plowing Questions</h2>
{faq_html}
      </div>
      <div class="town-card">
        <h3>Why sign up before the storm?</h3>
        <ul class="check-list">
          <li><b>Guaranteed spot</b> on our route, so you're not calling around mid-storm</li>
          <li><b>We know your property</b> before snow hides the curbs and edges</li>
          <li><b>Cleared automatically</b>, nights and weekends included</li>
          <li><b>Upfront pricing</b>, with no surprise add-ons</li>
        </ul>
        <p class="body-text" style="margin-top:1rem">When the snow melts, we protect the pavement too. <a href="/sealcoating/">See sealcoating →</a></p>
      </div>
    </div>
  </section>
"""
    body += towns_section("Snow Plowing Across Our Service Area")
    body += call_section("Call 24/7 for snow removal", "Call to reserve a seasonal spot on our plow route, or call or text during a storm for one-time plowing, shoveling or salting.")
    return head(title, desc, url, schema) + '\n<main id="top">' + body + "\n</main>\n" + footer()

def commercial_snow_page():
    url = f"{SITE}/commercial-snow-removal/"
    title = "Commercial Snow Removal & Parking Lot Plowing | Attleboro, MA"
    desc = f"24/7 commercial snow removal for parking lots, entrances and sidewalks in Attleboro, MA and nearby towns. Plowing, salting, seasonal contracts or per-push pricing. Call {PHONE_DISPLAY}."
    faq_items = [
        ("How is commercial snow removal priced?",
         "We offer seasonal snow management contracts with a set price for the winter, or per-push / per-event pricing where you pay for each plowing visit. Salting and sidewalk clearing can be included or priced separately. After we walk your lot, you get a written quote with each item listed."),
        ("Will my lot be clear before we open?",
         "That's the goal for every commercial stop. We build commercial routes around opening times, clear lots, entrances and sidewalks first, and come back to salt and re-check during long or overnight storms."),
        ("When do you start plowing a commercial lot?",
         "We agree on a trigger depth before the season, often 1 to 2 inches for busy lots, along with when salting happens. Then we watch the forecast and come out on that plan, day or night, weekends and holidays included."),
        ("Do you salt and treat ice on parking lots?",
         "Yes. Salting and sanding for lots, entrances and walkways is part of commercial snow management, after plowing or on its own when a storm leaves ice instead of snow."),
        ("Can you send a certificate of insurance?",
         f"Yes. We're fully insured and licensed and can send a certificate of insurance to you or your property manager on request. Call {PHONE_DISPLAY}."),
        ("What towns do you cover for commercial plowing?",
         "Attleboro, North Attleborough, Seekonk, Rehoboth, Norton, Mansfield, Plainville, Foxborough, Wrentham and Taunton in Massachusetts, plus Pawtucket and Cumberland, RI."),
    ]
    faq_html, faq_schema = faq_block(faq_items)
    schema = schema_tags(service_schema("Commercial Snow Removal",
        ["Commercial Snow Removal", "Commercial Snow Plowing", "Parking Lot Snow Plowing", "Snow Management", "Salting", "Sidewalk Snow Clearing"],
        url, "Commercial Snow Removal") + [faq_schema])
    services = tiles([
        ("Parking Lot Plowing", "Lots, drive lanes and access roads plowed with the right equipment for the size of the lot, timed so you're open on schedule."),
        ("Salting & Sanding", "Salt and sand on lots, entrances and walkways after every plow, or on its own for ice storms and refreezes."),
        ("Sidewalks & Entrances", "Shoveling and snow blowing for sidewalks, entrances, steps and ramps that a truck can't reach."),
        ("Storm Monitoring & Repeat Passes", "We track every storm ahead of time and make repeat passes through long storms, then a cleanup pass when it ends."),
    ])
    plans = tiles([
        ("Seasonal Contract", "One set price for the winter. Your lot is on our route and cleared automatically every storm, with a plan for salting built in."),
        ("Per-Push / Per-Event", "Pay for each plowing visit at an agreed rate. You're still on our route and serviced every time the trigger depth is hit."),
        ("Salting Only", "Already have a plow contractor, or just need ice control? We can handle salting and sanding on its own."),
    ])
    how = steps([
        ("Site Walk", "We walk your lot to note curbs, islands, drains, entrances and where snow can be stacked."),
        ("Written Plan & Quote", "Trigger depth, service times, salting and pricing, all in writing before the season."),
        ("Storm Service", "We plow, shovel and salt on your plan, day or night, and keep up through long storms."),
        ("Cleanup & Re-check", "Cleanup passes and salting as it melts and refreezes so the lot stays safe."),
    ])
    body = page_hero("Commercial Snow Removal", "24/7 Storm Response · Commercial Lots", "Commercial Snow Removal", "in Attleboro, MA & Nearby Towns",
        "Parking lot plowing, salting and sidewalk clearing for businesses, timed around your hours so customers and employees can get in safely. Seasonal contracts or per-push pricing, with a written plan before the first storm.",
        [("Request a Quote Online", "/estimate/?service=snow"), ("Pricing options", "#plans")])
    body += f"""

  <section id="services">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">24/7 During Storms</span>
        <h2>Commercial Snow Plowing &amp; Ice Management</h2>
        <p>An open lot before the first customer arrives, safe entrances, and someone keeping up with the storm so you don't have to.</p>
      </div>
      <div class="two-col" style="align-items:center;margin-bottom:2rem">
        <img src="/images/commercial-snow-plowing-attleboro-ma.webp" alt="Plow truck clearing a commercial parking lot during a snowstorm in Attleboro, MA" width="1000" height="600" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px">
        <ul class="check-list">
          <li><b>Plowed before opening</b>, with routes planned around business hours</li>
          <li><b>Repeat passes</b> during long and overnight storms</li>
          <li><b>Salting and sanding</b> for lots, entrances and walkways</li>
          <li><b>Written plan</b> with trigger depth, service times and pricing</li>
          <li><b>Certificate of insurance</b> available on request</li>
        </ul>
      </div>
      <div class="services-grid">{services}
      </div>
    </div>
  </section>

  <section id="plans">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">Pricing Options</span>
        <h2>Seasonal Contracts or Per-Push Pricing</h2>
        <p>Pick what fits your budget. Either way you get a written quote after we see the lot.</p>
      </div>
      <div class="services-grid">{plans}
      </div>
      <p class="body-text" style="margin-top:1.4rem;text-align:center"><a href="/estimate/?service=snow">Request a commercial snow quote online →</a> or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
    </div>
  </section>

  <section id="process" style="padding-top:0">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">How It Works</span>
        <h2>Set Up Before the Storm</h2>
        <p>The best time to plan commercial snow removal is before snow hides the curbs. Here's how we get a lot ready for winter.</p>
      </div>
      <div class="steps">{how}</div>
    </div>
  </section>

  <section>
    <div class="wrap two-col">
      <div>
        <span class="eyebrow">FAQ</span>
        <h2>Commercial Snow Removal Questions</h2>
{faq_html}
      </div>
      <div class="town-card">
        <h3>Also for your lot</h3>
        <ul class="check-list">
          <li><b>Spring sealcoating</b> to protect the lot after a winter of salt and plows</li>
          <li><b>Crack filling and patching</b> for freeze-thaw damage</li>
          <li><b>Line striping</b> for stalls, arrows and handicap spaces</li>
        </ul>
        <p class="body-text" style="margin-top:1rem"><a href="/sealcoating/">See asphalt services →</a><br>Need a driveway plowed instead? <a href="/snow-removal/">See residential snow removal →</a></p>
      </div>
    </div>
  </section>
"""
    body += towns_section("Commercial Snow Removal Across Our Service Area")
    body += call_section("Call 24/7 for commercial snow removal", "Call to set up a site walk and written quote for your lot, or call during a storm for one-time plowing or salting.")
    return head(title, desc, url, schema) + '\n<main id="top">' + body + "\n</main>\n" + footer()

ESTIMATE_JS = r'''
<script>
  // ===== Free estimate request form (sends to Web3Forms -> alex@anchoryourproperty.com) =====
  (function () {
    const WEB3FORMS_KEY = "476df239-a9a7-42c1-b3c2-2ba86d776dfb";
    const form = document.getElementById("estimate-form");
    if (!form) return;
    const sizeSel = form.querySelector("#es-size");
    const fields = form.querySelector(".es-fields");
    // Pre-select a service from the link, e.g. /estimate/?service=snow
    const pre = new URLSearchParams(location.search).get("service");
    const preMap = { sealcoating: "Sealcoating", cracks: "Crack filling", patching: "Patching & repair", striping: "Line striping", snow: "Snow plowing" };
    if (pre && preMap[pre]) { const box = form.querySelector(`input[name="services"][value="${preMap[pre]}"]`); if (box) box.checked = true; }

    function err(key, on) { const e = form.querySelector(`.su-err[data-for="${key}"]`); if (e) e.classList.toggle("show", on); }
    function need(el) { const ok = el.value.trim() !== ""; el.classList.toggle("invalid", !ok); return ok; }
    function syncSizes() {
      const type = (form.querySelector('input[name="property_type"]:checked') || {}).value;
      sizeSel.querySelectorAll("optgroup").forEach(g => { g.hidden = !!type && g.dataset.type !== type; g.disabled = g.hidden; });
      const opt = sizeSel.selectedOptions[0];
      if (opt && opt.parentElement.tagName === "OPTGROUP" && opt.parentElement.disabled) sizeSel.value = "";
    }
    form.querySelectorAll('input[name="property_type"]').forEach(r => r.addEventListener("change", syncSizes));
    function clearErr(e) { if (e.target.classList) e.target.classList.remove("invalid"); form.querySelectorAll(".su-err.show").forEach(x => x.classList.remove("show")); }
    form.addEventListener("input", clearErr);
    form.addEventListener("change", clearErr);

    function valid() {
      const services = form.querySelectorAll('input[name="services"]:checked').length > 0; err("services", !services);
      const type = !!form.querySelector('input[name="property_type"]:checked'); err("property_type", !type);
      const place = [form.address, form.town].map(need).every(Boolean);
      const nameOk = need(form.name);
      const phoneOk = form.phone.value.replace(/\D/g, "").length >= 10; form.phone.classList.toggle("invalid", !phoneOk);
      const emailOk = !form.email.value || /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(form.email.value); form.email.classList.toggle("invalid", !emailOk);
      const contact = place && nameOk && phoneOk && emailOk; err("contact", !contact);
      const ok = services && type && contact;
      if (!ok) { const bad = form.querySelector(".su-err.show"); if (bad) bad.scrollIntoView({ behavior: "smooth", block: "center" }); }
      return ok;
    }

    form.addEventListener("submit", async e => {
      e.preventDefault();
      if (!valid()) return;
      if (form.botcheck.checked) return;
      const btn = form.querySelector(".su-submit");
      btn.disabled = true; btn.textContent = "Sending…";
      const services = [...form.querySelectorAll('input[name="services"]:checked')].map(x => x.value).join(", ");
      const payload = {
        access_key: WEB3FORMS_KEY,
        subject: `New estimate request: ${services} – ${form.name.value} (${form.town.value})`,
        from_name: "Anchor Sealcoating website",
        "Services": services,
        "Property type": form.property_type.value,
        "Address": form.address.value,
        "Town": form.town.value,
        "Size": form.size.value || "(not given)",
        "Name": form.name.value,
        "Phone": form.phone.value,
        "Email": form.email.value || "(not given)",
        "Best time to call": form.call_time.value,
        "Notes": form.notes.value || "(none)",
        "Page": location.href
      };
      if (form.email.value) payload.replyto = form.email.value;
      let ok = false;
      try {
        const r = await fetch("https://api.web3forms.com/submit", {
          method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(payload)
        });
        const j = await r.json().catch(() => ({}));
        ok = r.ok && j.success !== false;
      } catch (_) { ok = false; }
      fields.hidden = true;
      form.querySelector(ok ? ".su-done" : ".su-fail").hidden = false;
      form.scrollIntoView({ behavior: "smooth", block: "start" });
      const data = { services: services, property_type: form.property_type.value, town: form.town.value, page_path: location.pathname };
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push(Object.assign({ event: ok ? "estimate_request_submit" : "estimate_request_error" }, data));
      if (typeof gtag === "function") gtag("event", ok ? "estimate_request_submit" : "estimate_request_error", data);
    });
  })();
</script>
'''

def estimate_page():
    url = f"{SITE}/estimate/"
    title = "Free Sealcoating & Snow Plowing Estimate | Anchor"
    desc = f"Request a free estimate for sealcoating, crack filling, patching, line striping or snow plowing in Attleboro and nearby towns. Or call {PHONE_DISPLAY}."
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": "Free Estimate", "item": url}]}
    schema = schema_tags([crumbs])
    towns = "".join(f"<option>{esc(t['name'] + (', RI' if t['st'] == 'RI' else ''))}</option>" for t in TOWNS) + "<option>Other nearby town</option>"
    svc = ["Sealcoating", "Crack filling", "Patching & repair", "Line striping", "Snow plowing", "Not sure yet"]
    svc_html = "".join(f'\n                <label><input type="checkbox" name="services" value="{esc(s)}"> {esc(s)}</label>' for s in svc)
    body = page_hero("Free Estimate", "Free · No Obligation", "Get a Free", "Estimate",
        "Tell us about your driveway or parking lot and we'll call you with a price. It takes about a minute, and there's no obligation.",
        [])
    body += f"""

  <section class="signup" id="contact">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">Request an Estimate</span>
        <h2>Tell Us About Your Property</h2>
        <p>Fill this out and we'll call you, usually within one business day. In a hurry? Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
      </div>

      <form id="estimate-form" class="signup-card" novalidate>
        <div class="es-fields">
          <fieldset class="su-step">
            <legend>What do you need?</legend>
            <div class="su-checks es-services">{svc_html}
            </div>
            <p class="su-err" data-for="services">Choose at least one service.</p>
          </fieldset>

          <fieldset class="su-step">
            <legend>What kind of property?</legend>
            <div class="su-choices">
              <label class="su-choice"><input type="radio" name="property_type" value="Home driveway" required><span class="su-ic" aria-hidden="true">🏠</span><b>Home driveway</b><small>Driveways and walkways</small></label>
              <label class="su-choice"><input type="radio" name="property_type" value="Business parking lot"><span class="su-ic" aria-hidden="true">🏢</span><b>Business parking lot</b><small>Commercial lots and entrances</small></label>
            </div>
            <p class="su-err" data-for="property_type">Choose one.</p>
          </fieldset>

          <fieldset class="su-step">
            <legend>Where and how big?</legend>
            <div class="su-grid">
              <div class="full"><label for="es-address">Street address</label><input id="es-address" name="address" autocomplete="street-address" required placeholder="123 Main St"></div>
              <div><label for="es-town">Town</label>
                <select id="es-town" name="town" required>
                  <option value="">Choose your town</option>{towns}
                </select>
              </div>
              <div><label for="es-size">Approximate size (optional)</label>
                <select id="es-size" name="size">
                  <option value="">Not sure</option>
                  <optgroup label="Home driveway" data-type="Home driveway">
                    <option>1-car driveway</option><option>2-car driveway</option><option>3+ car or long driveway</option>
                  </optgroup>
                  <optgroup label="Business parking lot" data-type="Business parking lot">
                    <option>Small lot (under 20 spaces)</option><option>Medium lot (20–75 spaces)</option><option>Large lot (75+ spaces)</option>
                  </optgroup>
                </select>
              </div>
            </div>
          </fieldset>

          <fieldset class="su-step">
            <legend>How do we reach you?</legend>
            <div class="su-grid">
              <div><label for="es-name">Name</label><input id="es-name" name="name" autocomplete="name" required></div>
              <div><label for="es-phone">Phone</label><input id="es-phone" name="phone" type="tel" autocomplete="tel" required placeholder="(508) 555-0123"></div>
              <div><label for="es-email">Email (optional)</label><input id="es-email" name="email" type="email" autocomplete="email"></div>
              <div><label for="es-time">Best time to call</label>
                <select id="es-time" name="call_time"><option>Anytime</option><option>Morning</option><option>Afternoon</option><option>Evening</option></select>
              </div>
              <div class="full"><label for="es-notes">Anything else? (optional)</label><textarea id="es-notes" name="notes" rows="3" placeholder="Cracks, potholes, oil stains, when you'd like it done…"></textarea></div>
            </div>
            <p class="su-err" data-for="contact">Please fill in your address, town, name and a phone number we can call.</p>
          </fieldset>

          <input type="checkbox" name="botcheck" class="su-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
          <div class="su-nav"><span class="su-fine" style="margin:0">We'll only use your info to contact you about your estimate.</span><button type="submit" class="btn btn-primary su-submit">Request My Free Estimate</button></div>
        </div>

        <div class="su-done" hidden>
          <div class="su-check" aria-hidden="true">✓</div>
          <h3>Thanks, we got it!</h3>
          <p>We'll call you soon with your estimate. Need us sooner? Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
        </div>
        <div class="su-fail" hidden>
          <h3>That didn't go through</h3>
          <p>Sorry, something went wrong sending your request. Please call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> and we'll get you a price.</p>
        </div>
      </form>
    </div>
  </section>
"""
    return (head(title, desc, url, schema) + '\n<main id="top">' + body + "\n</main>\n" + footer()).replace("</body>", ESTIMATE_JS + "</body>")


def sitemap():
    urls = [(f"{SITE}/", "1.0", True), (f"{SITE}/snow-removal/", "0.9", False), (f"{SITE}/commercial-snow-removal/", "0.9", False), (f"{SITE}/sealcoating/", "0.9", False), (f"{SITE}/areas/", "0.8", False), (f"{SITE}/estimate/", "0.6", False)] + [(f"{SITE}/areas/{t['slug']}/", "0.7", False) for t in TOWNS]
    imgs = ["sealcoated-driveway-after.webp", "cracked-asphalt-before-sealcoating.webp", "commercial-snow-plowing-attleboro-ma.webp",
            "residential-driveway-snow-plowing-attleboro-ma.webp", "anchor-sealcoating-attleboro-ma.jpg"]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for loc, pri, home in urls:
        out.append(f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{pri}</priority>")
        if home:
            out += [f"    <image:image><image:loc>{SITE}/images/{i}</image:loc></image:image>" for i in imgs]
        out.append("  </url>")
    out.append("</urlset>\n")
    return "\n".join(out)

if __name__ == "__main__":
    os.makedirs("areas", exist_ok=True)
    for t in TOWNS:
        os.makedirs(f"areas/{t['slug']}", exist_ok=True)
        open(f"areas/{t['slug']}/index.html", "w").write(town_page(t))
    open("areas/index.html", "w").write(areas_index())
    for folder, fn in [("sealcoating", asphalt_page), ("snow-removal", snow_page), ("commercial-snow-removal", commercial_snow_page), ("estimate", estimate_page)]:
        os.makedirs(folder, exist_ok=True)
        open(f"{folder}/index.html", "w").write(fn())
    open("sitemap.xml", "w").write(sitemap())
    print(f"Built {len(TOWNS)} town pages, areas/index.html, /sealcoating/, /snow-removal/ and sitemap.xml")
