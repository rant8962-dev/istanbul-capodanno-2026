# -*- coding: utf-8 -*-
import json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from places import PLACES, place_url, dir_url
from content import CHECKLIST, DAYS, HOTEL_MSG, TEL

E = lambda s: html.escape(s, quote=True)
EXT = 'target="_blank" rel="noopener"'
MODE_IT = {'walking': 'a piedi', 'transit': 'mezzi', 'driving': 'auto'}

def tel_href(n): return 'tel:' + n.replace(' ', '')

def link(l):
    k = l[0]
    if k == 'p':
        key = l[1]; label = l[2] if len(l) > 2 else PLACES[key][0]
        return f'<a class="chip" href="{E(place_url(key))}" {EXT}>📍 {E(label)}</a>'
    if k == 'd':
        _, o, d, mode, label = l
        return f'<a class="chip chip-dir" href="{E(dir_url(o, d, mode))}" {EXT}>➤ {E(label)}</a>'
    if k == 'u':
        return f'<a class="chip" href="{E(l[1])}" {EXT}>↗ {E(l[2])}</a>'
    if k == 'tel':
        n = TEL[l[1]]
        return f'<a class="chip" href="{tel_href(n)}">📞 {E(n)}</a>'
    if k == 'mail':
        return f'<a class="chip" href="mailto:{E(l[1])}">✉️ {E(l[1])}</a>'
    if k == 'a':
        return f'<a class="chip chip-in" href="{E(l[1])}">↓ {E(l[2])}</a>'
    raise ValueError(l)

def links(ls):
    return f'<div class="links">{"".join(link(l) for l in ls)}</div>' if ls else ''

def badge(b):
    if not b: return ''
    return f'<span class="badge b-{b[1]}">{E(b[0])}</span>'

def stop(s):
    alt = f'<span class="alt">{E(s["alt"])}</span>' if s.get('alt') else ''
    move = f'<p class="move">{E(s["move"])}</p>' if s.get('move') else ''
    note = f'<p class="note">{E(s["note"])}</p>' if s.get('note') else ''
    cls = ' stop-opt' if s.get('optional') else ''
    return (f'<li class="stop{cls}"><div class="st-time">{E(s["t"])}{alt}</div><div class="st-body">'
            f'<p class="st-title">{E(s["title"])} {badge(s.get("badge"))}</p>{move}{note}{links(s.get("links", []))}</div></li>')

def day(d):
    img = (f'<img src="{d["img"]}" alt="{E(d["alt"])}" loading="lazy" width="1000" height="560">' if d.get('img') else '')
    stops = ''.join(stop(s) for s in d['stops'])
    var = ''
    if d.get('variant'):
        v = d['variant']
        var = (f'<details class="variant" data-key="var-{d["id"]}"><summary>{E(v["title"])}</summary>'
               f'<ol class="stops">{"".join(stop(s) for s in v["stops"])}</ol></details>')
    tips = ''
    if d.get('tips'):
        tips = ('<div class="tips"><p class="k">Da sapere</p><ul>' + ''.join(f'<li>{E(t)}</li>' for t in d['tips']) +
                '</ul>' + links(d.get('tiplinks', [])) + '</div>')
    return (f'<article class="day" id="{d["id"]}">{img}<div class="day-in">'
            f'<details class="day-det" open data-key="day-{d["id"]}"><summary><span class="day-date">{E(d["date"])}</span>'
            f'<span class="day-title">{E(d["title"])}</span></summary>'
            f'<p class="intro">{E(d["intro"])}</p><ol class="stops">{stops}</ol>{var}{tips}</details></div></article>')

def task(c):
    due = ''
    if c['scadenza']:
        due = f'<span class="badge b-due">{E(c["quando"])}</span>'
    prio = c['prio']
    pcls = {'Obbligatorio': 'b-must', 'Consigliato': 'b-soft', 'Facoltativo': 'b-opt', 'Fatto': 'b-ok', 'In sospeso': 'b-warn'}[prio]
    body = ''
    if c.get('orario'):
        body += f'<div class="when"><p><strong>Orario consigliato:</strong> {E(c["orario"])}</p>'
        if c.get('perche'): body += f'<p><strong>Perché:</strong> <span class="dim">{E(c["perche"])}</span></p>'
        body += '</div>'
    det = c.get('dettagli', '')
    detl = links(c.get('links', []))
    if det or detl:
        body += (f'<details data-key="task-{c["id"]}"><summary>Dettagli</summary><p class="detail">{E(det)}</p>{detl}</details>')
    return (f'<li class="task" data-id="{c["id"]}" data-base="{1 if c["fatto"] else 0}">'
            f'<button class="check" type="button" aria-label="Segna come fatta: {E(c["voce"])}" aria-pressed="false"></button>'
            f'<div class="task-body"><p class="task-title">{E(c["voce"])}</p><div class="badges">{due}<span class="badge {pcls}">{E(prio)}</span>'
            f'<span class="badge b-local" hidden>modificata qui</span></div>{body}</div></li>')

def card(title, status, lines, foot='', cls=''):
    st = f'<span class="badge {status[1]}">{E(status[0])}</span>' if status else ''
    lis = ''.join(f'<li>{l}</li>' for l in lines)
    return f'<div class="card {cls}"><div class="card-head"><h3>{title}</h3>{st}</div><ul class="lines">{lis}</ul>{foot}</div>'

def foot(ls): return f'<div class="card-foot">{links(ls)}</div>' if ls else ''

# ---------------- sections ----------------
def sec_prenotazioni():
    c = []
    c.append(card('✈️ Voli Turkish Airlines', ('Prenotati', 'b-ok'), [
        '<b>Andata TK1896</b> · gio 31/12 · Malpensa T1 14:35 → Istanbul IST 19:30',
        '<b>Ritorno TK1895</b> · lun 4/1 · Istanbul IST 12:15 → Malpensa 13:10',
        'Diretti, Economy · solo bagaglio a mano 8 kg a testa · orari locali di ciascun aeroporto',
        'Codici di prenotazione nell\'app Turkish Airlines']), )
    c[-1] = c[-1].replace('</ul>', '</ul>' + foot([('u', 'https://www.turkishairlines.com/', 'turkishairlines.com'), ('p', 'mxp'), ('p', 'ist')]), 1)
    c.append(card('🛏️ Hotel Ibrahim Pasha, Sultanahmet', ('Prenotato · si paga in struttura', 'b-ok'), [
        'Terzihane Sokak 7, Sultanahmet, Fatih, Istanbul',
        'Deluxe Double Room con colazione, via Booking.com',
        'Check-in gio 31/12 · check-out lun 4/1 entro le 12:00',
        '<b>Cancellazione gratuita fino al 28/12 alle 23:59 ora di Istanbul</b> (21:59 italiana), poi penale della prima notte',
        'Sconto per pagamento in contanti in struttura: confermato anche per la prenotazione Booking.com'],
        foot([('tel', 'hotel'), ('p', 'hotel')])))
    c.append(card('🚗 Parcheggio Malpensa · Planet Parking (Parkos)', ('Prenotato e pagato', 'b-ok'), [
        'Via del Gregge 19, Lonate Pozzolo',
        '<b>Ingresso 31/12 alle 11:30 · uscita 4/1 entro le 14:30</b>',
        'Navetta di circa 5 minuti per il Terminal 1; lasciare le chiavi, tenere il biglietto del totem',
        'Cancellazione gratuita fino a 24 ore prima dell\'arrivo'],
        foot([('p', 'planet'), ('d', 'planet', 'mxp', 'driving', 'Parcheggio → T1')])))
    c.append(card('🚐 Transfer aeroporto con l\'hotel', ('Confermato · 140 €', 'b-ok'), [
        'Confermato dall\'hotel il 19/12 (Ilkay, via Booking): 70 € a tratta, sul conto della camera, si paga al check-out',
        '<b>Andata 31/12</b>, TK1896 arrivo 19:30: usciti dal terminal, all\'esterno del <b>Gate 13</b> cercate il cartello <b>"B&amp;M"</b>. Il referente chiama l\'autista e vi accompagna in ascensore al secondo piano del parcheggio (10–15 minuti)',
        '<b>Ritorno 4/1</b>, TK1895 alle 12:15: <b>pick-up in hotel alle 08:15</b> (auto pronta 4 ore prima del volo)',
        'Problemi: WhatsApp o telefono dell\'hotel +90 212 518 0394'],
        foot([('tel', 'hotel'), ('d', 'hotel', 'ist', 'driving', 'Hotel → IST')])))
    c.append(card('🍽️ Cena 2/1 · Ali Ocakbaşı Karaköy', ('Confermata · 20:30', 'b-ok'), [
        'Sabato 2 gennaio alle 20:30, 2 persone · grill, Bib Gourmand (conferma anche via WhatsApp)',
        'Nessuna caparra, nessuna garanzia carta, nessuna penale di cancellazione',
        'Il tavolo viene tenuto 15 minuti: arrivate puntuali'],
        foot([('tel', 'ali'), ('p', 'ali'), ('u', 'https://www.aliocakbasi.com/rezervasyon-yap', 'aliocakbasi.com')])))
    c.append(card('🍽️ Cena 3/1 · Serica annullata', ('Da scegliere', 'b-warn'), [
        'Prenotazione di domenica 3 gennaio alle 20:30 annullata il 19/12',
        'Il mio consiglio per la cena di saluto: Balıkçı Sabahattin, a 5 minuti dall\'hotel. Alternative in Dove mangiare'],
        foot([('tel', 'sabahattin'), ('p', 'sabahattin'), ('a', '#mangiare', 'Dove mangiare')])))
    c.append(card('🍽️ Cena del 31/12 · niente prenotazione', ('Deciso', 'b-ok'), [
        'Pasto in aereo e, se serve, un döner al volo vicino all\'hotel',
        'Hocapaşa Sokak, Hafız Mustafa (24 ore) o Khorasani (fino alle 2:00)'],
        foot([('p', 'hocapasa'), ('p', 'hafiz'), ('p', 'khorasani')])))
    c.append(card('♨️ Hamam Cağaloğlu · 1/1 ~18:00', ('Facoltativo · aggiunta', 'b-opt'), [
        'Aggiunta facoltativa al programma, non prenotata: The Istanbul Dream 45 min, 95 € a persona (190 € in due)',
        'Sezioni separate uomini/donne · acconto 50% · cancellazione almeno 48 ore prima',
        'Prenotare entro il 27/12, se lo volete'],
        foot([('tel', 'hamam'), ('u', 'https://cagalogluhamami.com.tr/en/reservation', 'Prenotazione'), ('p', 'hamam')]), cls='card-opt'))
    msg = ''
    return ('<section id="prenotazioni"><h2>Prenotazioni</h2><p class="sub">Voli, hotel, transfer, parcheggio e la cena del 2 gennaio sono confermati. '
            'Da scegliere: cena del 3. Orari locali.</p><div class="grid2">' + ''.join(c) + '</div>' + msg + '</section>')

def sec_biglietti():
    t = []
    t.append(card('🎟️ Topkapı + Harem + Santa Irene', ('✓ Presi · 2 persone', 'b-ok'), [
        '<b>Sabato 2/1 alle 09:00</b> (09:00–12:30) · visita di circa 3–3,5 ore, Harem per primo',
        'Comprati il 19/12 sul sito ufficiale: 5.500 TL in totale, validi dal 1/1 al 31/3/2027. QR nell\'email di Milli Saraylar.'], foot([('u', 'https://mail.google.com/mail/u/0/?authuser=rodolfo.magi%40gmail.com#search/rfc822msgid%3Ab10b1a72-9369-4ca2-b8e7-45763bb1c5b1%40MS01EXC4.ms.intranet', 'Biglietti (email)')])))
    t.append(card('🎟️ Cisterna Basilica', ('✓ Presi · 2 persone', 'b-ok'), [
        '<b>Sabato 2/1 alle 15:30</b> (15:30–16:15) · visita 40–50 minuti',
        'Comprati il 19/12 sul sito ufficiale: 2 × 2.250 TL, un ingresso a persona, validi fino al 19/3/2027. QR e PDF nell\'email di Yerebatan Sarnıcı.'], foot([('u', 'https://mail.google.com/mail/u/0/?authuser=rodolfo.magi%40gmail.com#search/rfc822msgid%3A010201a28f239d76-0dac9a84-b451-486d-a9c2-d4d6c57d8d31-000000%40eu-west-1.amazonses.com', 'Biglietti (email)')])))
    t.append(card('🎟️ Palazzo Dolmabahçe', ('✓ Presi · 2 persone', 'b-ok'), [
        '<b>Domenica 3/1 verso le 10:30</b>, dopo la Moschea Blu · visita 2–2,5 ore',
        'Comprati il 19/12 sul sito ufficiale: 4.800 TL in totale, validi fino al 19/3/2027. QR nell\'email di Milli Saraylar. Chiuso lunedì e 1 gennaio.'], foot([('u', 'https://mail.google.com/mail/u/0/?authuser=rodolfo.magi%40gmail.com#search/rfc822msgid%3Ae46ebe10-f2db-4924-890e-093dab4c3180%40MS01EXC4.ms.intranet', 'Biglietti (email)')])))
    t.append(card('🎟️ Santa Sofia, galleria dei mosaici', ('In sospeso · non prenotata', 'b-warn'), [
        '<b>Eventualmente sabato 2/1 alle 14:00</b> (14:00–15:15) · 60–75 minuti più coda',
        'Avete scelto di non prenotare: se vi va, biglietto in loco (25 € a persona), mettendo in conto la coda. Museum Pass non valido, inverno 9:00–19:30, ultimo biglietto alle 19:00.'], foot([('u', 'https://booking.demmuseums.com/', 'DEM Museums, venditore autorizzato')])))
    warn = ('<div class="note-box">⚠️ <p><b>Attenzione ai siti imitazione:</b> molti rivenditori copiano nomi e grafica ufficiali con ricarichi. '
            'Palazzi: millisaraylar.gov.tr (finisce in .gov.tr). Santa Sofia: booking.demmuseums.com. Cisterna: yerebatansarnici.gov.tr. '
            'Se il prezzo supera 2.750 TL, 2.000 TL o 25 €, non siete sul canale ufficiale. Moschee e bazar sono gratuiti; la Torre di Galata la vedrete solo da sotto, senza biglietto.</p></div>')
    return ('<section id="biglietti"><h2>Biglietti monumenti</h2><p class="sub">Topkapı, Cisterna e Dolmabahçe presi il 19/12 per entrambi: i link aprono le email con i QR (solo dal vostro account Gmail). '
            'Santa Sofia resta in sospeso.</p><div class="grid2">' + ''.join(t) + '</div>' + warn + '</section>')

def sec_pass():
    rows = [('Carta anonima İstanbulkart (non rimborsabile, credito a parte)', '165 TL'), ('Corsa standard con la carta', '46,20 TL'),
            ('Trasferimento (cambio mezzo)', '34,40 TL'), ('Biglietto singolo, per confronto', '65 TL'), ('Carica consigliata per entrambi', '700–900 TL')]
    table = ''.join(f'<div class="price-row"><span>{E(a)}</span><b>{E(b)}</b></div>' for a, b in rows)
    return ('<section id="pass-trasporti"><h2>Pass e trasporti</h2><p class="sub">Verificato il 12 dicembre 2026 per Topkapı, Santa Sofia, Cisterna e Dolmabahçe, e per tram, traghetti e funicolare.</p>'
        '<div class="verdict"><h3>Nessun pass conviene: biglietti singoli e una İstanbulkart</h3><p>I quattro biglietti singoli costano circa <strong>146–152 € a persona</strong> '
        '(Topkapı 2.750 TL ≈ 50 €, Dolmabahçe 2.000 TL ≈ 36 €, Cisterna 1.950–2.250 TL ≈ 35–41 €, Santa Sofia 25 €). Ogni pass, per questo programma, costa di più o toglie libertà di orario.</p></div>'
        '<div class="grid2">'
        + card('🎫 Museum Pass Istanbul (ufficiale)', ('Non conviene', 'b-must'), ['105 € · 5 giorni', 'Copre Topkapı con Harem e la Torre di Galata (che vedrete solo da sotto).',
            'Non copre Santa Sofia, Cisterna e Dolmabahçe.', 'Per voi: 105 + 25 + circa 38 + circa 36 = oltre 200 € a persona.', 'Converrebbe solo aggiungendo almeno 4–5 musei statali, che nel programma non ci sono.'])
        + card('🎫 Istanbul E-pass (privato)', ('Non conviene', 'b-must'), ['165 € 2 giorni · 195 € 3 giorni · "4 attrazioni" 140 €',
            'Copre tutte e quattro, ma Santa Sofia, Topkapı e Cisterna sono visite guidate a orari fissi.', 'L\'Harem è extra, circa 1.050 TL.',
            'Anche la versione "4 attrazioni" da 140 €, con Harem extra e orari vincolanti, finisce sopra i biglietti singoli.', 'L\'Istanbul Tourist Pass segue la stessa formula e costa di più: scartato.'])
        + card('🕘 Orari di ingresso: quasi tutti liberi', ('Nessuno slot rigido', 'b-ok'), ['Gli orari del programma sono consigliati, non slot dei biglietti.',
            'Topkapı: valido 1/1–31/3/2027. Dolmabahçe: circa 90 giorni, un ingresso. Cisterna: 30 giorni dall\'acquisto, 9:00–18:00.',
            'Santa Sofia (DEM): verificate in acquisto se chiede una data; non è uno slot rigido come quelli dei pass privati.',
            'Restano vincolanti chiusure settimanali, orari di apertura e code ai controlli, che nessun biglietto salta.'])
        + '<div class="card"><div class="card-head"><h3>🚋 İstanbulkart · una per entrambi</h3></div>' + table +
        '<ul class="lines"><li>Tram, metro, traghetti, funicolari, bus e Marmaray. Una carta paga fino a 5 persone: passatela una volta a testa al tornello.</li>'
        '<li>Compratela il 1 gennaio a Sultanahmet o Eminönü, alle macchinette gialle.</li>'
        '<li>Con 6–8 corse a testa il risparmio è piccolo (pareggio intorno a 4 corse a persona), ma la comodità è reale: niente biglietti singoli e trasferimenti scontati.</li>'
        '<li>Evitate la Istanbul City Card turistica a corse illimitate: costa molto di più. Per i taxi, BiTaksi.</li></ul></div>'
        '</div><div class="note-box">ℹ️ <p>Tariffe İstanbulkart di luglio 2026: a gennaio 2027 potrebbe esserci un ritocco, ricontrollate corsa e carica al momento dell\'acquisto.</p></div></section>')

def sec_programma():
    nav = ''.join(f'<a class="chip chip-in" href="#{d["id"]}">{E(d["short"])}</a>' for d in DAYS)
    dur = ('<div class="grid2">'
        + card('⏱️ Durate · sabato 2 gennaio', None, ['Topkapı + Harem + Santa Irene: 3–3,5 ore, Harem per primo.', 'Ippodromo: 20–30 minuti se fatto per intero, flessibile.',
            'Santa Sofia, galleria: 60–75 minuti più coda ai controlli.', 'Cisterna Basilica: 40–50 minuti, chiude alle 18:00.',
            'Gran Bazar: 60–90 minuti per l\'essenziale, ideale 2 ore; il sabato chiude alle 19:00 e i negozi chiudono dalle 18:30.'])
        + card('⏱️ Durate e preghiere · domenica 3 gennaio', None, ['Moschea Blu: 20–30 minuti, prima finestra visitatori (09:00; 08:30 nella versione condivisa), poi tram T1 per Kabataş.',
            'Dolmabahçe: 2–2,5 ore, ultimo giorno utile.', 'Torre di Galata: solo da sotto, senza salita, biglietto né coda.',
            'Il 2 gennaio le preghiere cadono circa alle 13:13 (Dhuhr) e alle 15:33 (Asr), tramonto verso le 17:54: orari approssimativi, da verificare sul posto.',
            'Il venerdì 1 gennaio la Moschea Blu apre ai visitatori solo dalle 14:30 (mattina riservata a pulizia e preparazione): per questo è il 3 mattina.'])
        + '</div>')
    return ('<section id="programma"><h2>Programma, giorno per giorno</h2><p class="sub">Prenotati solo voli, hotel, parcheggio e le due cene; il resto è proposta. '
            'Ogni tappa ha la posizione su Google Maps e, dove serve, le indicazioni dalla tappa prima con il mezzo consigliato. Gli orari in corsivo sono quelli alternativi della versione condivisa. '
            'Durate stimate, code incluse dove indicato.</p><div class="links daynav">' + nav + '</div>' + dur +
            '<div class="days">' + ''.join(day(d) for d in DAYS) + '</div></section>')

def sec_chiusure():
    rows = [
     ('Gran Bazar', 'Chiuso', 'Aperto 8:30–19:00', 'Chiuso (domenica)', 'Chiuso domenica e festivi: il 2 è l\'unico giorno utile.'),
     ('Topkapı + Harem', 'Incerto: chiuso da regolamento, aperto 10–17 nel 2024–26', 'Aperto, biglietteria 9:00–17:00', 'Aperto', 'Chiuso il martedì. Avviso ufficiale sul 1/1 atteso a fine dicembre: se apre è un bonus, non una tappa.'),
     ('Santa Sofia, galleria', 'Aperta, pausa venerdì circa 12:00–14:30', 'Aperta 9:00–19:30', 'Aperta 9:00–19:30', '25 €, ultimo biglietto 19:00, Museum Pass non valido.'),
     ('Moschea Blu', 'Visitatori solo dalle 14:30', 'Aperta fuori dalle preghiere', 'Aperta fuori dalle preghiere (nel programma)', 'Il venerdì la mattina è riservata: per questo è in programma il 3. Spalle e ginocchia coperte, foulard per le donne.'),
     ('Cisterna Basilica', 'Aperta 9:00–18:00', 'Aperta 9:00–18:00 (nel programma)', 'Aperta 9:00–18:00', 'Niente sessione serale fino alle 22:00.'),
     ('Dolmabahçe', 'Chiuso', 'Aperto, biglietteria 9:00–17:00', 'Aperto (nel programma)', 'Chiuso lunedì e 1/1: il 3 è l\'ultimo giorno utile.'),
     ('Bazar delle Spezie', 'Da verificare il giorno stesso', 'Aperto', 'Aperto dalle 9:30 circa', 'Orari festivi variabili: controllate la mattina.'),
     ('Torre di Galata', 'Aperta 9:00–20:00 circa', 'Aperta', 'Vista solo da sotto', 'Nel programma non si sale: niente biglietto né coda.'),
    ]
    def cls(v):
        if v.startswith('Chiuso'): return 'closed'
        if v.startswith('Incerto') or v.startswith('Da verificare') or v.startswith('Visitatori'): return 'unc'
        return ''
    out = ''
    for r in rows:
        cells = ''.join(f'<div class="cell"><span class="cell-day">{dd}</span><span class="cell-val {cls(v)}">{E(v)}</span></div>' for dd, v in zip(['Ven 1/1', 'Sab 2/1', 'Dom 3/1'], r[1:4]))
        out += f'<div class="card closure"><h3>{E(r[0])}</h3><div class="cells">{cells}</div><p class="dim small">{E(r[4])}</p></div>'
    return ('<section id="chiusure"><h2>Aperture e chiusure nei giorni del viaggio</h2><p class="sub">Verificate il 12 dicembre 2026. Prezzi e orari in lire possono cambiare il 1 gennaio: '
            'quelli incerti vanno ricontrollati tra il 28 e il 30 dicembre.</p><div class="closures">' + out + '</div>'
            '<div class="note-box">⚠️ <p><b>Strade e mezzi a Capodanno:</b> la sera del 31 le chiusure colpiscono soprattutto Taksim/İstiklal dalle 14:00; Sultanahmet è più tranquilla ma con strade strette, '
            'il che conta per il punto di discesa del transfer. Il 1 gennaio un corteo può chiudere Galata, Eminönü e Divanyolu al mattino. L\'annuncio ufficiale esce pochi giorni prima: la verifica è in Da fare, entro il 30/12.</p></div></section>')

def rest(name, status, kind, desc, ls, cls=''):
    st = f'<span class="badge {status[1]}">{E(status[0])}</span>'
    return f'<div class="card {cls}"><div class="card-head"><h3>{E(name)}</h3>{st}</div><p class="kind">{E(kind)}</p><p class="small">{E(desc)}</p>{foot(ls)}</div>'

def sec_mangiare():
    g = []
    g.append(('31 dicembre · Sultanahmet e Sirkeci', [
        rest('Palude Sultanahmet', ('Non prenotato · solo se cambiate idea', 'b-soft'), 'Ristorante vicino all\'hotel', 'Online liberi 20:30 e 21:00 anche il 31, senza caparra (verificato il 12/12). Nessuna condizione di Capodanno pubblicata: prima confermate al telefono menù alla carta e prezzi ordinari. Nessuna prenotazione fatta.', [('tel', 'palude'), ('u', 'https://paludesultanahmet.com/rezervasyon', 'Prenota online'), ('p', 'palude')]),
        rest('Hocapaşa Sokak', ('Senza prenotazione', 'b-soft'), 'Lokanta e street food, Sirkeci', 'Vicolo di pide, kebab e lokanta economiche: la cena leggera giusta dopo l\'arrivo, e anche la sera del 1 gennaio e il pranzo del 2.', [('p', 'hocapasa')]),
        rest('Hafız Mustafa 1864, Sirkeci', ('Senza prenotazione · 24 ore', 'b-soft'), 'Pasticceria storica', 'Lokum, baklava, su böreği e tè, sede storica con posti a sedere. Perfetta anche dopo la mezzanotte.', [('p', 'hafiz')]),
    ]))
    g.append(('1 gennaio · pranzo a Kadıköy, cena sul lato europeo', [
        rest('Çiya Sofrası', ('Pranzo · non accetta prenotazioni', 'b-soft'), 'Cucina regionale anatolica, Kadıköy', 'Piatti del sud-est e ricette rare, si sceglie guardando il bancone. Verificate la mattina che sia aperto il 1 gennaio; se no, una lokanta del mercato Çarşı.', [('p', 'ciya'), ('u', 'https://www.ciya.com.tr/', 'ciya.com.tr')]),
        rest('Cena: Hocapaşa Sokak o Hafız Mustafa', ('Senza prenotazione', 'b-soft'), 'Vicino all\'hotel', 'Dopo il rientro in traghetto del tardo pomeriggio, cena leggera vicino alla base. Il 1 gennaio gli orari possono variare: controllate la mattina.', [('p', 'hocapasa'), ('p', 'hafiz')]),
    ]))
    g.append(('2 gennaio · Karaköy (Ali Ocakbaşı confermata · alternative come suggerimenti)', [
        rest('Ali Ocakbaşı Karaköy', ('✓ Confermata · 2/1 20:30', 'b-ok'), 'Grill / kebab, Bib Gourmand', 'Carni e verdure alla brace, mezze, vista sul Corno d\'Oro dal quarto piano. Aperto indicativamente 12:00–23:00. Tavolo tenuto 15 minuti.', [('tel', 'ali'), ('u', 'https://www.aliocakbasi.com/rezervasyon-yap', 'Sito ufficiale'), ('u', 'https://guide.michelin.com/us/en/istanbul-province/istanbul/restaurant/ali-ocakbas%C4%B1', 'Guida Michelin'), ('p', 'ali')]),
        rest('Karaköy Lokantası', ('Suggerimento · solo telefono', 'b-soft'), 'Lokanta / meyhane, Bib Gourmand', 'Sala con piastrelle, mezze, levrek marin, Hünkar Beğendi. Cena lun–sab 17:30–24:00; controllate il conto. Niente prenotazione online.', [('tel', 'karakoy_lokantasi'), ('u', 'https://www.karakoylokantasi.com/en/info', 'Sito'), ('p', 'karakoy_lokantasi')]),
        rest('Rakofoli', ('Suggerimento · solo modulo di richiesta', 'b-soft'), 'Alternativa a Karaköy', 'Solo modulo di richiesta senza disponibilità in tempo reale: non è una prenotazione istantanea.', [('p', 'rakofoli')]),
        rest('Vefa Bozacısı', ('Senza prenotazione · solo contanti', 'b-soft'), 'Boza dal 1876', 'Miglio fermentato, cannella e ceci tostati: la sosta invernale per eccellenza dopo il Gran Bazar.', [('p', 'vefa')]),
    ]))
    g.append(('3 gennaio · Eminönü, cena di saluto da scegliere (Serica annullata)', [
        rest('Hamdi Restaurant', ('Prenotazione consigliata', 'b-warn'), 'Kebab con vista, Eminönü', 'Cucina di Urfa e Gaziantep: kebab al pistacchio, lahmacun, insalata Gavurdağı. Chiedete un tavolo con vista e verificate l\'apertura domenicale.', [('tel', 'hamdi'), ('p', 'hamdi')]),
        rest('Balık ekmek a Eminönü', ('Senza prenotazione', 'b-soft'), 'Street food sul lungomare', 'Panino con sgombro alla griglia dalle barche, con şalgam o succo di sottaceti. L\'alternativa semplice a Hamdi.', [('p', 'balik')]),
        rest('Balıkçı Sabahattin', ('Il mio consiglio per il 3/1 · da prenotare', 'b-warn'), 'Pesce e mezze, a 5 minuti dall\'hotel', 'Consigliato dall\'hotel: casa ottomana restaurata, pesce e mezze ottimi, clientela anche locale. Aperto tutti i giorni a pranzo e cena, fascia €€ secondo l\'hotel.', [('tel', 'sabahattin'), ('u', 'https://www.balikcisabahattin.com/?lang=en', 'Sito'), ('p', 'sabahattin')]),
        rest('Mürver', ('Alternativa 3/1 · da prenotare', 'b-soft'), 'Alla brace con vista sul Bosforo, Karaköy', 'Consigliato dall\'hotel: cucina sul fuoco vivo, polpo alla griglia, agnello. Cena tutti i giorni dalle 18:00, fascia €€€. WhatsApp +90 535 570 07 41.', [('tel', 'murver'), ('u', 'http://www.murverrestaurant.com/?lang=en', 'Sito'), ('p', 'murver')]),
        rest('Mükellef Karaköy', ('Suggerimento · telefono o WhatsApp', 'b-soft'), 'Meyhane moderna', 'Dello chef Arda Türkmen: mezze, rakı e vista. Nella settimana di Capodanno serve prenotare; walk-in quasi mai accettati; niente online.', [('tel', 'mukellef'), ('u', 'https://mukellefkarakoy.com/', 'Sito'), ('p', 'mukellef')]),
        rest('Sen\'den Karaköy', ('Suggerimento · OpenTable', 'b-soft'), 'Alternativa online, orari fuori fascia', 'Il 12/12, per il 3 gennaio alle 20:00 non c\'era posto; restavano 17:45 o 21:00.', [('u', 'https://www.opentable.com/r/senden-beyoglu', 'OpenTable'), ('p', 'senden')]),
        rest('Karaköy Güllüoğlu', ('Senza prenotazione', 'b-soft'), 'Baklava dal 1949', 'Il baklava di riferimento, pistacchio e noci, servizio al banco: la sosta tra Dolmabahçe ed Eminönü se siete in anticipo.', [('p', 'gulluoglu')]),
    ]))
    g.append(('Consigliati dal vostro hotel (Ibrahim Pasha)', [
        rest('Giritli', ('A piedi · da prenotare', 'b-soft'), 'Meyhane di mezze, 10 min dall\'hotel', 'Casa ottomana in una via tranquilla: oltre dodici mezze e pesce, solo menù degustazione (55 o 65 € a testa, bevande escluse). Aperto tutti i giorni 13:00–24:00. Buono anche per vegetariani.', [('tel', 'giritli'), ('p', 'giritli')]),
        rest('Khorasani', ('A piedi · aperto fino a tardi', 'b-soft'), 'Ocakbaşı, cucina di Antep e Antakya', 'Per l\'hotel il miglior kebab di Sultanahmet: şiş, fıstıklı al pistacchio, ali nazik. Aperto tutti i giorni 11:00–2:00: utile anche il 31 o il 1/1.', [('tel', 'khorasani'), ('p', 'khorasani')]),
        rest('Pandeli', ('Solo pranzo', 'b-soft'), 'Cucina turca storica, sopra il Bazar delle Spezie', 'Dal 1901, piatti ottomani quasi dimenticati, niente alcol. Alternativa a Hamdi per il pranzo del 3/1 a Eminönü: verificate l\'apertura domenicale.', [('tel', 'pandeli'), ('p', 'pandeli')]),
        rest('Karaköy Lokantası', ('Il preferito dell\'hotel · lun–sab', 'b-soft'), 'Meyhane a Karaköy', 'Il loro ristorante preferito in città, menù che cambia ogni giorno. Valido per il 2/1 se volete cambiare; la domenica sera è chiuso.', [('tel', 'karakoy_lokantasi'), ('p', 'karakoy_lokantasi')]),
        rest('Aheste', ('Beyoğlu · prenotazione consigliata', 'b-soft'), 'Bistrot di mezze moderne', 'Menù corto di mezze calde e fredde, atmosfera rilassata, molto richiesto. Breve taxi dall\'hotel.', [('tel', 'aheste'), ('u', 'http://www.ahesterestaurant.com/', 'Sito'), ('p', 'aheste')]),
    ]))
    out = ''
    for title, cards in g:
        out += f'<div class="rest-group"><h3 class="rest-day">🍽️ {E(title)}</h3><div class="grid2">{"".join(cards)}</div></div>'
    return ('<section id="mangiare"><h2>Dove mangiare</h2><p class="sub">Cena del 2 (Ali Ocakbaşı) confermata alle 20:30; Serica del 3 annullata, cena di saluto da scegliere. '
            'Il resto sono suggerimenti, verificati il 12 dicembre per 2 persone. Il 31 e il 1/1 gli orari possono cambiare.</p>' + out +
            '<div class="note-box">🚫 <p><b>Da evitare in queste date:</b> Nato Lokantası a Karaköy (apre solo nei giorni feriali) e il Gran Bazar il 1 e il 3 gennaio (chiuso).</p></div></section>')

def sec_prima():
    budget = [('Biglietti Topkapı, Cisterna e Dolmabahçe per 2 (pagati)', '14.800 TL'), ('Santa Sofia galleria, in sospeso', '25 € a persona'), ('Hamam Cağaloğlu, facoltativo, 95 € a persona', '190 €'),
              ('eSIM Airalo illimitata 5 giorni, in hotspot per due', '14,50 €'), ('Trasporti: carica İstanbulkart, più qualche taxi il 1/1', '700–900 TL'),
              ('Cene e pranzi', 'A scelta'), ('Transfer aeroporto andata e ritorno, al check-out', '140 €'), ('Parcheggio Planet Parking', 'Già pagato')]
    b = ''.join(f'<div class="price-row"><span>{E(a)}</span><b>{E(v)}</b></div>' for a, v in budget)
    return ('<section id="prima"><h2>Prima di partire</h2><div class="grid2">'
        + card('🩺 Salute e telefono', None, ['eSIM Airalo comprata e installata in Italia (blocco BTK in Turchia).',
            'Roaming dati Fastweb/TIM spento prima dell\'atterraggio (lo Smart Passport Fastweb scatta al primo traffico dati); dati sull\'eSIM, numeri italiani attivi per chiamate, SMS, OTP e WhatsApp.',
            'Holafly non conviene: in Turchia solo illimitato, circa 20,50 $ a testa per 5 giorni, hotspot limitato a circa 0,5–1 GB al giorno.',
            'Operatori: Fastweb Smart Passport 3,99 € al giorno per 500 MB (circa 20 € per 5 giorni e 2,5 GB) o Travel Mondo 19,99 € per 5 GB / 7 giorni; TIM in Viaggio Pass MONDO Small 19,99 € per 5 GB, 100 minuti e 100 SMS in 7 giorni.'])
        + card('💶 Soldi', None, ['Cambio indicativo al 23/12/2026: 1 € ≈ 55 TL. Lire turche; a bancomat e POS scegliete sempre la valuta locale (lire, «without conversion» / «Decline Conversion»).',
            '<b>Quanti contanti per due (stima):</b> circa 6.000 TL (≈ 110 €): mance hamam 10–15% se lo fate (1.100–1.600 TL), boza, simit e piccoli locali (~1.500 TL), mance al ristorante 5–10% e taxi del 1/1 (~2.000 TL), margine (~1.000 TL). İstanbulkart a parte.',
            '<b>Non cambiate in Italia:</b> il cambio delle lire è sfavorevole, come ai cambiavalute in aeroporto. Prelevate là con la vostra carta, un solo prelievo grande invece di tanti piccoli (controllate prima le commissioni estero della vostra banca).',
            '<b>Bancomat:</b> Ziraat Bankası, Halkbank o PTT, segnalati nel 2026 senza commissioni per carte straniere; meglio quelli attaccati a una filiale, a Sirkeci o Sultanahmet. Evitate gli sportelli indipendenti nelle zone turistiche e Akbank (fino al 12,5–25%). Leggete la commissione sullo schermo prima di confermare.',
            'Contanti per Vefa Bozacısı, mance all\'hamam e piccoli locali.', 'Hotel e transfer (140 €) da pagare in struttura al check-out: lo sconto per il pagamento in contanti vale anche per la prenotazione Booking.com.'])
        + card('🚇 İstanbulkart', None, ['<b>Costo:</b> 165 TL la carta (non rimborsabile, senza credito); corsa 46,20 TL contro 65 TL con carta contactless.',
            '<b>All\'aeroporto IST:</b> piano -2 (livello trasporti), macchinette gialle e blu Biletmatik vicino all\'ingresso della metro M11; altre alle uscite arrivi vicino agli uffici Havaist. Inglese → «Buy Istanbulkart» (carta nuova).',
            '<b>Quanto inserire:</b> circa 1.000 TL in un colpo: 165 TL per la carta, il resto (700–900 TL) diventa credito per due.',
            '<b>Pagamento:</b> molte macchinette all\'IST accettano solo banconote in lire (5–100 TL); cercate quelle con lettore di carte.',
            '<b>Una carta per due:</b> passatela una volta per ciascuno al tornello; lo sconto per i cambi di mezzo vale solo per il primo passaggio. Limite saldo 2.750 TL.',
            '<b>Ricarica:</b> stesse macchinette in ogni stazione, edicole con il logo İstanbulkart o app İstanbulkart Mobil.',
            '<b>Attenzione al transfer:</b> l\'autista vi aspetta al Gate 13 e il piano -2 è a 5–10 minuti a piedi. In alternativa compratela il 1/1 al tram Sultanahmet o alla stazione di Sirkeci.'])
        + card('🧥 Meteo e bagaglio', None, ['Freddo e possibile pioggia, circa 5–10 °C; tramonto verso le 17:54.', 'Scarpe impermeabili, ombrello, strati caldi per le serate sul Bosforo e la mezzanotte all\'aperto.',
            'Foulard per le moschee: spalle e ginocchia coperte.', 'Prese elettriche tipo F, come in Italia: niente adattatore.', 'Solo bagaglio a mano 8 kg a testa.'])
        + card('🏀 Basket', None, ['Nessuna partita di EuroLeague a Istanbul durante il viaggio: Anadolu Efes–Barcellona il 30/12, Efes–Fenerbahçe il 7/1.'])
        + card('📞 Contatti utili', None, [f'Emergenze Turchia: <a href="tel:112">112</a>', f'Hotel Ibrahim Pasha: <a href="{tel_href(TEL["hotel"])}">{TEL["hotel"]}</a>',
            f'Cağaloğlu Hamamı: <a href="{tel_href(TEL["hamam"])}">{TEL["hamam"]}</a>', 'Consolato Generale d\'Italia a Istanbul, per le emergenze'], foot([('p', 'consolato')]))
        + '<div class="card"><div class="card-head"><h3>💰 Budget extra stimato per 2</h3></div>' + b + '<p class="dim small">Oltre a voli e hotel (già prenotati; l\'hotel si paga in struttura).</p></div>'
        + '</div></section>')

def sec_correzioni():
    items = [
     ('Base cambiata: Sultanahmet, non Taksim', 'Il programma di partenza partiva dall\'Hotel Mara a Beyoğlu, a 200 m da Taksim. La base reale è l\'Hotel Ibrahim Pasha in Terzihane Sokak 7 (il Fama Karaköy è stato cancellato): spostamenti, cene e rientri sono ricalcolati da lì.'),
     ('31/12: niente street food a Taksim', 'Arrivando verso le 21:00–21:30, Kızılkayalar e Nevizade a İstiklal non hanno più senso, anche perché Taksim/İstiklal è chiusa al traffico dalle 14:00. Cena tra Sultanahmet e Sirkeci, mezzanotte a Sarayburnu sul Bosforo, a piedi; Sultanahmet a Capodanno è tranquilla e senza fuochi.'),
     ('1/1: Asia con rientro nel tardo pomeriggio', 'Traghetto da Eminönü con tram T1 o a piedi, non a piedi da Taksim a Kabataş (Kabataş è il piano B se il corteo chiude Eminönü/Galata). Çiya a pranzo, rientro verso le 17:00–17:30 verso Eminönü o Karaköy e cena sul lato europeo, senza prenotazione: niente cena asiatica né backup a Moda.'),
     ('2/1: niente marcia di avvicinamento', 'Via i 4 km a piedi da Taksim all\'alba: Topkapı, Santa Sofia e Cisterna sono a 5–10 minuti dall\'hotel. La Moschea Blu passa al 3 mattina, così Topkapı, Ippodromo, pranzo e Gran Bazar respirano.'),
     ('3/1: Moschea Blu all\'apertura, Dolmabahçe in tram', 'Tram T1 Sultanahmet → Kabataş invece della discesa a piedi da Taksim; Galata con la torre solo da sotto; Karaköy si raggiunge e si lascia in tram T1, senza la salita verso Taksim.'),
     ('Topkapı il 1 gennaio: trattato come chiuso', 'Da regolamento è chiuso il martedì e il 1 gennaio; nel 2024–2026 è stato aperto in via straordinaria 10:00–17:00 con avviso a fine dicembre. Se l\'avviso 2027 lo apre, è un bonus.'),
     ('Biglietti: l\'e-ticket ufficiale esiste', 'Non è vero che online ci siano solo rivenditori: Palazzi Nazionali (millisaraylar.gov.tr), DEM Museums per Santa Sofia e la Cisterna (yerebatansarnici.gov.tr) vendono e-ticket ufficiali. La Cisterna chiude alle 18:00, senza la sessione serale fino alle 22:00.'),
     ('Santa Sofia: orari invernali', 'Galleria 25 €, inverno 9:00–19:30 con ultimo biglietto alle 19:00, venerdì pausa circa 12:00–14:00/14:30, Museum Pass non valido.'),
     ('Chiusure di Capodanno da verificare il 28–30/12', 'Lista ufficiale delle strade chiuse il 31 (soprattutto Taksim/İstiklal dalle 14:00) e possibili chiusure Galata/Sultanahmet per il corteo del 1 gennaio: entrambe le verifiche sono in Da fare.'),
     ('Correzioni del 15/12 (questa versione)', 'Telefono di Palude +90 212 511 20 02; transfer da confermare entro il 27/12 (non subito); cene del 2 e 3 confermate alle 20:30; hamam aggiunto come facoltativo; nuove voci: assicurazione, app utili, documenti con validità fino al 31/05/2027.'),
    ]
    out = ''.join(f'<details class="corr" data-key="corr-{i}"><summary>✦ {E(t)}</summary><p class="detail">{E(d)}</p></details>' for i, (t, d) in enumerate(items))
    srcs = [('https://www.millisaraylar.gov.tr/Bilet/BiletAl', 'Palazzi Nazionali: e-ticket Topkapı e Dolmabahçe'), ('https://booking.demmuseums.com/', 'DEM Museums: Santa Sofia'),
            ('https://yerebatansarnici.gov.tr/en/', 'Cisterna Basilica: sito ufficiale'), ('https://topkapisarayi.org/en/faq', 'Topkapı: chiusure (FAQ ufficiale)'),
            ('https://www.guideistanbul.com/visit-hagia-sophia/', 'Santa Sofia: orari invernali'), ('https://theistanbulinsider.com/opening-hours-of-istanbul-sightseeing-spots-and-attractions/', 'Orari delle attrazioni'),
            ('https://istanbul-tourist-information.com/opening-hours-in-istanbul/', 'Gran Bazar: chiuso domenica e festivi'), ('https://www.millisaraylar.gov.tr/', 'Palazzi Nazionali (sito)'),
            ('https://www.viaggiaresicuri.it/find-country/country/TUR', 'Viaggiare Sicuri: Turchia'), ('https://www.aliocakbasi.com/rezervasyon-yap', 'Ali Ocakbaşı: prenotazione'),
            ('https://guide.michelin.com/us/en/istanbul-province/istanbul/restaurant/ali-ocakbas%C4%B1', 'Ali Ocakbaşı, Guida Michelin'), ('https://www.sericarestaurant.com/reservations', 'Serica: prenotazioni'),
            ('https://www.opentable.com/r/senden-beyoglu', 'Sen\'den su OpenTable'), ('https://paludesultanahmet.com/rezervasyon', 'Palude: prenotazione online'),
            ('https://mukellefkarakoy.com/', 'Mükellef Karaköy'), ('https://www.karakoylokantasi.com/en/info', 'Karaköy Lokantası')]
    fl = ''.join(f'<li><a href="{E(u)}" {EXT}>↗ {E(t)}</a></li>' for u, t in srcs)
    return ('<section id="correzioni"><h2>Cosa è cambiato rispetto al programma originale</h2><p class="sub">Il documento di partenza era costruito su un hotel a Taksim: la logica dei giorni è rimasta, la logistica è rifatta per Sultanahmet.</p>'
            + out + f'<footer><h2>Fonti, verificate il 12/12/2026</h2><ul>{fl}</ul><p class="dim small">Versione di Rodolfo, aggiornata al 15 dicembre 2026. Prezzi e orari verificati il 12 dicembre 2026. Foto dalla versione condivisa. Buon viaggio a voi due!</p></footer></section>')

# ---------------- page ----------------
CSS = open(os.path.join(os.path.dirname(__file__), 'app.css')).read()
JS = open(os.path.join(os.path.dirname(__file__), 'app.js')).read()

def page():
    tasks = ''.join(task(c) for c in CHECKLIST)
    data = [{'id': c['id'], 'fatto': c['fatto'], 'scadenza': c['scadenza'], 'quando': c['quando'], 'voce': c['voce']} for c in CHECKLIST]
    data_json = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    navlinks = [('da-fare', 'Da fare'), ('prenotazioni', 'Prenotazioni'), ('biglietti', 'Biglietti'), ('pass-trasporti', 'Trasporti'), ('programma', 'Programma'),
                ('chiusure', 'Chiusure'), ('mangiare', 'Mangiare'), ('prima', 'Prima di partire'), ('correzioni', 'Correzioni')]
    nav = ''.join(f'<a href="#{a}">{E(b)}</a>' for a, b in navlinks)
    return f'''<!doctype html>
<html lang="it" data-theme="auto">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#14232e">
<title>Istanbul a Capodanno 2026-27</title>
<meta name="description" content="Programma, checklist e prenotazioni del viaggio a Istanbul, 31/12/2026–4/1/2027.">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="icon-192.png">
<style>{CSS}</style>
</head>
<body>
<header class="hero">
  <img class="bg" src="img/hero.jpg" alt="Santa Sofia illuminata al tramonto, vista dai tetti di Sultanahmet" width="1000" height="563">
  <div class="shade"></div>
  <div class="wrap inner">
    <div class="topbar"><p class="dates">31 dicembre 2026 – 4 gennaio 2027 · base Sultanahmet</p>
      <button type="button" id="themeBtn" class="theme-btn" aria-label="Cambia tema">◐ <span id="themeLbl">Auto</span></button></div>
    <h1>Istanbul a Capodanno</h1>
    <p class="lede">Rodolfo e Carlotta. Il 31 l'arrivo, il 1 l'Asia, il 2 Sultanahmet, Moschea Blu, Gran Bazar e Galata la sera, il 3 Dolmabahçe, Fatih e Fener. Cena del 2 confermata alle 20:30 · cena del 3 da scegliere, il 31 niente prenotazione.</p>
    <div class="pills">
      <span class="pill">⏳ <span id="countdown">31 dic – 4 gen</span></span>
      <span class="pill">🛏️ Hotel Ibrahim Pasha</span>
      <span class="pill">✓ <span id="progress">Da fare</span></span>
    </div>
    <a class="next" href="#da-fare" id="nextCard"><span aria-hidden="true">⏰</span><span><span class="k" id="nextK">Prossima scadenza</span><span class="t" id="nextT"></span></span></a>
  </div>
</header>
<nav aria-label="Sezioni"><div class="wrap navin">{nav}</div></nav>
<main class="wrap">
<section id="da-fare"><h2>Da fare ancora</h2>
<p class="sub">Tocca il quadrato per segnare una voce: resta salvata su questo dispositivo. Lo stato di partenza viene dal file del sito; le tue spunte locali lo sovrascrivono.</p>
<div class="filters" role="group" aria-label="Filtro lista">
<button type="button" data-filter="tutte" aria-pressed="true">Tutte</button><button type="button" data-filter="da-fare" aria-pressed="false">Da fare</button><button type="button" data-filter="fatte" aria-pressed="false">Fatte</button>
<button type="button" id="resetTicks" class="reset" hidden>Annulla spunte locali</button></div>
<ul class="tasks" id="tasks">{tasks}</ul><p class="empty" id="emptyMsg" hidden>Nessuna voce in questa vista.</p>
</section>
{sec_prenotazioni()}
{sec_biglietti()}
{sec_pass()}
{sec_programma()}
{sec_chiusure()}
{sec_mangiare()}
{sec_prima()}
{sec_correzioni()}
</main>
<script id="checklist-data" type="application/json">{data_json}</script>
<script>{JS}</script>
</body>
</html>
'''

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'index.html')
    open(out, 'w').write(page())
    print('wrote', out, os.path.getsize(out))
