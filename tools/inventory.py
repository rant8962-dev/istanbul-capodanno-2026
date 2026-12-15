# Inventory extracted from src1 (shared version 13/12), src2 (Hark Page 15/12), checklist json, gmaps notes.
import json
places = ["Planet Parking","Via del Gregge 19","Lonate Pozzolo","Malpensa","Terminal 1","Istanbul Airport","IST","Hotel Ibrahim Pasha","Terzihane Sokak 7",
"Sultanahmet","Sirkeci","Hocapaşa Sokak","Hafız Mustafa 1864","Palude Sultanahmet","Piazza Sultanahmet","Ponte di Galata","Torre di Galata","Taksim","İstiklal",
"Eminönü","Üsküdar","Torre di Çamlıca","Büyük Çamlıca Camii","Collina di Çamlıca","Kadıköy","Çiya Sofrası","Mercato di Kadıköy","Çarşı","Moda","Moda Sahil Parkı","Kabataş","Karaköy",
"Cağaloğlu Hamamı","Topkapı","Harem","Santa Irene","Ippodromo","At Meydanı","Obelisco egizio","Colonna Serpentina","Divanyolu","Santa Sofia","Cisterna Basilica",
"Gran Bazar","Nuruosmaniye","Vefa Bozacısı","Beyazıt","Ali Ocakbaşı Karaköy","Moschea Blu","Dolmabahçe","Karaköy Güllüoğlu","Bazar delle Spezie","Mısır Çarşısı",
"Rüstem Paşa","Hamdi Restaurant","Balık ekmek","Süleymaniye","Tünel","Serica Karaköy","Kennedy Caddesi","Karaköy Lokantası","Rakofoli","Mükellef Karaköy",
"Sen'den Karaköy","Nato Lokantası","Hotel Mara","Beyoğlu","Fama Karaköy","Kızılkayalar","Nevizade","Corno d'Oro","Bosforo","Consolato Generale d'Italia",
"Anadolu Efes","Fenerbahçe","Barcellona","Marmaray","İznik","Medusa"]
stops = {
 "31/12":["11:30","Planet Parking","14:35","TK1896","19:30","20:15","Transfer","21:00","Check-in Hotel Ibrahim Pasha","Palude","23:30–00:30","Mezzanotte"],
 "1/1":["Colazione","9:30","10:15","Üsküdar","11:00","Traghetto da Eminönü per Kadıköy","11:15","Torre di Çamlıca","11:30","Sbarco a Kadıköy","12:30","Taxi da Çamlıca a Kadıköy","13:00","Çiya","14:30","Mercato di Kadıköy","15:30","Moda","16:45","17:00–17:30","Traghetto di rientro","~18:00","Hamam Cağaloğlu","~19:30","Cena libera"],
 "2/1":["08:45","Partenza dall'hotel","Ippodromo","09:00","09:00–12:30","Topkapı + Harem + Santa Irene","12:30–12:45","12:45–13:45","Pranzo leggero","14:00–15:15","Santa Sofia, galleria","15:30–16:15","Cisterna Basilica","16:35–18:15","Gran Bazar","18:30–19:45","Pausa in hotel","Vefa Bozacısı","20:30","Ali Ocakbaşı"],
 "3/1":["08:30–09:00","Moschea Blu","Tram T1 Sultanahmet → Kabataş","09:45–12:15/12:30","10:30","Palazzo Dolmabahçe","~12:30","Verso Eminönü","~12:50","Bazar delle Spezie","Rüstem Paşa","13:15","13:30","Hamdi","14:30","15:30","Süleymaniye","15:45","Galata e Karaköy","18:15","Pausa e check-in del ritorno","20:30","Serica","07:15"],
 "4/1":["7:30","Colazione e check-out","08:45","Pick-up","10:00","12:15","TK1895","13:10","Arrivo a Malpensa","14:00–14:30","Ritiro auto"],
}
facts = ["+90 212 518 0394","+90 212 511 20 02","+90 212 293 10 11","+90 212 283 00 55","+90 212 528 03 90","+90 212 292 44 55","+90 212 252 8636","+90 212 522 24 24","112",
"reservation@sericarestaurant.com","2.750 TL","2.000 TL","25 €","1.950–2.250 TL","105 €","165 €","195 €","140 €","1.050 TL","165 TL","46,20 TL","34,40 TL","65 TL","700–900 TL",
"95 €","190 €","~35 €","16–18 $","8–9 $","14,50–15,50 $","20,50 $","3,99 €","19,99 €","146–152 €","31/05/2027","3/8/2026","28/12","23:59","21:59","27/12","20/12","22/12","30/12",
"13:13","15:33","17:54","Ilkay","Booking.com","Parkos","BiTaksi","Airalo","Holafly","Fastweb","TIM","BTK","TEAM","Bib Gourmand","Arda Türkmen","OpenTable","17:45","21:00","20:15",
"Foreign Visitor","DEM","yerebatan.com","Direzione Generale delle Fondazioni","Istanbul City Card","Museum Pass","Istanbul E-pass","Istanbul Tourist Pass","tipo F","5–10 °C",
"levrek marin","Hünkar Beğendi","Gavurdağı","lahmacun","şalgam","su böreği","boza","WhatsApp","Best regards,\nRodolfo","Facoltativo · aggiunta","Mappe offline","Smart Passport","Travel Mondo","Pass MONDO Small"]
checklist = [r['voce'] for r in json.load(open('/workspace/trips/istanbul_checklist.json'))]
json.dump(dict(places=places,stops=stops,facts=facts,checklist_json_voci=checklist), open('inventory.json','w'), ensure_ascii=False, indent=1)
