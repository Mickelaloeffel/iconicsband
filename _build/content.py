# ICONICS Website – alle Inhalte an einer Stelle.
# Texte hier ändern, dann `python3 _build/build.py` ausführen.
import json, os
_S = json.load(open(os.path.join(os.path.dirname(__file__), 'scraped.json'), encoding='utf-8'))

SITE = {
    'url': 'https://iconicsband.de',
    'name': 'ICONICS',
    'email': 'info@iconicsband.de',
    'phone': '0176 55522914',
    'phone_link': '+4917655522914',
    'whatsapp': 'https://wa.me/4917655522914',
    'street': 'Schützenstr. 17', 'zip': '76137', 'city': 'Karlsruhe',
    'instagram': 'https://www.instagram.com/iconics.band',
    'youtube': 'https://www.youtube.com/@ICONICS_BAND',
    'spotify': 'https://open.spotify.com/playlist/5xG9tp369SOCX8Vrmmatmi',
    # Formular -> gleiches Google-Apps-Script wie mickelaloeffel.de (landet in Monday)
    'form_url': 'https://script.google.com/macros/s/AKfycbyCTqnsQ4g1HnYq5gJ4x_I5k250EEYOVr_IJGGp7PLwxjpchEzIJvg3474PqyKLtaYJDQ/exec',
}

NAV = [('Home', ''), ('Angebot', [('Firmenevents', 'unternehmen/'), ('Hochzeiten', 'hochzeiten/'), ('Sonstige Events', 'veranstaltungen/')]),
       ('Musik', 'musik/'), ('Band', 'band/'), ('FAQ', 'faq/'), ('Kontakt', 'kontakt/')]

LOGOS = [('logo-the-voice.svg', 'The Voice of Germany'), ('logo-das-fest.svg', 'Das Fest Karlsruhe'), ('logo-zdf.webp', 'ZDF Fernsehgarten'),
         ('logo-die-neue-welle.webp', 'die neue welle'), ('logo-tsg-hoffenheim.webp', 'TSG Hoffenheim'), ('logo-sparkasse.webp', 'Sparkasse')]

B = _S['bios']
MEMBERS = [
    {'name': 'Mickela Löffel', 'role': 'Vocals & Bandleitung', 'img': 'band-mickela-loeffel', 'quote': B['Mickela Löffel']['quote'],
     'bio': 'Mickela Löffel ist die Sängerin und Bandleaderin von ICONICS. Sie hat an der renommierten Popakademie Baden-Württemberg Gesang und Songwriting studiert. Als Halbfinalistin von „The Voice of Germany“ begeisterte sie ein Millionenpublikum und stand seither unter anderem im ZDF Fernsehgarten und auf Festivals wie „Das Fest“ auf der Bühne. Mit ihrer ausdrucksstarken Stimme und viel Bühnenerfahrung verleiht sie jedem Event eine unverwechselbare Note.',
     'social': [('Instagram', 'https://www.instagram.com/mickela_music'), ('TikTok', 'https://www.tiktok.com/@mickela_music')]},
    {'name': 'Noah Deppler', 'role': 'Gitarre & Vocals', 'img': 'band-noah-deppler', 'quote': '', 'bio': B['Noah Deppler']['bio'],
     'social': [('Instagram', 'https://www.instagram.com/noahdeppler')]},
    {'name': 'Joshua Hunter', 'role': 'Piano & Keys', 'img': 'band-joshua-hunter', 'quote': '', 'bio': B['Joshua Hunter']['bio'],
     'social': [('Instagram', 'https://www.instagram.com/joshys_music')]},
    {'name': 'Oscar Lange-Bangs', 'role': 'Bass', 'img': 'band-oscar-lange-bangs', 'quote': '', 'bio': B['Oscar Lange-Bangs']['bio'],
     'social': [('Instagram', 'https://www.instagram.com/_oscrrbangs')]},
    {'name': 'Benjamin Braun', 'role': 'Schlagzeug', 'img': 'band-benjamin-braun', 'quote': '', 'bio': B['Benjamin Braun']['bio'],
     'social': [('Instagram', 'https://www.instagram.com/benjamin_braun_drums'), ('TikTok', 'https://www.tiktok.com/@benjamin_braun_drums'), ('YouTube', 'https://www.youtube.com/@benjaminbraun7327')]},
]

TESTIMONIALS = [
    {'tag': 'Hochzeit', 'who': 'Saskia & Anton Kleimann – Oberkirch', 'text': 'Mickela und Nico haben unsere Hochzeit im letzten Dezember einfach wunderbar begleitet. Nachdem uns sehr kurzfristig unsere Sängerin abgesprungen ist, haben wir die beiden auf eine Empfehlung hin angeschrieben. Nicht nur waren die beiden in der Kommunikation super schnell, sondern auch noch sehr nett und verständnisvoll. […] Am Tag selbst haben sie nicht nur wahnsinnig abgeliefert, sondern waren einfach zauberhafte Menschen und sehr flexibel. Abends haben sie dann für einen wunderbaren Übergang zur Party gesorgt und wir wurden noch Wochen später von unseren Gästen auf die beiden angesprochen.'},
    {'tag': 'Hochzeit', 'who': 'Julia & Dennis Liebwein – Sinzheim', 'text': 'Mickela und Nico haben auf unserer Hochzeit gespielt und gesungen. Es war einfach ein atemberaubendes Highlight des Tages, wodurch vor allem bei uns als Brautpaar die Tränen die Augen erfüllt haben. Wir hätten keine besseren Musiker an unserer Hochzeit haben können. Beide sind einfach nur empfehlenswert und bereichern absolut jede Hochzeit!'},
    {'tag': 'Geburtstag · Google', 'who': 'Stefan Happich', 'text': 'Wir hatten ICONICS für die Geburtstagsfeier meiner Frau gebucht. Die Band liebt und lebt, was sie machen. Vom Aufbau über Soundcheck war alles reibungslos. Schon mit dem ersten Lied haben sie uns in ihren Bann gezogen. Es war einfach klasse! Wir haben dann noch die Option gezogen, dass sie ein weiteres 4. Set für uns spielen, weil es einfach grandios war.'},
    {'tag': 'Event · Google', 'who': 'Tim Zeller', 'text': 'Ich habe schon mehrfach mit der Partyband ICONICS zusammengearbeitet und sie sogar selbst zu einer Veranstaltung eingeladen – und ich kann nur sagen: absolut großartig! Gerade Mickela, die Lead-Sängerin, ist für mich ein echter Star. Die Band ist perfekt aufeinander abgestimmt, hat sichtlich Spaß am Spielen und steckt damit das ganze Publikum an.'},
    {'tag': 'ICONICS GALA · Google', 'who': 'Chiara Rinck', 'text': 'Was für ein Abend! Wir waren am Freitag auf der Gala. Tolle Live-Musik, mega Stimmung und einfach richtig gute Vibes. Diese Band weiß einfach, wie man einen Abend unvergesslich macht. Absolute Empfehlung!'},
    {'tag': 'ICONICS GALA · Google', 'who': 'Phil Do', 'text': 'Ich war am Freitag auf der ICONICS Gala, es war ein großartiges Event! Die Stimmen, die Musiker, die Atmosphäre … eine absolute Spitzenband. Ich habe den Abend sehr genossen.'},
    {'tag': 'Google', 'who': 'Melissa B.', 'text': 'Richtig tolle Band! Die Musiker sind außerdem unglaublich sympathisch und bereichern jede Feier. Gute Stimmung garantiert!'},
    {'tag': 'Google', 'who': 'Annika Pierce-Saunderson', 'text': 'Sympathische Mitglieder, die echt coole und gute Musik machen. Verbreiten gute Laune, die Sängerin verbreitet eine Hammer Stimmung!'},
]
GOOGLE_REVIEWS = 'https://maps.app.goo.gl/NeJtsQLxhuupAxWi9'

VIDEOS = [('dN2RD29eckA', 'The Climb – Miley Cyrus (ICONICS Live-Cover)'), ('a6jrqk-kDvg', 'Best of Both Worlds – Hannah Montana (ICONICS Cover)')]
AUDIO = [('iconics-raise-your-glass.m4a', 'Raise Your Glass – P!nk'), ('iconics-bitch.m4a', 'Bitch – Meredith Brooks')]

SETLIST = ['Alcazar – Crying at the Discoteque', 'Amy Winehouse – Back to Black', 'Avril Lavigne – Sk8er Boi', 'Backstreet Boys – Everybody', 'Beyoncé – Texas Hold’em', 'Billie Eilish – Bad Guy', 'Black Eyed Peas – I Gotta Feeling', 'Blues Brothers – Everybody Needs Somebody to Love', 'Britney Spears – Baby One More Time', 'BTS – Dynamite', 'Camila Cabello – Bam Bam', 'Cascada – Evacuate the Dancefloor', 'Céline Dion – I’m Alive', 'Depeche Mode – Enjoy the Silence', 'Die Ärzte – Männer sind Schweine', 'Die Atzen – Das geht ab', 'Eagles – Hotel California', 'Echt – Du trägst keine Liebe in dir', 'Elton John – I’m Still Standing', 'Elvis Presley – Burning Love', 'Fleetwood Mac – Go Your Own Way', 'Hannah Montana – The Best of Both Worlds', 'High School Musical – Breaking Free', 'Irene Cara – Flashdance', 'Jackson 5 – I Want You Back', 'Jessie J – Domino', 'Juli – Geile Zeit', 'Katy Perry – Hot N Cold', 'Kiss – I Was Made for Lovin’ You', 'Klaus Lage – 1000 und 1 Nacht', 'Lady Gaga – Born This Way', 'Liquido – Narcotic', 'Lucilectric – Mädchen', 'Madonna – Hung Up', 'Manfred Mann’s Earth Band – Blinded by the Light', 'Maroon 5 – Moves Like Jagger', 'Meredith Brooks – Bitch', 'MGMT – Kids', 'Michael Sembello – Maniac', 'Münchener Freiheit – Ohne Dich', 'Nena – Irgendwie, irgendwo, irgendwann', 'Owl City – Fireflies', 'Phil Collins – So ein Mann', 'P!nk – Raise Your Glass', 'Prince – Purple Rain', 'Pur – Ich liebe dich', 'Rihanna – We Found Love', 'Rio Reiser – König von Deutschland', 'Sido – Bilder im Kopf', 'Spider Murphy Gang – Skandal', 'Taylor Swift – Shake It Off', 'The Disco Boys – For You', 'The Rolling Stones – Start Me Up', 'Tina Turner – The Best', 'Die Toten Hosen – Schrei nach Liebe', 'Toto – Hold the Line', 'U2 – I Still Haven’t Found What I’m Looking For', 'Van Halen – Jump', 'Whitney Houston – How Will I Know', 'Wir sind Helden – Guten Tag']

STEPS = [('Anfrage & Beratung', 'Ihr teilt uns die Eckdaten eures Events mit, wir beraten euch persönlich und erstellen das passende musikalische Konzept. Ob dezente Hintergrundmusik, stilvolle Dinner-Begleitung oder mitreißende Partyband: Wir finden die Lösung, die zu euch passt.'),
         ('Planung & Abstimmung', 'Gemeinsam klären wir alle Details: Setlist, Ablauf, Technik. Ihr braucht zusätzlich Moderation, weitere Musiker oder eine komplette Techniklösung? Kein Problem, wir passen unser Angebot individuell an.'),
         ('Live mit Gänsehaut-Garantie', 'Am Tag selbst sorgen wir für eine zuverlässige, reibungslose Umsetzung: professioneller Sound, erstklassige Musiker und eine Show, die eure Gäste begeistert. Ihr lehnt euch zurück, wir kümmern uns um den Rest.')]
STEP_AFTER = ('After-Event-Service', 'Ihr möchtet euer Event noch einmal erleben oder braucht Mitschnitte für Marketing und Social Media? Auf Wunsch gibt es professionelle Aufnahmen eures Abends, perfekt für interne Highlights oder eure Außendarstellung.')

FAQ = _S['faq']  # 27 Fragen von der alten Seite
FAQ[3] = {'q': FAQ[3]['q'], 'a': 'Die Kosten hängen von Besetzung, Dauer und Veranstaltungsort ab. Die „ab“-Preise aller Pakete seht ihr direkt in unserem Anfrageformular. Danach erhaltet ihr ein individuelles Angebot für eure Feier.'}
FAQ_GENERAL, FAQ_BUSINESS, FAQ_WEDDING = FAQ[:12], FAQ[12:20], FAQ[20:27]

PROMISE = ['Professionelle Live-Musik', 'Flexible Besetzung', 'Reibungslose Organisation', 'Unvergessliche Atmosphäre']

OFFERS = {
 'hochzeiten': {
  'title': 'Hochzeitsband in Karlsruhe, Heidelberg, Stuttgart, Mannheim | ICONICS',
  'desc': 'Emotionale Live-Musik zur Trauung, Sektempfang, Dinner oder Party? ICONICS spielt als Duo, Trio oder Band. Finde heraus, ob euer Termin noch frei ist.',
  'eyebrow': 'Von der Trauung bis zur Party', 'h1': 'Deine Hochzeit', 'img': 'hochzeit-brautpaar',
  'intro': 'Mit ICONICS wird eure Hochzeit musikalisch unvergesslich. Ob gefühlvolle Balladen zur Trauung, entspannte Lounge-Musik zum Dinner oder eine mitreißende Party-Show: Wir sorgen in jedem Moment für die passende Stimmung und begleiten euren großen Tag mit einem maßgeschneiderten Musikkonzept.',
  'cards': [('Sektempfang', 'Beginnt eure Feier stilvoll: Mit Akustik-Arrangements schaffen wir die perfekte Atmosphäre für einen entspannten Empfang, bei dem sich eure Gäste auf den besonderen Tag einstimmen.', 'iconics-duo-gesang'),
            ('Trauung', 'Emotionale Musik für den schönsten Moment eures Lebens. Das ICONICS DUO begleitet eure Trauung mit gefühlvollen Interpretationen, live und mit Gänsehaut-Garantie.', 'hochzeit-trauung-duo'),
            ('Hochzeitsparty', 'Feiert ausgelassen mit der ICONICS BAND! Mit mitreißenden Hits und energiegeladener Performance verwandeln wir eure Party in eine Nacht, die euch und euren Gästen lange in Erinnerung bleibt.', 'iconics-party-tanz')],
  'adv': [('Jeder Moment mit Musik', 'Eure Hochzeit besteht aus vielen besonderen Momenten, und wir untermalen sie: Balladen zur Trauung, Lounge beim Dinner, Partyhits am Abend.'),
          ('Hauptberufliche Musiker', 'Unsere Band besteht aus erfahrenen Musikern, die auf großen Bühnen spielen und genau wissen, wie man euch und eure Gäste begeistert.'),
          ('Volle Tanzfläche', 'Mit den größten Hits der letzten Jahrzehnte und aktuellen Songs bringen wir alle Generationen zusammen, die Tanzfläche bleibt nie leer.'),
          ('Entspannt planen', 'Von der Songauswahl bis zur Technik kümmern wir uns um den musikalischen Part, damit ihr euren Tag sorgenfrei genießen könnt.'),
          ('Alles aus einer Hand', 'Technik, Licht oder Moderation? Wir stellen individuelle Pakete zusammen, abgestimmt auf eure Location und eure Wünsche.'),
          ('Erinnerungen für immer', 'Mit professionellen Mitschnitten oder Highlights für euer Hochzeitsvideo erlebt ihr eure Momente immer wieder.')],
  'faq': FAQ_WEDDING, 'after': False},
 'unternehmen': {
  'title': 'Live-Band für Firmenfeiern, Business Events, Tagungen & Galas | ICONICS',
  'desc': 'Professionelle Live-Band für dein Unternehmen: ICONICS spielt die größten Hits auf Firmenfeier, Messe, Jubiläum, Weihnachtsfeier oder Gala. Jetzt unverbindlich anfragen.',
  'eyebrow': 'Gala, Weihnachtsfeier, Jubiläum', 'h1': 'Dein Firmenevent', 'img': 'iconics-gala-buehne',
  'intro': 'ICONICS macht euer Firmenevent zu einem Erlebnis, über das man noch lange spricht. Unsere professionellen Musiker sorgen für erstklassigen Sound, ob dezente Lounge-Musik, stilvolle Dinner-Begleitung oder mitreißende Party-Show. Mit flexiblen Konzepten und reibungsloser Organisation.',
  'cards': [('Jubiläen', 'Feiert euer Firmenjubiläum mit ICONICS: Elegante Begleitung und mitreißende Hits schaffen eine Atmosphäre, die Kollegen und Gäste begeistert.', 'iconics-firmenevent-gala'),
            ('Tagungen & Messen', 'Ob dezente Hintergrundmusik oder energiegeladene Showeinlage: ICONICS setzt eure Veranstaltung in Szene und beeindruckt Gäste und Geschäftspartner.', 'iconics-team-keys'),
            ('Weihnachtsfeiern', 'Stimmungsvolle Klassiker und mitreißende Partyhits: ICONICS bringt festliche Stimmung und beste Unterhaltung auf eure Weihnachtsfeier.', 'iconics-band-neon')],
  'adv': [('Erstklassige Musiker', 'Erfahrene, hauptberufliche Musiker sorgen für erstklassigen Sound und eine mitreißende Show, abgestimmt auf euer Event.'),
          ('Individuell abgestimmt', 'Dezente Dinner-Musik, Lounge-Atmosphäre oder Party: Wir passen Repertoire, Lautstärke und Timing an euer Format an.'),
          ('Zuverlässig von A bis Z', 'Von der ersten Anfrage bis zur letzten Note arbeiten wir professionell und sorgen für einen stressfreien Ablauf.'),
          ('Mehr als Musik', 'Zusätzliche Musiker, Background-Sänger, Technik, Moderation oder Mitschnitte für Marketing und Social Media: alles möglich.'),
          ('Gäste, die schwärmen', 'Musik schafft Emotionen, und wir sorgen dafür, dass eure Gäste noch lange über diesen Abend sprechen.'),
          ('Eindruck, der bleibt', 'Eine professionelle Live-Band hebt euer Event auf das nächste Level, stilvoll und hochwertig, für Kunden, Partner und Team.')],
  'faq': FAQ_BUSINESS, 'after': True},
 'veranstaltungen': {
  'title': 'Partyband für Geburtstage, Vereinsfeste & private Feiern | ICONICS',
  'desc': 'Geburtstag, Vereinsfest, Stadtfest oder Charity-Event: ICONICS liefert die perfekte Live-Musik für jede Feier in Karlsruhe, Stuttgart und Umgebung. Jetzt anfragen.',
  'eyebrow': 'Geburtstag, Vereinsfest, Charity', 'h1': 'Dein Event', 'img': 'iconics-festival-buehne',
  'intro': 'ICONICS macht deine Feier zu einem unvergesslichen Erlebnis. Unsere professionellen Musiker sorgen für die passende Stimmung, ob dezente Hintergrundmusik, stimmungsvolle Abendbegleitung oder mitreißende Party-Show. Mit flexiblen Programmen und reibungsloser Organisation.',
  'cards': [('Geburtstage', 'Eine Geburtstagsparty, von der noch lange gesprochen wird: abwechslungsreiches Repertoire, energiegeladene Performance und echte Live-Emotion.', 'mickela-das-fest'),
            ('Vereinsfeste', 'Ob Sportverein, Kulturfest oder Gemeindeveranstaltung: Wir bringen Stimmung auf die Bühne und sorgen für ein Fest, das in Erinnerung bleibt.', 'iconics-vereinsfest-truck'),
            ('Charity-Events', 'Stilvolle, emotionale Musik für eine inspirierende Atmosphäre. Live-Musik macht eure Veranstaltung berührend und einzigartig.', 'mickela-neon-live')],
  'adv': [('Erstklassige Musiker', 'Erfahrene, hauptberufliche Musiker sorgen für erstklassigen Sound und eine mitreißende Show.'),
          ('Individuell abgestimmt', 'Ob Hintergrundmusik beim Essen oder Party bis spät in die Nacht: Wir passen uns eurer Feier an.'),
          ('Zuverlässig von A bis Z', 'Von der ersten Anfrage bis zur letzten Note arbeiten wir professionell und sorgen für einen stressfreien Ablauf.'),
          ('Mehr als Musik', 'Zusätzliche Musiker, Technik, Licht, Moderation oder Mitschnitte: Wir stellen das passende Paket für eure Feier zusammen.'),
          ('Gäste, die schwärmen', 'Musik schafft Emotionen, und wir sorgen dafür, dass eure Gäste noch lange über diesen Abend sprechen.'),
          ('Für jede Größe', 'Vom Duo für den kleinen Rahmen bis zur vollen Band für hunderte Gäste: Die Besetzung richtet sich nach eurer Feier.')],
  'faq': FAQ_GENERAL[:6], 'after': True},
}

CITIES = {
 'karlsruhe': {'name': 'Karlsruhe', 'img': 'iconics-das-fest-karlsruhe',
  'local_h': 'Karlsruhe ist unser Zuhause.',
  'local': 'ICONICS ist in Karlsruhe zu Hause. Für euch heißt das: kurze Wege, persönliche Vorgespräche und eine Band, die die Locations der Region kennt. Ob Trauung mit Blick aufs Schloss, Feier auf einem Weingut am Turmberg in Durlach oder Scheunenhochzeit im Umland: Wir bringen auf Wunsch die komplette Ton- und Lichttechnik mit und stimmen Aufbau und Ablauf direkt mit eurer Location ab.',
  'near': 'Durlach, Ettlingen, Bruchsal, Rastatt, Stutensee, Rheinstetten'},
 'mannheim': {'name': 'Mannheim', 'img': 'iconics-band-live-blau',
  'local_h': 'Mannheim: unsere musikalische Heimat.',
  'local': 'Mehrere ICONICS-Musiker haben an der Popakademie Baden-Württemberg und der Musikhochschule Mannheim studiert oder studieren dort noch. Die Stadt der Musik ist für uns deshalb mehr als ein Auftrittsort. Ob festlicher Saal in der Quadratestadt, Industrie-Location im Hafen oder Weingut an der Bergstraße: Wir spielen in der gesamten Rhein-Neckar-Region und sind von Karlsruhe aus schnell bei euch.',
  'near': 'Ludwigshafen, Heidelberg, Weinheim, Schwetzingen, Viernheim, Speyer'},
 'stuttgart': {'name': 'Stuttgart', 'img': 'iconics-buehne-licht',
  'local_h': 'Stuttgart: Weinberge, Schlösser, Stadtflair.',
  'local': 'Stuttgart verbindet Weinkultur, historische Schlösser und moderne Eventlocations, und für jede davon gibt es die passende Besetzung. Zur Trauung in den Weinbergen reicht oft unser Duo, für die Party im Festsaal kommt die volle Band. Wir kennen die Anforderungen größerer Locations, bringen bei Bedarf eigene Technik mit und stimmen uns mit Hochzeitsplanern und DJs ab.',
  'near': 'Esslingen, Ludwigsburg, Böblingen, Sindelfingen, Waiblingen, Leonberg'},
 'baden-baden': {'name': 'Baden-Baden', 'img': 'iconics-band-gala-anzug',
  'local_h': 'Baden-Baden: Eleganz trifft Schwarzwald.',
  'local': 'Grandhotels, Kurhaus, Lichtentaler Allee und der Schwarzwald direkt vor der Tür: Wer in Baden-Baden heiratet, legt Wert auf einen stilvollen Rahmen. Genau dafür ist ICONICS gemacht. Elegante Akustik-Sets für Empfang und Dinner, danach eine Party-Show, die den festlichen Rahmen sprengt. Von Karlsruhe aus sind wir in rund einer halben Stunde bei euch.',
  'near': 'Rastatt, Gaggenau, Bühl, Sinzheim, Iffezheim, Gernsbach'},
 'heidelberg': {'name': 'Heidelberg', 'img': 'iconics-band-outdoor',
  'local_h': 'Heidelberg: Romantik wie gemalt.',
  'local': 'Schloss, Alte Brücke, Neckar und Altstadt: Heidelberg ist eine Kulisse, die nach großer Musik verlangt. Bei historischen Locations mit besonderen Bedingungen klären wir Aufbau, Lautstärke und Ablauf vorab mit dem Haus, damit am Tag selbst alles sitzt. Ob Trauung im Grünen an der Bergstraße oder Party im Festsaal: Wir spielen drinnen wie draußen.',
  'near': 'Mannheim, Schwetzingen, Wiesloch, Leimen, Neckargemünd, Sinsheim'},
 'pforzheim': {'name': 'Pforzheim', 'img': 'iconics-band-see',
  'local_h': 'Pforzheim: Goldstadt am Tor zum Schwarzwald.',
  'local': 'Zwischen Enz, Nordschwarzwald und Kraichgau gibt es wunderschöne Orte zum Heiraten, von der Gartenlocation bis zum festlichen Saal. Pforzheim liegt nur rund eine halbe Stunde von unserem Zuhause in Karlsruhe entfernt, ihr bekommt also eine Band aus der Region, die eure Location gern vorab kennenlernt und den Abend mit euch Schritt für Schritt plant.',
  'near': 'Mühlacker, Calw, Bad Liebenzell, Neuenbürg, Bretten, Bad Wildbad'},
}

REGION = ['Karlsruhe', 'Stuttgart', 'Mannheim', 'Heidelberg', 'Baden-Baden', 'Pforzheim', 'Freiburg', 'Heilbronn', 'Ulm', 'Ludwigsburg', 'Esslingen', 'Tübingen', 'Reutlingen', 'Konstanz', 'Ludwigshafen', 'Speyer', 'Landau', 'Mainz', 'Kaiserslautern', 'Worms', 'Trier', 'Koblenz', 'München', 'Nürnberg', 'Augsburg', 'Würzburg']

# Anfrage-Formular: Pakete mit "ab"-Preis (price=None -> kein Preis anzeigen)
PACKAGES = [
    {'id': 'Duo', 'name': 'ICONICS DUO', 'desc': 'Gesang mit Gitarre oder Piano. Ideal für Trauung, Sektempfang und Dinner.', 'price': '1.400 €'},
    {'id': 'Trio', 'name': 'ICONICS TRIO', 'desc': 'Gesang, Keys/Gitarre und Drums. Mehr Fülle für Empfang, Dinner und Party.', 'price': '1.800 €'},
    {'id': 'Band', 'name': 'ICONICS BAND', 'desc': 'Die volle Partyband mit 5 bis 6 Musikern, inklusive Tontechnik. Ab 3 Sets immer in 6er-Besetzung.', 'price': '3.800 €'},
    {'id': 'Band + DJ', 'name': 'BAND + DJ PARTY', 'desc': 'Live-Band und DJ im Wechsel: Party ohne Pause bis in die Nacht, inklusive Tontechnik.', 'price': '4.700 €'},
    {'id': 'Beratung', 'name': 'Berate mich', 'desc': 'Ihr seid unsicher? Wir finden gemeinsam die passende Besetzung.', 'price': None},
]
# Preise vorläufig (Stand 02.12.2026), Steuerhinweis erst nach Prüfung final
PRICE_NOTE = 'Alle Preise sind „ab“-Preise zzgl. Anfahrt ab Karlsruhe. Das genaue Angebot hängt von Dauer, Ort und Extras ab.'
EXTRAS = ['Trauung', 'Sektempfang', 'Dinner-Musik', 'Late Night Session', 'Zusatzset', 'DJ', 'Lichttechnik', 'Geige', 'Cello', 'Saxofon']
BUDGETS = ['unter 2.000 €', '2.000 – 4.000 €', '4.000 – 6.000 €', 'über 6.000 €', 'Noch offen']
SOURCES = ['Google', 'Instagram', 'Empfehlung', 'Hochzeitsmesse', 'Live gesehen', 'Sonstiges']
URGENCY = 'Jetzt deinen Termin 2027 sichern'

# Besetzungen auf einen Blick (ohne Preise, für die Angebotsseiten)
LINEUPS = [
    ('DUO', '2 Musiker', 'Gesang mit Gitarre oder Piano', 'Trauung, Sektempfang, Dinner'),
    ('TRIO', '3 Musiker', 'Gesang, Keys/Gitarre, Drums', 'Empfang, Dinner, kleinere Party'),
    ('BAND', '5–6 Musiker', 'Volle Band, ab 3 Sets immer zu sechst', 'Hochzeitsparty, Firmenfeier, Gala'),
    ('BAND + DJ', 'Band & DJ', 'Live-Sets und DJ im Wechsel', 'Party ohne Pause bis spät in die Nacht'),
]
EXTENDED = ('Erweiterte Besetzung', 'Für längere Abende ab drei Sets spielen wir zu sechst, mit zusätzlichen Musikern aus unserem festen Team. So bleibt die Energie bis zum letzten Song oben.')

# Einzelne Musiker auf der Seite zeigen? (False = nur Mickela + Team)
SHOW_MEMBERS = False
LEADER = {'name': 'Mickela Löffel', 'role': 'Sängerin & Bandleaderin', 'img': 'mickela-loeffel-bandleaderin',
  'bio': 'Mickela ist das Gesicht und die Stimme von ICONICS, und bei jedem Auftritt live dabei. Sie hat an der Popakademie Baden-Württemberg Gesang und Songwriting studiert, stand als Halbfinalistin von „The Voice of Germany“ vor einem Millionenpublikum und spielte seither unter anderem im ZDF Fernsehgarten und auf Festivals wie „Das Fest“. Als Bandleaderin plant sie jedes Event persönlich mit euch, vom ersten Telefonat bis zum letzten Song.'}
TEAM_TEXT = 'Hinter ICONICS steht ein Team aus hauptberuflichen Musikern: ausgebildet an der Popakademie Baden-Württemberg, der Musikhochschule Mannheim und dem Drummers Institute, erprobt auf großen Bühnen, in TV-Produktionen und auf hunderten Events. Alle spielen mit derselben Setlist, denselben Arrangements und professionellem In-Ear- und Click-System. So klingt ICONICS bei jedem Auftritt nach ICONICS.'
TEAM_POINTS = ['Hauptberufliche Profimusiker', 'Ausbildung an Popakademie, Musikhochschule & Drummers Institute', 'Eingespielte Arrangements mit Click und In-Ear', 'Mickela ist bei jedem Auftritt live dabei']
TEAM_NOTE = 'Je nach Termin und Besetzung spielen wir mit festen Musikern aus unserem Team. Wer bei euch spielt, steht in eurem Angebot.'
TEAM_PHOTOS = [('iconics-band-buehne-publikum', 'ICONICS mit Publikum nach der Show'), ('iconics-team-drums', 'Schlagzeug bei ICONICS live'), ('iconics-team-bass-live', 'Bass bei ICONICS live'),
               ('iconics-team-keys', 'Keys bei ICONICS live'), ('iconics-team-gitarre', 'Gitarre bei ICONICS live')]

# Hauptmenü nach Kundenfragen: (Label, [(Titel, Erklärzeile, Link)])
MENU = [
    ('Für dein Event', [
        ('Hochzeit', 'Von der Trauung bis zur Party', 'hochzeiten/'),
        ('Firmenfeier', 'Gala, Weihnachtsfeier, Jubiläum', 'unternehmen/'),
        ('Geburtstag & Feste', 'Privatfeier, Vereinsfest, Charity', 'veranstaltungen/'),
        ('Band in deiner Region', 'Karlsruhe, Mannheim, Stuttgart & mehr', 'hochzeitsband-karlsruhe/'),
    ]),
    ('Hör rein', [
        ('Videos & Hörbeispiele', 'So klingt ICONICS live', 'musik/'),
        ('Setlist', 'Über 60 Hits zum Durchsuchen', 'musik/#setlist'),
        ('Live-Fotos', 'Bühne, Gala, Festival', 'band/#team'),
    ]),
    ('So arbeiten wir', [
        ('Mickela & Team', 'Bandleaderin und Profimusiker', 'band/'),
        ('Ablauf in 3 Schritten', 'Von der Anfrage bis zum letzten Song', 'kontakt/#ablauf'),
        ('Bewertungen', 'Was Paare und Firmen sagen', '#bewertungen'),
        ('Häufige Fragen', 'Technik, Dauer, Platz, Kosten', 'faq/'),
    ]),
    ('Pakete & Besetzung', [
        ('ICONICS DUO', 'Trauung, Sektempfang, Dinner', 'pakete/#duo'),
        ('ICONICS TRIO', 'Empfang, Dinner, kleinere Party', 'pakete/#trio'),
        ('ICONICS BAND', 'Die volle Partyband, 5 bis 6 Musiker', 'pakete/#band'),
        ('BAND + DJ', 'Party ohne Pause bis spät', 'pakete/#band-dj'),
    ]),
]
CHIPS = ['The Voice of Germany', 'Das Fest Karlsruhe', '5-Sterne-Bewertungen auf Google']
USPS = [('Rückruf in 24 Stunden', 'Persönlich, nicht per Bot'), ('Vom Duo bis Band + DJ', 'Die Besetzung, die zu euch passt'), ('Inklusive Tontechnik', 'Ihr kümmert euch um nichts')]
PAINS = [('Keine Band, die nur Songs abspielt', 'Ihr wollt Musiker, die den Raum lesen und spüren, wann es Zeit für die Tanzfläche ist.'),
         ('Volle Tanzfläche, von 20 bis 80', 'Eure Gäste sind bunt gemischt. Die Musik soll alle mitnehmen, nicht nur eine Generation.'),
         ('Sich um nichts kümmern müssen', 'Technik, Ablauf, Absprachen mit Location und DJ: Das soll einfach laufen.'),
         ('Ein Abend, über den man spricht', 'Eure Gäste sollen noch Wochen später davon erzählen.')]
HOME_FAQ = [3, 0, 7, 9, 6]

# ---- Kurzfassungen (Dez 2026): weniger Text auf Kundenseiten, eigene Sprache ----
STEPS = [('Anfrage', 'Ihr schickt uns Datum, Ort und Anlass. Wir rufen innerhalb von 24 Stunden zurück.'),
         ('Planung', 'Wir klären Besetzung, Ablauf, Technik und eure Wunschsongs.'),
         ('Euer Abend', 'Wir bauen auf, machen Soundcheck und spielen. Ihr feiert.')]
STEP_AFTER = ('Danach', 'Auf Wunsch bekommt ihr Mitschnitte und Fotos vom Abend.')

OFFERS['hochzeiten'].update({
  'intro': 'Zur Trauung im Duo, beim Dinner leise im Hintergrund, nachts mit voller Band auf der Tanzfläche. Wir begleiten euren Tag so, wie ihr ihn euch vorstellt.',
  'cards': [('Sektempfang', 'Akustische Songs, während eure Gäste anstoßen und ankommen.', 'iconics-duo-gesang'),
            ('Trauung', 'Emotionale Musik mit Gänsehaut-Garantie. Euer Lied zum Einzug, live gesungen, in Kirche, Standesamt oder Garten.', 'hochzeit-trauung-duo'),
            ('Party', 'Die volle Band, bis die Tanzfläche um zwei Uhr immer noch voll ist.', 'iconics-party-tanz')],
  'adv': [('Ein Ansprechpartner', 'Mickela plant euren Tag persönlich mit euch, vom ersten Anruf bis zum letzten Song.'),
          ('Für alle Generationen', 'Von ABBA bis Taylor Swift. Oma tanzt, eure Freunde auch.'),
          ('Wir kümmern uns um die Technik', 'Ton, Aufbau und Absprache mit der Location übernehmen wir.')]})
OFFERS['unternehmen'].update({
  'intro': 'Dezent beim Empfang, unaufdringlich beim Dinner, danach eine Party, über die das Team noch lange spricht. Wir passen Lautstärke, Programm und Timing an euren Ablauf an.',
  'cards': [('Jubiläum & Gala', 'Ein festlicher Rahmen für Kunden, Partner und Team.', 'iconics-firmenevent-gala'),
            ('Tagung & Messe', 'Hintergrundmusik oder ein kurzes Live-Set zwischen den Programmpunkten.', 'iconics-team-keys'),
            ('Weihnachtsfeier', 'Erst Klassiker zum Essen, dann Partyhits bis spät.', 'iconics-band-gold-buehne')],
  'adv': [('Pünktlich und verlässlich', 'Feste Zeiten, klare Absprachen, eine Rechnung für eure Buchhaltung.'),
          ('Passend zum Programm', 'Wir spielen leise, wenn geredet wird, und laut, wenn gefeiert wird.'),
          ('Gespielt für', 'Unter anderem TSG Hoffenheim und Sparkasse.')]})
OFFERS['veranstaltungen'].update({
  'intro': 'Runder Geburtstag, Vereinsfest oder Charity-Abend: Vom Duo im Wohnzimmer bis zur Band auf der Festbühne spielen wir, was zu eurer Feier passt.',
  'cards': [('Geburtstag', 'Eure Lieblingssongs live, ein Set oder bis zum Morgen.', 'mickela-das-fest'),
            ('Vereinsfest', 'Von der Truck-Bühne bis zum Festzelt, mit eigener Technik.', 'iconics-vereinsfest-truck'),
            ('Charity', 'Ruhige Songs zum Programm, Stimmung zum Ausklang.', 'mickela-neon-live')],
  'adv': [('Jede Größe', 'Vom Duo für 30 Gäste bis zur Band für mehrere hundert.'),
          ('Eigene Technik', 'Wir bringen Ton mit und brauchen nur Strom und Platz.'),
          ('Kurzfristig möglich', 'Ruft an, wenn es eilt. Oft finden wir noch einen Weg.')]})
PAINS = [('Keine Band, die nur abspielt', 'Ihr wollt Musiker, die merken, wann es Zeit für die Tanzfläche ist.'),
         ('Alle sollen tanzen', 'Von 20 bis 80, nicht nur eine Generation.'),
         ('Keine Arbeit für euch', 'Technik, Ablauf und Absprachen laufen über uns.'),
         ('Ein Abend, über den man spricht', 'Auch Wochen später noch.')]
for f in FAQ:
    f['q'] = f['q'].replace('Wieviele', 'Wie viele').replace('Wieviel', 'Wie viel')
CITY_FAQ = [FAQ_WEDDING[i] for i in (0, 5, 6)]

# FAQ neu geschrieben (Dez 2026): kurz, "ihr", keine unbelegten Behauptungen
_F = [
 ('Wie lange spielt eine Band auf Events?', 'Das richtet sich nach eurem Ablauf. Meist spielen wir mehrere Sets mit kurzen Pausen dazwischen. Ab drei Sets sind wir immer zu sechst auf der Bühne.'),
 ('Was macht eine gute Live-Band aus?', 'Sie spielt sauber, liest das Publikum und hält die Tanzfläche voll, ohne dass ihr euch um etwas kümmern müsst. Hört am besten in unsere Videos rein und lest die Bewertungen.'),
 ('Wie finde ich die passende Band für meine Veranstaltung?', 'Hört euch Live-Mitschnitte an, nicht nur Studioaufnahmen. Fragt nach Referenzen und klärt früh, wer euer Ansprechpartner ist. Bei uns ist das Mickela persönlich.'),
 ('Was kostet eine professionelle Live-Band?', 'Das hängt von Besetzung, Dauer und Ort ab. Die „ab“-Preise aller Pakete seht ihr im Anfrageformular. Danach bekommt ihr ein Angebot für eure Feier.'),
 ('Live-Band oder DJ, was ist besser?', 'Eine Band schafft Momente, die ein DJ nicht schafft. Ein DJ spielt dafür ohne Pause. Mit unserem Paket Band + DJ habt ihr beides im Wechsel.'),
 ('Welche Musikrichtungen spielt ICONICS?', 'Pop, Rock, Disco, Soul und aktuelle Charts, von den 70ern bis heute. Die komplette Setlist findet ihr auf der Musikseite.'),
 ('Kann die Band flexibel in der Besetzung spielen?', 'Ja. Wir spielen als Duo, Trio, volle Band mit 5 bis 6 Musikern oder als Band + DJ. Auf Wunsch kommen Geige, Cello oder Saxofon dazu.'),
 ('Was muss ich als Veranstalter bereitstellen?', 'Strom, genug Platz und, wenn möglich, einen Raum zum Umziehen. Die Tontechnik bringen wir mit.'),
 ('Wie weit reist ICONICS für Auftritte?', 'Überall in Deutschland. Wir kommen aus Karlsruhe, die Anfahrt berechnen wir ab dort und weisen sie in eurem Angebot offen aus.'),
 ('Wann sollte ich eine Live-Band buchen?', 'Für Hochzeiten und Sommertermine am besten 6 bis 12 Monate vorher. Für Firmenfeiern reichen oft ein paar Monate. Fragt trotzdem auch kurzfristig an.'),
 ('Bietet ICONICS auch Moderation oder Ansagen an?', 'Ja, kurze Ansagen übernehmen wir gern, zum Beispiel zum Eröffnungstanz oder zum Buffet. Wir stimmen uns dafür mit eurer Hochzeitsplanung oder dem DJ ab.'),
 ('Kann ICONICS auch die Technik bereitstellen?', 'Ja. Die Tontechnik ist in den Paketen enthalten. Licht bieten wir als Extra an.'),
 ('Ist ICONICS für Business-Events geeignet?', 'Ja. Wir spielen auf Firmenfeiern, Galas, Jubiläen, Messen und Weihnachtsfeiern, unter anderem für TSG Hoffenheim und Sparkasse.'),
 ('Wie passt sich die Band an das Eventformat an?', 'Beim Empfang leise und im Hintergrund, beim Dinner ruhig, zur Party laut. Programm, Lautstärke und Zeiten stimmen wir vorher mit euch ab.'),
 ('Erhalte ich eine Rechnung für meine Buchhaltung?', 'Ja, ihr bekommt eine ordentliche Rechnung mit allen nötigen Angaben.'),
 ('Erhalte ich ein Angebot vor der Buchung?', 'Ja. Nach eurer Anfrage bekommt ihr ein unverbindliches Angebot mit Besetzung, Technik, Anfahrt und Extras.'),
 ('Wie groß sollte eine Band für Firmenfeiern sein?', 'Für einen Empfang reicht oft ein Duo oder Trio. Für eine Party mit vielen Gästen empfehlen wir die volle Band. Wir beraten euch gern.'),
 ('Spielt ICONICS auch für internationale Gäste?', 'Ja. Der Großteil unseres Repertoires ist englischsprachig und international bekannt.'),
 ('Gibt es Referenzen von Firmenkunden?', 'Ja, unter anderem TSG Hoffenheim und Sparkasse. Weitere Referenzen schicken wir euch auf Anfrage.'),
 ('Arbeitet ICONICS mit Eventagenturen zusammen?', 'Ja. Wir stimmen Ablauf, Technik und Zeiten direkt mit Agentur, Location und Technikern ab.'),
 ('Welche Musik spielt eine Hochzeitsband?', 'Zur Trauung ruhige, persönliche Songs, beim Sektempfang und Dinner entspannte Akustikmusik, abends Partyhits quer durch die Jahrzehnte. Die Setlist findet ihr auf der Musikseite.'),
 ('Kann die Band auch zum Hochzeitstanz spielen?', 'Ja. Auf Wunsch studieren wir euren Song ein und spielen ihn live.'),
 ('Ist Live-Musik auch in der Kirche möglich?', 'Ja. Für Kirche und freie Trauung eignet sich unser Duo besonders gut, weil es mit wenig Technik auskommt.'),
 ('Wie groß sollte eine Hochzeitsband sein?', 'Zur Trauung und zum Sektempfang reicht meist ein Duo. Für die Party empfehlen wir die volle Band. Viele Paare kombinieren beides.'),
 ('Geht die Band auf Musikwünsche ein?', 'Ja. Eure Wunschsongs besprechen wir vorher. Spontane Wünsche am Abend versuchen wir möglich zu machen.'),
 ('Wie viele Sets spielt die Band auf einer Hochzeit?', 'Das richtet sich nach eurem Ablauf. Ab drei Sets spielen wir immer zu sechst. Den genauen Plan machen wir gemeinsam.'),
 ('Wie viel Platz braucht eine Hochzeitsband?', 'Das hängt von der Besetzung ab. Ein Duo braucht wenig Platz, für die volle Band klären wir die Fläche vorher mit eurer Location.'),
]
FAQ[:] = [{'q': q, 'a': a} for q, a in _F]
FAQ_GENERAL, FAQ_BUSINESS, FAQ_WEDDING = FAQ[:12], FAQ[12:20], FAQ[20:27]
CITY_FAQ = [FAQ_WEDDING[i] for i in (0, 5, 6)]
OFFERS['hochzeiten']['faq'] = FAQ_WEDDING; OFFERS['unternehmen']['faq'] = FAQ_BUSINESS; OFFERS['veranstaltungen']['faq'] = FAQ_GENERAL[:6]

# Nur noch echte Google-Bewertungen über ICONICS (Duo-Bewertungen mit Nico entfernt, Dez 2026)
TESTIMONIALS = [t for t in TESTIMONIALS if 'Nico' not in t['text']]
for t in TESTIMONIALS:
    t['tag'] = t['tag'].replace(' · Google', '').replace('Google', '').strip() or 'Feier'
REVIEW_ORDER = ['Tim Zeller', 'Chiara Rinck', 'Stefan Happich', 'Melissa B.', 'Phil Do', 'Annika Pierce-Saunderson']
REVIEW_ORDER_WEDDING = ['Tim Zeller', 'Melissa B.', 'Chiara Rinck', 'Annika Pierce-Saunderson', 'Stefan Happich', 'Phil Do']

# Kurzzitate wie bei Google (wörtlich aus den Bewertungen)
SHORT = {
 'Tim Zeller': 'Die Band ist perfekt aufeinander abgestimmt, hat sichtlich Spaß am Spielen und steckt damit das ganze Publikum an.',
 'Chiara Rinck': 'Diese Band weiß einfach, wie man einen Abend unvergesslich macht.',
 'Stefan Happich': 'Schon mit dem ersten Lied haben sie uns in ihren Bann gezogen.',
 'Melissa B.': 'Die Musiker sind … unglaublich sympathisch und bereichern jede Feier.',
 'Phil Do': 'Die Stimmen, die Musiker, die Atmosphäre … eine absolute Spitzenband.',
 'Annika Pierce-Saunderson': 'Verbreiten gute Laune, die Sängerin verbreitet eine Hammer Stimmung!',
}
GOOGLE_RATING = ('5,0', 7)  # Stand 21.12.2026
REVIEW_CONTEXT = {'Tim Zeller': 'Mehrfach gebucht · Partyband', 'Chiara Rinck': 'ICONICS GALA 2026', 'Stefan Happich': 'Geburtstag · Band mit Zusatzset',
                  'Melissa B.': 'Feier', 'Phil Do': 'ICONICS GALA 2026', 'Annika Pierce-Saunderson': 'Konzert'}
SHORT['Stefan Happich'] = '[…] Vom Aufbau über Soundcheck war alles reibungslos. […] Schon mit dem ersten Lied haben sie uns in ihren Bann gezogen. […]'
SHORT['Tim Zeller'] = '[…] Gerade Mickela, die Lead-Sängerin, ist für mich ein echter Star. […] Die Band ist perfekt aufeinander abgestimmt, hat sichtlich Spaß am Spielen und steckt damit das ganze Publikum an.'
SHORT['Chiara Rinck'] = 'Was für ein Abend! […] Tolle Live-Musik, mega Stimmung und einfach richtig gute Vibes. Diese Band weiß einfach, wie man einen Abend unvergesslich macht.'

# FAQ-Preise automatisch aus PACKAGES (Preise nur an einer Stelle pflegen)
_pp = ', '.join(f"{p['id']} ab {p['price']}" for p in PACKAGES if p['price'])
FAQ[3]['a'] = f"Das hängt von Besetzung, Dauer und Ort ab. Unsere Richtwerte: {_pp}. Die Band spielt mit 5 bis 6 Musikern, Tontechnik ist bei Band und Band + DJ inklusive. Dazu kommt die Anfahrt ab Karlsruhe. Nach eurer Anfrage bekommt ihr ein genaues Angebot."

# Set-Länge und Veranstalter-Leistungen (Stand 21.12.2026)
FAQ[0]['a'] = 'Ein Set dauert bei uns üblicherweise 45 Minuten, auf Wunsch verlängern wir es auf eine Stunde. Wie viele Sets ihr braucht, richtet sich nach eurem Ablauf. Ab drei Sets spielen wir immer zu sechst.'
FAQ[25]['a'] = 'Das richtet sich nach eurem Ablauf. Ein Set dauert üblicherweise 45 Minuten, auf Wunsch eine Stunde. Ab drei Sets spielen wir immer zu sechst. Den genauen Plan machen wir gemeinsam.'
FAQ[7]['a'] = 'Für die volle Band braucht ihr eine ebene Spielfläche von etwa 5 × 4 Metern, zwei separat abgesicherte 230-V-Stromanschlüsse in Bühnennähe und eine Zufahrt zum Ausladen. Wir bauen rund zwei Stunden vor Beginn auf. Für den Abend freuen wir uns über Verpflegung und Getränke für die Musiker. Die genauen Anforderungen bekommt ihr mit unserem Technik-Rider.'
FAQ[8]['a'] = 'Wir nehmen Anfragen von überall an, in ganz Deutschland und auch im Ausland. Zuletzt haben wir zum Beispiel auf Fuerteventura gespielt. Die Anfahrt berechnen wir ab Karlsruhe und weisen sie in eurem Angebot offen aus.'

# Moderation (Stand 22.12.2026)
FAQ[10]['q'] = 'Bietet ICONICS auch Moderation an?'
FAQ[10]['a'] = 'Ja. Mickela könnt ihr auch als Moderatorin buchen. Sie führt durch euren Abend, kündigt Programmpunkte, Reden und Überraschungen an und hält den Ablauf zusammen, auf Hochzeiten genauso wie auf Firmenfeiern und Galas. Den Ablauf stimmen wir vorher mit euch, eurer Hochzeitsplanung oder Agentur ab.'
EXTRAS = EXTRAS + ['Moderation']

# Hochzeit im Ausland
MENU[0][1].insert(3, ('Hochzeit im Ausland', 'Destination Wedding, Fuerteventura & mehr', 'hochzeitsband-ausland/'))
AUSLAND = {
 'h1': 'Eure Hochzeitsband für die Hochzeit im Ausland',
 'lead': 'Ihr heiratet am Meer, in den Bergen oder in der Toskana und wollt trotzdem eine Band, die eure Sprache spricht? ICONICS reist mit. Vom Duo im Handgepäck bis zur vollen Partyband.',
 'local_h': 'Eure Band reist mit.',
 'local': 'Bei einer Hochzeit im Ausland ist vieles neu: die Location, die Dienstleister vor Ort, oft auch die Sprache. Mit ICONICS habt ihr eine Band, die eure Gäste kennt, deutsche und internationale Hits spielt und Absprachen mit euch auf Deutsch macht. Wir haben schon auf Fuerteventura gespielt und nehmen Anfragen aus ganz Europa und darüber hinaus an.',
 'cards': [
  ('Duo: leicht zu reisen', 'Gesang und Gitarre oder Piano, mit kompakter Technik. Ideal für Trauung, Sektempfang und Dinner am Strand oder auf der Finca.', 'hochzeit-trauung-duo'),
  ('Volle Band für die Party', '5 bis 6 Musiker für eine Party wie zu Hause. Technik bringen wir mit oder mieten sie vor Ort bei einem Partner, je nachdem, was günstiger ist.', 'iconics-party-tanz'),
  ('Ein Ansprechpartner', 'Mickela plant mit euch Ablauf, Songs und Technik und stimmt sich mit Location und Weddingplanner vor Ort ab.', 'mickela-loeffel-kontakt'),
 ],
}
AUSLAND_FAQ = [
 {'q': 'Spielt ICONICS auch auf Hochzeiten im Ausland?', 'a': 'Ja. Wir nehmen Anfragen von überall an und haben zum Beispiel schon auf Fuerteventura gespielt. Ob Mallorca, Italien, Österreich oder die Kanaren: Schreibt uns euer Datum und eure Location.'},
 {'q': 'Welche Kosten kommen bei einer Hochzeit im Ausland dazu?', 'a': 'Zur Gage kommen Anreise, Unterkunft und Verpflegung für die Musiker. Alles steht einzeln und transparent in eurem Angebot, damit ihr genau wisst, wofür ihr zahlt.'},
 {'q': 'Bringt ihr die Technik mit?', 'a': 'Beim Duo nehmen wir die Technik meist im Flugzeug mit. Für die volle Band mieten wir Ton und Licht oft bei einem Partner vor Ort. Das ist günstiger und spart Gepäck. Wir kümmern uns um die Absprache.'},
 {'q': 'Welche Besetzung empfehlt ihr für eine Hochzeit im Ausland?', 'a': 'Für Trauung, Sektempfang und Dinner reicht oft das Duo, das reist am leichtesten. Wenn ihr eine richtige Party wollt, lohnt sich die volle Band. Wir beraten euch gern, was zu eurem Budget passt.'},
 {'q': 'Wie früh sollten wir anfragen?', 'a': 'So früh wie möglich, am besten 9 bis 12 Monate vorher. Dann lassen sich Flüge und Unterkünfte günstig planen.'},
]
FAQ[2]['a'] = 'Hört euch Live-Mitschnitte an, nicht nur Studioaufnahmen, und fragt nach Referenzen. Achtet außerdem darauf, ob ihr eine feste Band bucht oder über eine Agentur vermittelt werdet. Bei Agenturen steht oft erst kurz vorher fest, welche Musiker kommen, und ein Teil eures Budgets geht an die Vermittlung. ICONICS bucht ihr direkt: ein eingespieltes Team, ein fester Sound und mit Mickela eine Ansprechpartnerin von der ersten Anfrage bis zum letzten Song. Ihr wisst also genau, was ihr bekommt.'
