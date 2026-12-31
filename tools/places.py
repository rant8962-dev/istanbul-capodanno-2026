# -*- coding: utf-8 -*-
"""Places: exact Google Maps place URLs (from browser notes gmaps-1/2/3) or api=1 search fallback."""
from urllib.parse import quote

def clean(u):
    # drop tracking query (?entry=ttu&g_ep=...), escape apostrophes/quotes
    u = u.split('?entry=')[0]
    return u.replace("'", '%27').replace('"', '%22')

EXACT = {
 'sabahattin': "https://www.google.com/maps/place/Balikci+Sabahattin/@41.0044869,28.9783189,17z/data=!3m1!4b1!4m5!3m4!1s0x14cab9bb8ff946a9:0x9ac247ce5e289e8e!8m2!3d41.0044829!4d28.9805076",
 'giritli': "https://www.google.com/maps/place/Giritli+Restaurant/@41.0036432,28.9785146,17z/data=!3m1!4b1!4m5!3m4!1s0x14cab98e79ab22ef:0x9aacc06dee3ac3ef!8m2!3d41.0036392!4d28.9807033",
 'khorasani': "https://www.google.com/maps/place/Khorasani+Restaurant/@41.0082658,28.974133,17z/data=!3m1!4b1!4m5!3m4!1s0x14cab9095726f94d:0x9daedd55bc4513cf!8m2!3d41.0082618!4d28.9763217",
 'murver': "https://www.google.com/maps/place/M%C3%BCrver+Restaurant/@41.0247803,28.9779067,17z/data=!3m1!4b1!4m5!3m4!1s0x14cab9dc4391bda9:0x988a1379d378218e!8m2!3d41.0247763!4d28.9800954",
 'pandeli': "https://www.google.com/maps/place/Pandeli+Restaurant+-+M%C4%B1s%C4%B1r+%C3%87ar%C5%9F%C4%B1s%C4%B1/@41.0169862,28.9691598,17z/data=!3m1!4b1!4m5!3m4!1s0x14cab7663de8683f:0xa1b1f4b429c59afb!8m2!3d41.0169822!4d28.9713485",
 'aheste': "https://www.google.com/maps/place/Aheste/@41.0292198,28.9708812,17z/data=!3m1!4b1!4m5!3m4!1s0x14cab9e0ab337dcb:0xd824dbebd5f2405b!8m2!3d41.0292158!4d28.9730699",
 'ist': "https://www.google.com/maps/place/Istanbul+Airport/@41.2629649,28.7325955,15z/data=!3m1!4b1!4m6!3m5!1s0x409ffff60abc95a9:0x380ce02cc824e506!8m2!3d41.2761476!4d28.7287349!16s%2Fm%2F0q3_6fq",
 'hotel': "https://www.google.com/maps/place/Hotel+Ibrahim+Pasha/@41.0058984,28.9715986,17z/data=!3m1!4b1!4m9!3m8!1s0x14cab99797d1e859:0xec85a94111d74e25!5m2!4m1!1i2!8m2!3d41.0058984!4d28.9741735!16s%2Fg%2F1tk40nkg",
 'sultanahmet_sq': "https://www.google.com/maps/place/Piazza+Sultanahmet/@41.0072865,28.9771329,18z/data=!3m1!4b1!4m6!3m5!1s0x14cab9ed7c4b79d9:0x5ee51f40833177f0!8m2!3d41.0063286!4d28.9757051!16zL20vMDF4dDgy",
 'galata_tower': "https://www.google.com/maps/place/Torre+di+Galata/@41.025569,28.9715537,17z/data=!3m1!4b1!4m6!3m5!1s0x14cab9e7a7777c43:0x4c76cf3dcc8b330b!8m2!3d41.025569!4d28.9741286!16zL20vMDFmaHhi",
 'kadikoy_carsi': "https://www.google.com/maps/place/Kad%C4%B1k%C3%B6y+%C3%87ar%C5%9F%C4%B1/@40.9905926,29.0219138,17z/data=!4m10!1m2!2m1!1zS2FkxLFrw7Z5IMOHYXLFn8Sx!3m6!1s0x14cab900630cba19:0xd7d286ffc404c840!8m2!3d40.9905411!4d29.0251325!15sChJLYWTEsWvDtnkgw4dhcsWfxLFaFCISa2FkxLFrw7Z5IMOnYXLFn8SxkgEFYmF6YXKaASRDaGREU1VoTk1HOW5TMFZKUTBGblNVUmlObDkxY20xUlJSQULgAQD6AQQIABAW!16s%2Fg%2F11vm6pp3px",
 'ciya': "https://www.google.com/maps/place/%C3%87iya+Sofras%C4%B1/@40.9905926,29.0219138,17z/data=!4m6!3m5!1s0x14cab867a20b3a85:0x58aaaeb4b80c5113!8m2!3d40.989254!4d29.0241904!16s%2Fg%2F1td6_9_v",
 'moda': "https://www.google.com/maps/place/Kad%C4%B1k%C3%B6y+Moda+Sahil+Park%C4%B1+ve+Y%C3%BCr%C3%BCy%C3%BC%C5%9F+Yolu/@40.989254,29.0216155,17z/data=!4m6!3m5!1s0x14cab88a6b1a7fc5:0x2a8426d49e0a222a!8m2!3d40.980058!4d29.0269558!16s%2Fg%2F11c0wdlq59",
 'hamam': "https://www.google.com/maps/place/Ca%C4%9Falo%C4%9Flu+Hamam%C4%B1/@41.0105944,28.9727623,17z/data=!3m2!4b1!5s0x14cab99591ea8e1f:0x60c8cdaf1229e1cd!4m6!3m5!1s0x14cab995891a495d:0xaf74079aa7195acc!8m2!3d41.0105944!4d28.9753372!16s%2Fm%2F04y6x9x",
 'topkapi': "https://www.google.com/maps/place/Palazzo+Topkap%C4%B1/@41.0115195,28.980804,17z/data=!3m1!4b1!4m6!3m5!1s0x14cab9b8afa5f833:0x15aa1943c3015300!8m2!3d41.0115195!4d28.9833789!16zL20vMDFsZ2N3",
 'irene': "https://www.google.com/maps/place/Chiesa+di+Santa+Irene/@41.0115195,28.980804,17z/data=!3m1!5s0x14cab9bec4d7781b:0x16c19c3c040a5068!4m6!3m5!1s0x14cab9b92aba188d:0xff2435c63dde29e0!8m2!3d41.0096099!4d28.9811834!16zL20vMDhndjEz",
 'sofia': "https://www.google.com/maps/place/Basilica+di+Santa+Sofia/@41.008583,28.9776001,17z/data=!3m1!4b1!4m6!3m5!1s0x14cab9be92011c27:0x236e6f6f37444fae!8m2!3d41.008583!4d28.980175!16zL20vMGJyNXE",
 'cisterna': "https://www.google.com/maps/place/Basilica+Cisterna/@41.008384,28.9753031,17z/data=!3m1!4b1!4m6!3m5!1s0x14cab9bde0c66ac9:0x60c02fe1ee6d8471!8m2!3d41.008384!4d28.977878!16zL20vMDR4MTg4",
 'granbazar': "https://www.google.com/maps/place/Grande+Bazar+d'Istanbul/@41.0106848,28.9654932,17z/data=!4m8!3m7!1s0x14cab99162d70527:0x64c8680b5ac198ab!8m2!3d41.0106848!4d28.9680681!9m1!1b1!16zL20vMDF5bV84",
 'ali': "https://www.google.com/maps/place/Ali+Ocakba%C5%9F%C4%B1+Karak%C3%B6y/@41.0106848,28.9654932,17z/data=!4m6!3m5!1s0x14cab9e8f30c7905:0xb2c87d51a4ed4815!8m2!3d41.0224857!4d28.9727743!16s%2Fg%2F11b5pjl390",
 'camlica_camii': "https://www.google.com/maps/place/B%C3%BCy%C3%BCk+%C3%87aml%C4%B1ca+Camii/@41.0318425,29.0653576,16z/data=!4m10!1m2!2m1!1zQsO8ecO8ayDDh2FtbMSxY2EgQ2FtaWk!3m6!1s0x14cac8485a00c95d:0x6bd4079ef77d9446!8m2!3d41.03469!4d29.07265!15sChdCw7x5w7xrIMOHYW1sxLFjYSBDYW1paVoZIhdiw7x5w7xrIMOnYW1sxLFjYSBjYW1paZIBCGJ1c19zdG9wmgFEQ2k5RFFVbFJRVU52WkVOb2RIbGpSamx2VDJ0YWNHSlhSbmRqU0hCcVpWVndTRlpIVG5kVU0wRTFUbnBLZW1GclJSQULgAQD6AQQIABA6!16s%2Fg%2F11b7q7j920",
 'camlica_hill': "https://www.google.com/maps/place/Collina+di+%C3%87aml%C4%B1ca/data=!4m7!3m6!1s0x14cac9a54a01fc33:0xcf23399c76e05ec7!8m2!3d41.0274543!4d29.0689626!16s%2Fg%2F11rl7d7bxq",
 'ippodromo': "https://www.google.com/maps/place/Piazza+Sultanahmet/@41.0072865,28.9771329,18z/data=!3m1!4b1!4m6!3m5!1s0x14cab9ed7c4b79d9:0x5ee51f40833177f0!8m2!3d41.0063286!4d28.9757051!16zL20vMDF4dDgy",
 'bluemosque': "https://www.google.com/maps/place/Moschea+Blu/@41.0056607,28.9772861,17z/data=!4m10!1m2!2m1!1sSultan+Ahmet+Camii+Blue+Mosque+Istanbul!3m6!1s0x14cab9bd6570f4e1:0xe52df7368a157ca4!8m2!3d41.0054096!4d28.9768138!15sCidTdWx0YW4gQWhtZXQgQ2FtaWkgQmx1ZSBNb3NxdWUgSXN0YW5idWxaKSInc3VsdGFuIGFobWV0IGNhbWlpIGJsdWUgbW9zcXVlIGlzdGFuYnVskgEGbW9zcXVlmgFEQ2k5RFFVbFJRVU52WkVOb2RIbGpSamx2VDI1S01XSlVhRFJSTWpWdFlXcFNORkY2Um14UFNGcDJZV3BuTUUxVlJSQULgAQD6AQQIABBE!16zL20vMDF5ZnZf",
 'dolmabahce': "https://www.google.com/maps/place/Dolmabah%C3%A7e/@41.0391643,29.0004594,17z/data=!3m1!4b1!4m6!3m5!1s0x14cab7761a3b7de3:0xdcd33e38cf3b830b!8m2!3d41.0391643!4d29.0004594!16zL20vMDJxYmZt",
 'suleymaniye': "https://www.google.com/maps/place/Moschea+di+Solimano/@41.016047,28.9639711,17z/data=!3m1!4b1!4m6!3m5!1s0x14cab98d3ac01031:0x8accf5042157cfed!8m2!3d41.016047!4d28.9639711!16zL20vMDJxNm1i",
 'hamdi': "https://www.google.com/maps/place/Hamdi+Restaurant+-+Emin%C3%B6n%C3%BC/@41.017173,28.969859,17z/data=!3m1!4b1!4m6!3m5!1s0x14cab9ec83cac31d:0xe3c65d9af8d24110!8m2!3d41.017173!4d28.969859!16s%2Fg%2F1tp5nxv1",
 'serica': "https://www.google.com/maps/place/Serica+Restaurant/@41.0236503,28.9744862,17z/data=!3m1!4b1!4m6!3m5!1s0x14cab921ba207457:0x9b74a022e2ae879a!8m2!3d41.0236503!4d28.9744862!16s%2Fg%2F11t7cp7qc1",
 'galata_bridge': "https://www.google.com/maps/place/Ponte+di+Galata/@41.020922,28.973857,17z/data=!4m10!1m2!2m1!1sGalata+Koprusu+Galata+Bridge+Istanbul!3m6!1s0x14cab9ebc160871b:0x9500f83c603869a0!8m2!3d41.0200155!4d28.9732201!15sCiVHYWxhdGEgS29wcnVzdSBHYWxhdGEgQnJpZGdlIElzdGFuYnVsWiciJWdhbGF0YSBrb3BydXN1IGdhbGF0YSBicmlkZ2UgaXN0YW5idWySAQZicmlkZ2WaAURDaTlEUVVsUlFVTnZaRU5vZEhsalJqbHZUMnBzVFZadGVFbE5WMVl3VFZSU01GbFhjelJXVlVsNlVteEtiRTVYWXhBQuABAPoBBQjxAhBF!16zL20vMDM5OXE2",
 'rustem': "https://www.google.com/maps/place/Moschea+di+R%C3%BCstem+Pasci%C3%A0/@41.0175772,28.9688269,17z/data=!3m1!4b1!4m6!3m5!1s0x14cab9ecf51a4aa9:0x61d8d50a5724c75!8m2!3d41.0175772!4d28.9688269!16zL20vMDU2bXNm",
 'vefa': "https://www.google.com/maps/place/Vefa+Bozacisi/@41.0153183,28.9584202,17z/data=!3m1!4b1!4m6!3m5!1s0x14cab98ca0601535:0x3a89e3f928f8d174!8m2!3d41.0153183!4d28.9584202!16s%2Fg%2F1tf2pkgx",
}

# key: (display name, search query used for search fallback and for directions)
PLACES = {
 'zeyrekhane': ('Zeyrekhane', 'Zeyrekhane, Zeyrek, Fatih, Istanbul'),
 'valente': ('Acquedotto di Valente', 'Valens Aqueduct, Fatih, Istanbul'),
 'zeyrek': ('Moschea Zeyrek (Pantocratore)', 'Zeyrek Mosque, Fatih, Istanbul'),
 'fatih_camii': ('Moschea di Fatih', 'Fatih Mosque, Istanbul'),
 'fener_school': ('Liceo Greco di Fener', 'Phanar Greek Orthodox College, Fener, Istanbul'),
 'mongoli': ('Santa Maria dei Mongoli', 'Church of St. Mary of the Mongols, Fener, Istanbul'),
 'patriarcato': ('Patriarcato Ecumenico', 'Ecumenical Patriarchate of Constantinople, Fener, Istanbul'),
 'iron_church': ('Chiesa bulgara di Santo Stefano', 'Bulgarian St. Stephen Church, Balat, Istanbul'),
 'balat': ('Balat, Merdivenli Yokuş', 'Merdivenli Yokuş, Balat, Istanbul'),
 'balat_tram': ('Fermata tram T5 Balat', 'Balat tram stop T5, Istanbul'),
 'sabahattin': ('Balıkçı Sabahattin', 'Balıkçı Sabahattin, Cankurtaran, Istanbul'),
 'giritli': ('Giritli', 'Giritli Restaurant, Cankurtaran, Istanbul'),
 'khorasani': ('Khorasani', 'Khorasani Restaurant, Sultanahmet, Istanbul'),
 'murver': ('Mürver', 'Mürver Restaurant, Kemankeş Caddesi, Karaköy, Istanbul'),
 'pandeli': ('Pandeli', 'Pandeli, Mısır Çarşısı, Istanbul'),
 'aheste': ('Aheste', 'Aheste, Beyoğlu, Istanbul'),
 'planet': ("Planet Parking", "Planet Parking, Via del Gregge 19, Lonate Pozzolo"),
 'mxp': ("Malpensa Terminal 1", "Aeroporto di Milano Malpensa Terminal 1"),
 'ist': ("Istanbul Airport (IST)", "Istanbul Airport IST, Istanbul"),
 'hotel': ("Hotel Ibrahim Pasha", "Hotel Ibrahim Pasha, Terzihane Sokak 7, Sultanahmet, Istanbul"),
 'sultanahmet_sq': ("Piazza Sultanahmet", "Sultanahmet Meydanı, Istanbul"),
 'galata_tower': ("Torre di Galata", "Galata Tower, Istanbul"),
 'galata_bridge': ("Ponte di Galata", "Galata Bridge, Istanbul"),
 'hocapasa': ("Hocapaşa Sokak", "Hocapaşa Sokak, Hoca Paşa, Sirkeci, Fatih, Istanbul"),
 'hafiz': ("Hafız Mustafa 1864 Sirkeci", "Hafız Mustafa 1864 Sirkeci, Muradiye Caddesi, Istanbul"),
 'palude': ("Palude Sultanahmet", "Palude Sultanahmet, Istanbul"),
 'eminonu_pier': ("Molo di Eminönü", "Eminönü Ferry Pier, Istanbul"),
 'kadikoy_pier': ("Molo di Kadıköy", "Kadıköy Ferry Pier, Istanbul"),
 'kabatas_pier': ("Molo di Kabataş", "Kabataş Ferry Pier, Istanbul"),
 'yenikapi_marmaray': ("Stazione Marmaray di Yenikapı", "Yenikapı Marmaray İstasyonu, Istanbul"),
 'kadikoy_metro': ("Metro M4 Kadıköy", "Kadıköy Metro İstasyonu M4, Istanbul"),
 'uskudar_pier': ("Molo di Üsküdar", "Üsküdar Ferry Pier, Istanbul"),
 'camlica_tower': ("Torre di Çamlıca", "Çamlıca Tower, Üsküdar, Istanbul"),
 'camlica_camii': ("Büyük Çamlıca Camii", "Büyük Çamlıca Camii, Üsküdar, Istanbul"),
 'camlica_hill': ("Collina di Çamlıca", "Çamlıca Tepesi, Üsküdar, Istanbul"),
 'kadikoy_carsi': ("Mercato di Kadıköy (Çarşı)", "Kadıköy Çarşı, Istanbul"),
 'ciya': ("Çiya Sofrası", "Çiya Sofrası, Kadıköy, Istanbul"),
 'moda': ("Moda e lungomare", "Moda, Kadıköy, Istanbul"),
 'hamam': ("Cağaloğlu Hamamı", "Cağaloğlu Hamamı, Istanbul"),
 'ippodromo': ("Ippodromo (At Meydanı)", "Hippodrome of Constantinople, Sultanahmet, Istanbul"),
 'topkapi': ("Palazzo Topkapı", "Topkapı Palace, Istanbul"),
 'irene': ("Santa Irene", "Hagia Irene, Istanbul"),
 'sofia': ("Santa Sofia", "Hagia Sophia, Sultanahmet, Istanbul"),
 'cisterna': ("Cisterna Basilica", "Basilica Cistern, Yerebatan Sarnıcı, Istanbul"),
 'granbazar': ("Gran Bazar", "Grand Bazaar Nuruosmaniye Gate, Istanbul"),
 'vefa': ("Vefa Bozacısı", "Vefa Bozacısı, Vefa Caddesi 66, Istanbul"),
 'ali': ("Ali Ocakbaşı Karaköy", "Ali Ocakbaşı Karaköy, Istanbul"),
 'bluemosque': ("Moschea Blu", "Blue Mosque, Sultanahmet Camii, Istanbul"),
 'kabatas_tram': ("Fermata tram Kabataş", "Kabataş Tram Station, Istanbul"),
 'dolmabahce': ("Palazzo Dolmabahçe", "Dolmabahçe Palace, Istanbul"),
 'eminonu': ("Eminönü", "Eminönü, Istanbul"),
 'gulluoglu': ("Karaköy Güllüoğlu", "Karaköy Güllüoğlu, Kemankeş Caddesi, Istanbul"),
 'spice': ("Bazar delle Spezie (Mısır Çarşısı)", "Spice Bazaar, Mısır Çarşısı, Eminönü, Istanbul"),
 'rustem': ("Moschea di Rüstem Paşa", "Rüstem Paşa Mosque, Istanbul"),
 'hamdi': ("Hamdi Restaurant", "Hamdi Restaurant, Eminönü, Istanbul"),
 'balik': ("Balık ekmek a Eminönü", "Tarihi Eminönü Balık Ekmek, Istanbul"),
 'suleymaniye': ("Moschea di Süleymaniye", "Süleymaniye Mosque, Istanbul"),
 'karakoy': ("Karaköy", "Karaköy, Istanbul"),
 'serica': ("Serica Karaköy", "Serica Karaköy, Istanbul"),
 'kennedy': ("Kennedy Caddesi", "Kennedy Caddesi, Fatih, Istanbul"),
 'karakoy_lokantasi': ("Karaköy Lokantası", "Karaköy Lokantası, Kemankeş Caddesi, Istanbul"),
 'rakofoli': ("Rakofoli", "Rakofoli, Karaköy, Istanbul"),
 'mukellef': ("Mükellef Karaköy", "Mükellef Karaköy, Istanbul"),
 'senden': ("Sen'den Karaköy", "Sen'den Karaköy, Istanbul"),
 'sarayburnu': ("Sarayburnu", "Sarayburnu Parkı, Fatih, Istanbul"),
 'sirkeci_pier': ("Lungomare di Sirkeci", "Sirkeci İskelesi, Fatih, Istanbul"),
 'nisantasi_sq': ("Piazza Abdi İpekçi, Nişantaşı", "Abdi İpekçi Caddesi, Nişantaşı, Şişli, Istanbul"),
 'vezneciler': ("Metro Vezneciler (M2)", "Vezneciler Metro İstasyonu, Fatih, Istanbul"),
 'consolato': ("Consolato Generale d'Italia a Istanbul", "Consolato Generale d'Italia, İstiklal Caddesi, Istanbul"),
}

def place_url(key):
    if key in EXACT:
        return clean(EXACT[key])
    return "https://www.google.com/maps/search/?api=1&query=" + quote(PLACES[key][1], safe='')

def dir_url(o, d, mode):
    return ("https://www.google.com/maps/dir/?api=1&origin=" + quote(PLACES[o][1], safe='') +
            "&destination=" + quote(PLACES[d][1], safe='') + "&travelmode=" + mode)
