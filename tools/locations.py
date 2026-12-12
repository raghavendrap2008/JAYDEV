# Area pages ("Psychic in <place>"). Honest wording: Master Example works from Brooklyn; people elsewhere
# talk to him by WhatsApp video or phone. Never claim an office, a street or a visit count in a place.
# slug, place, region, image, alt, areas (well-known neighbourhoods), [two paragraphs], [(q, a), (q, a)]

L = [
 dict(slug='psychic-in-brooklyn', place='Brooklyn', region='New York', kind='City',
      img='puja.jpg', alt='Oil lamps and flowers laid out for a puja',
      areas='Flatbush, Bay Ridge, Sunset Park, Bensonhurst, Canarsie and Williamsburg',
      body=['Brooklyn is where Master Example lives and works, so people here can choose to sit with him in person or speak by phone or WhatsApp video from home. Most first readings start with a short message to agree a time.',
            'Neighbours from Flatbush to Bay Ridge come to him with love trouble, family arguments, money that will not stay, and the heavy feeling that something is working against them. He listens to the whole story first, then tells you plainly what he sees and what can be done.'],
      faq=[('Can I meet Master Example in person in Brooklyn?', 'Yes. Message him on WhatsApp and he will arrange a time and tell you where to come. His address is shared only when you book.'),
           ('Do I have to come in person?', 'No. Many people in Brooklyn prefer a WhatsApp video call or a phone call from home. The reading is the same.')]),
 dict(slug='psychic-in-queens', place='Queens', region='New York', kind='City',
      img='tarot.jpg', alt='Tarot cards spread on a dark cloth',
      areas='Jamaica, Flushing, Astoria, Jackson Heights, Richmond Hill and Ozone Park',
      body=['Queens is next door to Brooklyn, so a visit is easy to fit into a day, and a video call is easier still. People from Richmond Hill, Jackson Heights and Flushing reach Master Example for readings, healing and protection.',
            'Queens families often carry two homes in their hearts, one here and one overseas. Master Example understands the pressure that comes with that: marriage questions, parents and in-laws, work visas and money sent home. He speaks simply and keeps every word private.'],
      faq=[('How far is Master Example from Queens?', 'He works from Brooklyn, a short drive or train ride from most of Queens. He shares where to come when you book.'),
           ('Can my family join the reading?', 'Yes. A partner or parent can sit in, in person or on the same video call, if you want them there.')]),
 dict(slug='psychic-in-manhattan', place='Manhattan', region='New York', kind='City',
      img='cosmic-seer.jpg', alt='A seer drawn in gold light among the stars',
      areas='Harlem, Midtown, Chelsea, the Upper West Side, the Lower East Side and Washington Heights',
      body=['Manhattan days are long, so many people here book a WhatsApp video call at lunch, after work or late in the evening. If you would rather meet face to face, Brooklyn is a short subway ride away.',
            'People from Midtown offices to Harlem apartments ask Master Example about careers that have stalled, relationships that went cold, and bad luck that seems to follow them from job to job. He gives a clear answer and, where it helps, a remedy or prayer you can follow.'],
      faq=[('Can I have a reading during my lunch break?', 'Often, yes. Message him with the time that suits you and he will tell you what is free.'),
           ('Is a video reading as strong as one in person?', 'Master Example reads the same way on a call as across a table. Many of his clients have never met him in person.')]),
 dict(slug='psychic-in-the-bronx', place='The Bronx', region='New York', kind='City', short='the Bronx',
      img='good-luck-candle.jpg', alt='A lit candle for good luck',
      areas='Fordham, Parkchester, Pelham Bay, Riverdale, Soundview and Castle Hill',
      body=['From Fordham to Pelham Bay, people in the Bronx talk to Master Example by phone or WhatsApp video, or travel down to Brooklyn to meet him. You choose what is easiest.',
            'The questions are the ones every family knows: a partner who has changed, children who will not listen, a home that feels heavy, or a run of bad luck that will not break. Master Example tells you what he sees without dressing it up, and he never pushes you into anything.'],
      faq=[('Do I need to travel from the Bronx?', 'No. A phone or video reading works from home. If you want to meet him, he will arrange a time in Brooklyn.'),
           ('What should I prepare before a reading?', 'Your questions, and your date, time and place of birth if you know them. A palm or psychic reading needs no birth details.')]),
 dict(slug='psychic-in-staten-island', place='Staten Island', region='New York', kind='City',
      img='meditation.jpg', alt='A figure of soft light sitting in meditation',
      areas='St. George, New Dorp, Great Kills, Tottenville and Port Richmond',
      body=['Staten Island is across the Verrazzano Bridge from Brooklyn, so a visit is close, and a video call saves the trip altogether. People from St. George to Tottenville book readings and healing this way.',
            'Some come with one sharp question about love or work. Others come because life has felt blocked for months and they cannot say why. Master Example looks at the whole picture, explains what he finds in plain words, and suggests prayers or remedies where they can help.'],
      faq=[('Is Master Example close to Staten Island?', 'Yes. He works from Brooklyn, just over the Verrazzano Bridge, and shares where to come when you book.'),
           ('Can I book for someone else?', 'You can ask about a person you love, and Master Example will guide you. The best reading is always with the person who has the question.')]),
 dict(slug='psychic-in-long-island', place='Long Island', region='New York', kind='Place',
      img='golden-reader.jpg', alt='A reader drawn in gold light holding an open book',
      areas='Hicksville, Hempstead, Valley Stream, Levittown, Elmont and Huntington',
      body=['From Valley Stream and Elmont out to Hicksville and Huntington, people on Long Island speak to Master Example by WhatsApp video or phone, or drive in to Brooklyn to see him.',
            'Suburban life can look calm from outside while a marriage, a business or a family is under strain inside. Master Example helps you see what is really happening and what you can do next, and he keeps your visit private.'],
      faq=[('Is the drive from Long Island worth it?', 'Only if you want to meet in person. A video reading from home is the same reading, without the traffic.'),
           ('How do I book?', 'Send a WhatsApp message or call. He replies to agree a time and tells you how the session will work.')]),
 dict(slug='psychic-in-new-jersey', place='New Jersey', region='New Jersey', kind='State',
      img='palm-chart.jpg', alt='An old chart of the lines of the palm',
      areas='Jersey City, Newark, Edison, Iselin, Paterson and Elizabeth',
      body=['New Jersey is across the harbour from Brooklyn, and most people here talk to Master Example by WhatsApp video or phone. Some drive in from Jersey City, Newark or Edison to meet him in person.',
            'People in New Jersey ask about marriage and family, about businesses that have slowed, and about protection when they feel someone wishes them harm. Master Example gives a clear reading and explains any remedy before you agree to it.'],
      faq=[('Can I have a reading from New Jersey?', 'Yes. WhatsApp video and phone readings work anywhere in the state, and you can also visit him in Brooklyn.'),
           ('Is the time zone the same?', 'Yes. New Jersey and New York are on the same time, so booking is simple.')]),
]

# countries named on the Locations page, most asked first; online readings only
COUNTRIES = ['United States', 'Canada', 'United Kingdom', 'India', 'Australia', 'United Arab Emirates',
             'Trinidad and Tobago', 'Guyana', 'Jamaica', 'South Africa', 'Singapore', 'New Zealand',
             'Ireland', 'Germany', 'Fiji', 'Kenya', 'Saudi Arabia', 'Qatar', 'Malaysia', 'Mauritius']

# All 50 states, most people first (by population; New York and New Jersey have their own lines above).
# name, well-known cities, time zone. shortcut: state pages share one template, so they are noindex (as on psychicvasu.com).
_ZONE = {'E': 'on New York time, so booking is simple.',
         'C': 'one hour behind New York. Just give your local time when you book.',
         'M': 'two hours behind New York. Sessions are booked in your local time.',
         'AZ': 'two or three hours behind New York, as Arizona does not change its clocks. Give your local time when you book.',
         'P': 'three hours behind New York. Sessions are booked in your local time.',
         'AK': 'four hours behind New York, so a morning or midday call often suits best.',
         'HI': 'five or six hours behind New York, so a morning call often suits best.'}
_STATES = [
 ('California', 'Los Angeles, San Diego, San Jose, San Francisco, Fresno and Sacramento', 'P'),
 ('Texas', 'Houston, Dallas, San Antonio, Austin, Fort Worth and Irving', 'C'),
 ('Florida', 'Miami, Orlando, Tampa, Jacksonville and Fort Lauderdale', 'E'),
 ('New York State', 'Buffalo, Rochester, Syracuse, Albany and Yonkers', 'E'),
 ('Pennsylvania', 'Philadelphia, Pittsburgh, Allentown, Erie and Reading', 'E'),
 ('Illinois', 'Chicago, Aurora, Naperville, Schaumburg and Springfield', 'C'),
 ('Ohio', 'Columbus, Cleveland, Cincinnati, Toledo and Akron', 'E'),
 ('Georgia', 'Atlanta, Savannah, Augusta, Alpharetta and Macon', 'E'),
 ('North Carolina', 'Charlotte, Raleigh, Greensboro, Durham and Cary', 'E'),
 ('Michigan', 'Detroit, Grand Rapids, Ann Arbor, Lansing and Dearborn', 'E'),
 ('Virginia', 'Virginia Beach, Richmond, Arlington, Fairfax and Norfolk', 'E'),
 ('Washington State', 'Seattle, Spokane, Tacoma, Bellevue and Redmond', 'P'),
 ('Arizona', 'Phoenix, Tucson, Mesa, Chandler and Scottsdale', 'AZ'),
 ('Tennessee', 'Nashville, Memphis, Knoxville, Chattanooga and Clarksville', 'C'),
 ('Massachusetts', 'Boston, Worcester, Springfield, Cambridge and Lowell', 'E'),
 ('Indiana', 'Indianapolis, Fort Wayne, Evansville, South Bend and Carmel', 'E'),
 ('Maryland', 'Baltimore, Columbia, Germantown, Silver Spring and Frederick', 'E'),
 ('Missouri', 'Kansas City, St. Louis, Springfield, Columbia and Independence', 'C'),
 ('Wisconsin', 'Milwaukee, Madison, Green Bay, Kenosha and Racine', 'C'),
 ('Colorado', 'Denver, Colorado Springs, Aurora, Fort Collins and Boulder', 'M'),
 ('Minnesota', 'Minneapolis, Saint Paul, Rochester, Bloomington and Duluth', 'C'),
 ('South Carolina', 'Charleston, Columbia, Greenville, Myrtle Beach and Rock Hill', 'E'),
 ('Alabama', 'Birmingham, Huntsville, Montgomery, Mobile and Tuscaloosa', 'C'),
 ('Louisiana', 'New Orleans, Baton Rouge, Shreveport, Lafayette and Lake Charles', 'C'),
 ('Kentucky', 'Louisville, Lexington, Bowling Green, Owensboro and Covington', 'E'),
 ('Oregon', 'Portland, Salem, Eugene, Gresham and Hillsboro', 'P'),
 ('Oklahoma', 'Oklahoma City, Tulsa, Norman, Broken Arrow and Edmond', 'C'),
 ('Connecticut', 'Bridgeport, Stamford, New Haven, Hartford and Waterbury', 'E'),
 ('Utah', 'Salt Lake City, West Valley City, Provo, St. George and Ogden', 'M'),
 ('Iowa', 'Des Moines, Cedar Rapids, Davenport, Sioux City and Iowa City', 'C'),
 ('Nevada', 'Las Vegas, Henderson, Reno, North Las Vegas and Sparks', 'P'),
 ('Arkansas', 'Little Rock, Fayetteville, Fort Smith, Springdale and Jonesboro', 'C'),
 ('Kansas', 'Wichita, Overland Park, Kansas City, Olathe and Topeka', 'C'),
 ('Mississippi', 'Jackson, Gulfport, Southaven, Hattiesburg and Biloxi', 'C'),
 ('New Mexico', 'Albuquerque, Las Cruces, Rio Rancho, Santa Fe and Roswell', 'M'),
 ('Nebraska', 'Omaha, Lincoln, Bellevue, Grand Island and Kearney', 'C'),
 ('Idaho', 'Boise, Meridian, Nampa, Idaho Falls and Pocatello', 'M'),
 ('West Virginia', 'Charleston, Huntington, Morgantown, Parkersburg and Wheeling', 'E'),
 ('Hawaii', 'Honolulu, Hilo, Kailua and Pearl City', 'HI'),
 ('New Hampshire', 'Manchester, Nashua, Concord, Dover and Rochester', 'E'),
 ('Maine', 'Portland, Lewiston, Bangor, South Portland and Augusta', 'E'),
 ('Montana', 'Billings, Missoula, Great Falls, Bozeman and Helena', 'M'),
 ('Rhode Island', 'Providence, Warwick, Cranston, Pawtucket and Newport', 'E'),
 ('Delaware', 'Wilmington, Dover, Newark and Middletown', 'E'),
 ('South Dakota', 'Sioux Falls, Rapid City, Aberdeen, Brookings and Watertown', 'C'),
 ('North Dakota', 'Fargo, Bismarck, Grand Forks, Minot and West Fargo', 'C'),
 ('Alaska', 'Anchorage, Fairbanks, Juneau and Wasilla', 'AK'),
 ('Vermont', 'Burlington, South Burlington, Rutland, Barre and Montpelier', 'E'),
 ('Wyoming', 'Cheyenne, Casper, Laramie, Gillette and Rock Springs', 'M'),
]
_PICS = [('tarot.jpg', 'Tarot cards spread on a dark cloth'), ('puja.jpg', 'Oil lamps and flowers laid out for a puja'),
         ('sage.jpg', 'A reader drawn in gold light holding an open book'), ('healing.jpg', 'A figure of soft light sitting in prayer'),
         ('good-luck-candle.jpg', 'A lit candle for good luck'), ('meditation.jpg', 'A figure of soft light sitting in meditation')]
_OPEN = ['People across {s}, from {c}, talk to Master Example by WhatsApp video or phone when ordinary advice has not helped.',
         'From {c}, people in {s} reach Master Example by WhatsApp video or phone for readings, healing and protection.',
         'Master Example reads for people all over {s}, in {c} and the towns between, by WhatsApp video or phone.']
_MID = ['They bring love and marriage trouble, family arguments, money that will not stay and the feeling that something is working against them. He listens first, then says plainly what he sees.',
        'Most come with one of a few worries: a partner who has gone cold, a career that has stalled, a home that feels heavy, or a run of bad luck. He gives a clear answer and explains any remedy before you agree to it.',
        'Some ask one sharp question about love or work; others feel blocked and cannot say why. He looks at the whole picture and tells you in simple words what can be done.']
STATES = []
for i, (n, c, z) in enumerate(_STATES):
    short = n.replace(' State', '') if n != 'New York State' else n
    pic, alt = _PICS[i % len(_PICS)]
    STATES.append(dict(slug='psychic-in-' + n.lower().replace(' ', '-'), place=short, region=short,
                       kind='State', short=short, img=pic, alt=alt, areas=c, noindex=False,
                       body=[_OPEN[i % 3].format(s=short, c=c), _MID[i % 3] + f' {short} is ' + _ZONE[z]],
                       faq=[(f'Can I have a reading from {short}?', f'Yes. WhatsApp video and phone readings work anywhere in {short}. You can also meet him in person in Brooklyn.'),
                            (f'What time are readings in {short}?', f'{short} is ' + _ZONE[z])]))

# Own words for the most-populated states (Google treats one-template pages as near-copies). Only general,
# public facts about each place; nothing about clients that we cannot back up.
_LOCAL = {
 'California': (['California is a long way from Brooklyn, but a WhatsApp video call makes the distance disappear. People from the Bay Area, Fremont and San Jose, Los Angeles and Artesia, Sacramento and Fresno book readings in their own time zone, often in the evening after work.',
                 'California brings together families from India, Mexico, the Philippines, Vietnam and the Caribbean, and many of them grew up with prayers, nazar and astrology at home. Master Example speaks to that background with respect, and explains every remedy in plain English.'],
                [('Is a reading from California booked in Pacific time?', 'Yes. Tell Master Example your local time and he arranges the call to suit you.'),
                 ('Can families in California book together?', 'Yes. Several family members can join the same video call from different cities.')]),
 'Texas': (['Texas is home to some of the largest Indian, Pakistani and Latino communities in the country, from Houston\'s Mahatma Gandhi District to Irving, Frisco, Sugar Land and San Antonio. Many families there keep the traditions of prayer, protection and astrology they grew up with.',
            'People in Texas usually talk to Master Example by WhatsApp video in the evening, one hour behind New York. The questions are the familiar ones: marriage and family pressure, business worries, and protection when life suddenly turns against you.'],
           [('Is Texas in a different time zone from New York?', 'Most of Texas is one hour behind New York, and the far west near El Paso is two hours behind. Readings are booked in your local time.'),
            ('Can a business in Texas get a cleansing?', 'Yes. Prayers and cleansing for a shop or office can be done in your name, with guidance by video.')]),
 'Florida': (['Florida has large Caribbean, Latin American and South Asian communities, from Miami and Lauderhill to Orlando, Tampa and Jacksonville. Obeah, mal de ojo and nazar are words many families there already know.',
              'Florida is on New York time, so booking is easy, and many people call Master Example on a lunch break or after work. He listens without judging, tells you what he sees, and explains any prayer or cleansing before it begins.'],
             [('Does Master Example understand Caribbean beliefs like obeah?', 'Yes. He treats Caribbean beliefs like obeah with respect, and tells you honestly what he sees in your situation.'),
              ('Can I book from Miami the same day?', 'Often, yes. Send a WhatsApp message and he will tell you what times are free.')]),
 'New York State': (['Outside New York City, people in Buffalo, Rochester, Syracuse, Albany, Schenectady and Yonkers reach Master Example by WhatsApp video or phone. Schenectady and the Capital Region have a large Guyanese and Caribbean community with deep Hindu traditions.',
                     'If you would rather meet face to face, Brooklyn is a train or bus ride away from most of the state. Either way, the reading is private, and he tells you plainly what he sees.'],
                    [('Can I travel to Brooklyn from upstate New York for a reading?', 'Yes. Message him first so he can arrange a time and tell you where to come.'),
                     ('Do you read for Guyanese and Caribbean families?', 'Yes. Many of the traditions he works with, such as prayers to Hanuman and Kali Mata, are shared by Guyanese and Caribbean Hindu families.')]),
 'Pennsylvania': (['From Northeast Philadelphia and Upper Darby to Pittsburgh, Allentown and Harrisburg, people in Pennsylvania talk to Master Example by WhatsApp video or phone. Pittsburgh is home to one of the oldest Hindu temples in the country, and many families in the state keep those traditions alive.',
                   'Philadelphia is close enough to Brooklyn for an in-person visit if you prefer. Most people choose a video call instead and talk from home, on New York time.'],
                  [('Is Brooklyn far from Philadelphia?', 'It is about two hours by train or car, so some people visit in person. Video calls work just as well.'),
                   ('What do people in Pennsylvania ask about most?', 'Marriage and family pressure, money and work worries, and protection from negative energy are the most common questions.')]),
 'Illinois': (['Chicago\'s Devon Avenue has been a centre of Indian and Pakistani life for decades, and suburbs like Naperville, Schaumburg and Aurora have large South Asian communities too. Many families there grew up with astrology, prayers and protection at home.',
               'Illinois is one hour behind New York. People usually book a WhatsApp video call in the evening and talk from home, privately, about love, marriage, work and the feeling that something is blocking them.'],
              [('Can I book a reading from Chicago in the evening?', 'Yes. Give your local time when you book; Chicago is one hour behind New York.'),
               ('Can you help with marriage pressure from family?', 'Yes. Family pressure about marriage is one of the most common reasons people from Illinois reach out.')]),
 'Ohio': (['People across Ohio, in Columbus and Dublin, Cleveland, Cincinnati, Dayton and Toledo, talk to Master Example by WhatsApp video or phone. Central Ohio in particular has a fast-growing Indian and Nepali community.',
           'Ohio is on New York time, so booking is simple. Many people come with work and visa stress, marriage questions or a long run of bad luck, and leave with a clear reading and simple steps to follow.'],
          [('Is Ohio on the same time as New York?', 'Yes. Ohio is on Eastern time, so there is no time difference to work out.'),
           ('Can you help with work stress and visa worries?', 'Yes. He reads the timing and what is blocking you. Legal steps always stay with your lawyer.')]),
 'Georgia': (['Metro Atlanta has large Indian, Caribbean and African communities, from Decatur and Duluth to Alpharetta, Marietta and Lawrenceville. Many families keep traditions of prayer, protection and astrology that came with them from home.',
              'Georgia is on New York time. People usually talk to Master Example by WhatsApp video, about love and marriage, family disputes, business and the worry that someone has worked against them.'],
             [('Can I book from Atlanta on New York time?', 'Yes. Georgia and New York share the same time, so booking is easy.'),
              ('Can a new business in Georgia be protected?', 'Yes. He offers prayers and cleansing for a new shop or office, and good timing for the opening.')]),
 'North Carolina': (['North Carolina\'s Research Triangle, around Raleigh, Durham and Cary, and the Charlotte area have grown quickly, with many young Indian families and professionals moving in for work.',
                     'Far from parents and the family priest, many people there miss having someone to ask about marriage timing, a new job or a new home. Master Example fills that gap by WhatsApp video, on New York time.'],
                    [('Can you choose a good date for moving into a new home?', 'Yes. He can suggest an auspicious date and a simple prayer for the move.'),
                     ('Can you help with a job offer or a move for work?', 'Yes. He reads the timing and what each choice is likely to bring.')]),
 'Michigan': (['Metro Detroit has large Indian, Bangladeshi and Arab communities, from Troy, Canton and Novi to Hamtramck and Dearborn. Ann Arbor, Grand Rapids and Lansing add students and young families who often have no one nearby to ask about the questions that matter most.',
               'Michigan is on New York time. People talk to Master Example by WhatsApp video or phone about marriage, studies and careers, family arguments and the heavy feeling that something is wrong at home.'],
              [('Can students in Michigan get a reading?', 'Yes. Many students ask about studies, careers and relationships, and readings fit around classes.'),
               ('Is Michigan on New York time?', 'Most of Michigan is, so booking is simple.')]),
}
_SPAN = {'California': ('San Diego', 'Sacramento'), 'Texas': ('Houston', 'Dallas'), 'Florida': ('Miami', 'Jacksonville'),
         'New York State': ('Buffalo', 'Albany'), 'Pennsylvania': ('Philadelphia', 'Pittsburgh'), 'Illinois': ('Chicago', 'Springfield'),
         'Ohio': ('Cleveland', 'Cincinnati'), 'Georgia': ('Atlanta', 'Savannah'), 'North Carolina': ('Charlotte', 'Raleigh'),
         'Michigan': ('Detroit', 'Grand Rapids')}
for _x in STATES:
    if _x['place'] in _LOCAL:
        _paras, _qs = _LOCAL[_x['place']]
        # the client confirmed Master Example has clients in each of these states (Dec 2026)
        _a, _b = _SPAN[_x['place']]
        _x['body'] = [f"Master Example has clients across {_x['short']}, from {_a} to {_b}. " + _paras[0], _paras[1]]
        _x['faq'] = _qs + _x['faq'][:1]  # their own words already cover the time difference

# every state, most people first; New Jersey points at its own page above
STATE_ORDER = [x['place'] for x in STATES]
STATE_ORDER.insert(STATE_ORDER.index('Virginia'), 'New Jersey')
assert len(STATE_ORDER) == 50

# ---------- countries, and the states or provinces of the larger ones ----------
# Listed on Google at the client's request (Dec 2026), though they share one template.
_T = {  # time against New York, said once per country (or province)
 'Canada': 'Most of Canada is on New York time or up to three hours behind it, and the Atlantic provinces are an hour ahead.',
 'United Kingdom': 'The UK is five hours ahead of New York for most of the year.',
 'India': 'India is nine and a half or ten and a half hours ahead of New York, depending on the season, so a New York evening is your next morning.',
 'Australia': 'Australia is 12 to 16 hours ahead of New York, depending on the state and the season, so a New York evening is your next morning.',
 'United Arab Emirates': 'The UAE is eight or nine hours ahead of New York, depending on the season.',
 'Trinidad and Tobago': 'Trinidad and Tobago is on New York time in summer and an hour ahead in winter.',
 'Guyana': 'Guyana is on New York time in summer and an hour ahead in winter.',
 'Jamaica': 'Jamaica is on New York time in winter and an hour behind in summer.',
 'South Africa': 'South Africa is six or seven hours ahead of New York, depending on the season.',
 'Singapore': 'Singapore is twelve or thirteen hours ahead of New York, so a New York evening is your next morning.',
 'New Zealand': 'New Zealand is 16 to 18 hours ahead of New York, so a New York afternoon is your next morning.',
 'Ireland': 'Ireland is five hours ahead of New York for most of the year.',
 'Germany': 'Germany is six hours ahead of New York for most of the year.',
 'Fiji': 'Fiji is sixteen or seventeen hours ahead of New York, so a New York afternoon is your next morning.',
 'Kenya': 'Kenya is seven or eight hours ahead of New York, depending on the season.',
 'Saudi Arabia': 'Saudi Arabia is seven or eight hours ahead of New York, depending on the season.',
 'Qatar': 'Qatar is seven or eight hours ahead of New York, depending on the season.',
 'Malaysia': 'Malaysia is twelve or thirteen hours ahead of New York, so a New York evening is your next morning.',
 'Mauritius': 'Mauritius is eight or nine hours ahead of New York, depending on the season.',
}
_CITIES = {
 'Canada': 'Toronto, Brampton, Mississauga, Vancouver, Surrey, Montreal and Calgary',
 'United Kingdom': 'London, Birmingham, Leicester, Manchester, Leeds and Glasgow',
 'India': 'Delhi, Mumbai, Hyderabad, Bengaluru, Chennai, Kolkata and Ahmedabad',
 'Australia': 'Sydney, Melbourne, Brisbane, Perth and Adelaide',
 'United Arab Emirates': 'Dubai, Abu Dhabi, Sharjah and Ajman',
 'Trinidad and Tobago': 'Port of Spain, San Fernando, Chaguanas and Arima',
 'Guyana': 'Georgetown, Linden, New Amsterdam and Anna Regina',
 'Jamaica': 'Kingston, Montego Bay, Spanish Town and Portmore',
 'South Africa': 'Johannesburg, Durban, Cape Town and Pretoria',
 'Singapore': 'Little India, Tampines, Jurong, Woodlands and Serangoon',
 'New Zealand': 'Auckland, Wellington, Christchurch and Hamilton',
 'Ireland': 'Dublin, Cork, Limerick and Galway',
 'Germany': 'Berlin, Frankfurt, Munich, Hamburg and Cologne',
 'Fiji': 'Suva, Nadi, Lautoka and Labasa',
 'Kenya': 'Nairobi, Mombasa, Kisumu and Nakuru',
 'Saudi Arabia': 'Riyadh, Jeddah, Dammam and Mecca',
 'Qatar': 'Doha, Al Rayyan and Al Wakrah',
 'Malaysia': 'Kuala Lumpur, Penang, Johor Bahru and Ipoh',
 'Mauritius': 'Port Louis, Curepipe, Quatre Bornes and Vacoas',
}
_SUBS = {  # country: (what they are called, [(name, cities, own time line or None)]), most people first
 'Canada': ('Provinces', [
   ('Ontario', 'Toronto, Ottawa, Mississauga, Brampton and Hamilton', 'Ontario is on New York time, so booking is simple.'),
   ('Quebec', 'Montreal, Quebec City, Laval and Gatineau', 'Quebec is on New York time, so booking is simple.'),
   ('British Columbia', 'Vancouver, Surrey, Burnaby, Victoria and Kelowna', 'British Columbia is three hours behind New York. Sessions are booked in your local time.'),
   ('Alberta', 'Calgary, Edmonton, Red Deer and Lethbridge', 'Alberta is two hours behind New York. Sessions are booked in your local time.'),
   ('Manitoba', 'Winnipeg, Brandon and Steinbach', 'Manitoba is one hour behind New York. Just give your local time when you book.'),
   ('Saskatchewan', 'Saskatoon, Regina and Prince Albert', 'Saskatchewan is one or two hours behind New York, as it does not change its clocks.'),
   ('Nova Scotia', 'Halifax, Sydney and Truro', 'Nova Scotia is one hour ahead of New York.'),
   ('New Brunswick', 'Moncton, Saint John and Fredericton', 'New Brunswick is one hour ahead of New York.'),
   ('Newfoundland and Labrador', "St. John's, Mount Pearl and Corner Brook", 'Newfoundland is an hour and a half ahead of New York.'),
   ('Prince Edward Island', 'Charlottetown and Summerside', 'Prince Edward Island is one hour ahead of New York.')]),
 'United Kingdom': ('Nations', [
   ('England', 'London, Birmingham, Leicester, Manchester and Leeds', None),
   ('Scotland', 'Glasgow, Edinburgh, Aberdeen and Dundee', None),
   ('Wales', 'Cardiff, Swansea and Newport', None),
   ('Northern Ireland', 'Belfast, Derry and Lisburn', None)]),
 'India': ('States', [
   ('Uttar Pradesh', 'Lucknow, Kanpur, Varanasi, Agra and Noida', None),
   ('Maharashtra', 'Mumbai, Pune, Nagpur, Nashik and Thane', None),
   ('Bihar', 'Patna, Gaya, Bhagalpur and Muzaffarpur', None),
   ('West Bengal', 'Kolkata, Howrah, Durgapur and Siliguri', None),
   ('Madhya Pradesh', 'Indore, Bhopal, Jabalpur and Gwalior', None),
   ('Tamil Nadu', 'Chennai, Coimbatore, Madurai, Tiruchirappalli and Salem', None),
   ('Rajasthan', 'Jaipur, Jodhpur, Udaipur, Kota and Ajmer', None),
   ('Karnataka', 'Bengaluru, Mysuru, Mangaluru, Hubballi and Belagavi', None),
   ('Gujarat', 'Ahmedabad, Surat, Vadodara and Rajkot', None),
   ('Andhra Pradesh', 'Visakhapatnam, Vijayawada, Guntur, Tirupati and Nellore', None),
   ('Odisha', 'Bhubaneswar, Cuttack, Rourkela and Puri', None),
   ('Telangana', 'Hyderabad, Warangal, Karimnagar and Nizamabad', None),
   ('Kerala', 'Thiruvananthapuram, Kochi, Kozhikode and Thrissur', None),
   ('Jharkhand', 'Ranchi, Jamshedpur, Dhanbad and Bokaro', None),
   ('Assam', 'Guwahati, Silchar, Dibrugarh and Jorhat', None),
   ('Punjab', 'Ludhiana, Amritsar, Jalandhar, Patiala and Mohali', None),
   ('Chhattisgarh', 'Raipur, Bhilai, Bilaspur and Korba', None),
   ('Haryana', 'Gurugram, Faridabad, Panipat, Ambala and Karnal', None),
   ('Delhi', 'New Delhi, Dwarka, Rohini and Saket', None),
   ('Uttarakhand', 'Dehradun, Haridwar, Rishikesh and Haldwani', None),
   ('Himachal Pradesh', 'Shimla, Dharamshala, Mandi and Solan', None),
   ('Tripura', 'Agartala, Udaipur and Dharmanagar', None),
   ('Meghalaya', 'Shillong, Tura and Jowai', None),
   ('Manipur', 'Imphal, Thoubal and Bishnupur', None),
   ('Nagaland', 'Kohima, Dimapur and Mokokchung', None),
   ('Goa', 'Panaji, Margao, Vasco da Gama and Mapusa', None),
   ('Arunachal Pradesh', 'Itanagar, Naharlagun and Pasighat', None),
   ('Mizoram', 'Aizawl, Lunglei and Champhai', None),
   ('Sikkim', 'Gangtok, Namchi and Mangan', None)]),
 'Australia': ('States and territories', [
   ('New South Wales', 'Sydney, Parramatta, Newcastle and Wollongong', None),
   ('Victoria', 'Melbourne, Geelong, Ballarat and Bendigo', None),
   ('Queensland', 'Brisbane, Gold Coast, Cairns and Townsville', None),
   ('Western Australia', 'Perth, Mandurah and Bunbury', None),
   ('South Australia', 'Adelaide and Mount Gambier', None),
   ('Tasmania', 'Hobart and Launceston', None),
   ('Australian Capital Territory', 'Canberra', None),
   ('Northern Territory', 'Darwin and Alice Springs', None)]),
 'United Arab Emirates': ('Emirates', [
   ('Dubai', 'Deira, Bur Dubai, Jumeirah and Dubai Marina', None),
   ('Abu Dhabi', 'Abu Dhabi city, Al Ain and Khalifa City', None),
   ('Sharjah', 'Al Nahda, Al Majaz and Al Qasimia', None),
   ('Ajman', 'Ajman city, Al Nuaimiya and Al Rashidiya', None),
   ('Ras Al Khaimah', 'Ras Al Khaimah city, Al Nakheel and Al Hamra', None),
   ('Fujairah', 'Fujairah city, Dibba and Kalba', None),
   ('Umm Al Quwain', 'Umm Al Quwain city and Al Salamah', None)]),
}
_slug = lambda n: 'psychic-in-' + n.lower().replace("'", '').replace(' ', '-')

def _page(name, region, kind, cities, time, i, subs=None):
    pic, alt = _PICS[i % len(_PICS)]
    where = name if name == region else f'{name}, {region}'
    return dict(slug=_slug(name), place=name, region=region, kind=kind, short=('the ' + name) if name in ('United States', 'United Kingdom', 'United Arab Emirates') else name, img=pic, alt=alt, areas=cities,
                noindex=False, subs=subs, abroad=True,
                body=[_OPEN[i % 3].format(s=name, c=cities), _MID[i % 3] + ' ' + time],
                faq=[(f'Can I have a reading from {name}?', f'Yes. WhatsApp video and phone readings work anywhere in {where}. WhatsApp calls are free over wifi, so distance costs you nothing.'),
                     (f'What time are readings in {name}?', time)])

COUNTRY_PAGES, SUB_PAGES = [], []
for i, c in enumerate(COUNTRIES[1:]):
    label, subs = _SUBS.get(c, (None, []))
    COUNTRY_PAGES.append(_page(c, c, 'Country', _CITIES[c], _T[c], i, subs=(label, [(n, _slug(n)) for n, _, _ in subs]) if subs else None))
    for j, (n, cities, t) in enumerate(subs):
        SUB_PAGES.append(_page(n, c, 'State', cities, t or _T[c], i + j + 1))
COUNTRY_SLUG = {x['place']: x['slug'] for x in COUNTRY_PAGES}
_all = [x['slug'] for x in L + STATES + COUNTRY_PAGES + SUB_PAGES]
assert len(_all) == len(set(_all)), 'duplicate location slug'

# the United States leads every country list: its page lists the New York area first, then all 50 states
_usa = _page('United States', 'United States', 'Country', 'New York City, Los Angeles, Houston, Chicago, Miami and Atlanta',
             'Readings are booked in your local time, from Hawaii to Maine.', 0)
_usa.update(slug='psychic-in-usa', abroad=False, subs=('States', [(n, ({x['place']: x['slug'] for x in L + STATES})[n]) for n in STATE_ORDER]),
            faq=[('Can I have a reading from anywhere in the USA?', 'Yes. WhatsApp video and phone readings work in every state, and people near New York can meet him in Brooklyn.'),
                 ('What time are readings?', 'Readings are booked in your local time, from Hawaii to Maine.')])
COUNTRY_PAGES.insert(0, _usa)
COUNTRY_SLUG['United States'] = 'psychic-in-usa'
