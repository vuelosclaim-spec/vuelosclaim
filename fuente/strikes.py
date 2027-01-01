"""Strike calendar page (ES + EN): upcoming air-travel strikes affecting Spain/UK/Europe + what you're owed.
Linkable, newsjackable asset. Update STRIKES and UPDATED when news changes.
"""
import json
import strikes_i18n as X
from html import escape as e

UPDATED = {"es": "1 de enero de 2027", "en": "1 January 2027", "iso": "2027-01-01"}
# Aer Lingus: the union that called the strike (Fórsa, 16 Dec 2026). It gives both dates and the hours of the 26th; the hours of the 23rd come from the press.
SRC_FORSA = "https://www.forsa.ie/second-aer-lingus-stoppage-on-st-stephens-day/"
SRC_MIN = "https://www.transportes.gob.es/aviacion-civil/informacion-util-al-pasajero/huelga-servicios-minimos"
# Official sources only: Spain's Transport Ministry, Italy's Transport Ministry strike calendar (Osservatorio sui conflitti
# sindacali), the union that called the strike (CCOO for 11-N, Unite for Leeds Bradford).
SRC_IT = "https://www.mit.gov.it/come-fare-per/trasporti/calendario-scioperi-trasporti"
SRC_GEN = "https://huelga.ccoo.es/"
# December: Portugal's labour ministry (DGERT) minimum-services order for the easyJet cabin crew strike.
SRC_DGERT = "https://www.dgert.gov.pt/despacho-sm-n-o-51-25-09-easyjet_snpvac-greve-de-3-a-6-de-outubro-e-de-19-a-23-dezembro"
# easyJet cabin crew, 30 Dec 2026 - 3 Jan 2027: government order no. 81 of 21 Dec 2026 (confirms the dates and sets minimum services; flight detail is in its PDF).
SRC_DGERT81 = "https://www.dgert.gov.pt/despacho-sm-n-o-81-21-12-snpvac_easyjet-greve-30-e-31-de-dezembro-de-2026-e-1-2-e-3-de-janeiro-de-2027"
SRC_DGERT83 = "https://www.dgert.gov.pt/despacho-sm-n-o-83-24-12-sitava_ryanair-e-groundlink-greve-27-e-28-de-dezembro-de-2026"
SRC_SATA = "https://www.azoresairlines.pt/en/handling_strike_contingency-plan"
# El Prat security filters (I-SEC): notice of the strike by the union that called it (CSIF, 3 Dec 2026).
SRC_CSIF_BCN = "https://www.csif.es/es/articulo/cataluna/general/101283"
# CSIF, 9 Dec 2026: gives the 90% minimum services.
SRC_CSIF_BCN2 = "https://www.csif.es/es/articulo/cataluna/general/101444"
# Barajas baggage system: Transport Ministry order signed 4 Dec 2026, in force 11 Dec 2026 - 31 Jan 2027. New hours from 11 Dec; 50% minimum services.
SRC_OUTSMART = "https://cdn.transportes.gob.es/portal-web-transportes/aereo/huelga-servicios-minimos/2026/60_26-12-11%20--Resoluci%C3%B3n%20OUTSMART%20-SATE-MAD_vi.pdf"
SRC_SNPNC = "https://snpnc.org/ics-nos-specificites-enfin-reconnues-nous-levons-le-preavis/"
SRC_SPAF = "https://syndicatspaf.com/wp-content/uploads/2026/12/Preavis-de-greve-du-SPAF-%E2%80%93-Defendons-nos-indemnites-de-fin-de-carriere-Mobilisation-du-17-au-26-decembre-2026_compressed.pdf"
SRC_SITAVA = "https://www.sitava.pt/press_page/20/ryanair"  # SITAVA (union that called it), communiqué no. 3 of 11 Dec 2026
# Argentina: the union that called the strike (ATE, 9 Dec 2026). ATE says 15–31 Dec; its secretary general put the start back to 17 Dec (press, 14 Dec).
SRC_ATE = "https://ate.org.ar/261208-paro-aeropuertos/"
# Italy, 1-3 Feb 2027: USB Trasporti (union that called it, 30 Nov 2026) confirms the three days for every transport sector. The air slot
# (3 Feb, 10:00-14:00) is on Italy's MIT calendar (scioperi.mit.gov.it, USB Lavoro Privato, proclaimed 22 Nov 2026; checked 23 Dec 2026).
SRC_USB = "https://www.usb.it/leggi-notizia/diritto-di-sciopero-arrivano-le-prime-contestazioni-ai-lavoratori-usb-trasporti-non-si-ferma-e-rilancia-4-dicembre-sciopero-nazionale-24-ore-12-dicembre-manifestazione-nazionale-a-roma-1253.html"
SRC_LBA = "https://www.unitetheunion.org/news-events/news/2026/october/leeds-bradford-airport-strikes-suspended-for-talks"

# date_sort, ES when, EN when, ES what, EN what, where, kind(airline|atc|airport|general), status ES, status EN, source[, (guide ES, guide EN)]
STRIKES = [
    ("2026-10-01", "Hasta el 31 ene 2027", "Until 31 Jan 2027", "Control aéreo de torre (SAERCO), huelga indefinida", "Control tower staff (SAERCO), open-ended strike",
     "Jerez, A Coruña, Sevilla, Vigo, Fuerteventura, Lanzarote, La Palma, Madrid-Cuatro Vientos", "atc", "Con servicios mínimos (prorrogados hasta el 31 ene 2027)", "Minimum services set (extended to 31 Jan 2027)", SRC_MIN),
    ("2026-10-01", "Hasta el 30 nov", "Until 30 Nov", "Handling de Groundforce en El Prat (CGT), indefinida", "Groundforce ground handling at El Prat (CGT), open-ended",
     "Barcelona-El Prat", "airport", "Con servicios mínimos hasta el 30 nov; sin prórroga publicada", "Minimum services until 30 Nov; no extension published", SRC_MIN),
    ("2026-10-01", "Hasta el 31 ene 2027 (lun, jue, vie, sáb, dom)", "Until 31 Jan 2027 (Mon, Thu, Fri, Sat, Sun)", "Sistema de equipajes de Barajas (Outsmart), paros de 06:00–07:00, 14:00–15:00 y 22:00–23:00",
     "Barajas baggage system (Outsmart), stoppages 06:00–07:00, 14:00–15:00 and 22:00–23:00", "Madrid-Barajas", "airport", "Horario nuevo desde el 11 dic; servicios mínimos del 50 % de la plantilla de mantenimiento hasta el 31 ene 2027", "New hours since 11 Dec; minimum services of 50% of maintenance staff until 31 Jan 2027", SRC_OUTSMART),
    ("2026-11-25", "Desde el 25 nov (23:00)", "From 25 Nov (23:00)", "Limpieza de las terminales T1, T2 y T3 (Serveo), comité de empresa",
     "Cleaning staff at terminals T1, T2 and T3 (Serveo), works council", "Madrid-Barajas", "airport", "Desconvocada el 26 nov tras un preacuerdo con Serveo, según el sindicato USO", "Called off on 26 Nov after a preliminary deal with Serveo, according to the USO union", SRC_MIN),
    ("2026-11-17", "17–20 nov, toda la jornada", "17–20 Nov, all day", "Limpieza del aeropuerto (huelga del sector de limpieza de Bizkaia, ELA)", "Airport cleaning staff (Bizkaia cleaning sector strike, ELA union)",
     "Bilbao", "airport", "Con servicios mínimos", "Minimum services set", SRC_MIN),
    ("2026-11-20", "20 nov, toda la jornada", "20 Nov, all day", "Huelga general en Italia (CGIL)", "General strike in Italy (CGIL union)",
     "Toda Italia", "general", "Convocada; no consta en el calendario del transporte aéreo, efecto en los vuelos sin confirmar", "Called; not listed in the air transport calendar, effect on flights not confirmed", SRC_IT),
    ("2026-11-21", "21 nov, 13:00–17:00", "21 Nov, 13:00–17:00", "Control aéreo de Italia (ENAV), huelga nacional (Filt CGIL y UGL TA)", "Italian air traffic control (ENAV), national strike (Filt CGIL and UGL TA)",
     "Toda Italia", "atc", "Desconvocada según los sindicatos; el calendario oficial del MIT aún la recoge", "Called off according to the unions; Italy's official MIT calendar still lists it", SRC_IT),
    ("2026-11-22", "22 nov, 13:00–17:00", "22 Nov, 13:00–17:00", "Control aéreo (ENAV) en Malpensa", "Air traffic control (ENAV) at Malpensa",
     "Milán-Malpensa (Italia)", "atc", "Convocada; reducida de 24 h a 4 h", "Scheduled; cut from 24 h to 4 h", SRC_IT),
    ("2026-11-22", "22 nov, 24 h", "22 Nov, 24 h", "Personal de seguridad del aeropuerto (Sicuritalia IVRI)", "Airport security staff (Sicuritalia IVRI)",
     "Venecia (Italia)", "airport", "Desconvocada (revocación publicada el 19 nov)", "Called off (revocation published 19 Nov)", SRC_IT),
    ("2026-11-22", "22 nov, 24 h", "22 Nov, 24 h", "Handling y personal de Toscana Aeroporti, GH Toscana y Consulta (USB)", "Toscana Aeroporti, GH Toscana and Consulta ground staff (USB)",
     "Pisa y Florencia (Italia)", "airport", "Desconvocada según los sindicatos; el calendario oficial del MIT aún la recoge", "Called off according to the unions; Italy's official MIT calendar still lists it", SRC_IT),
    ("2026-11-25", "25 nov, 00:00–23:59", "25 Nov, 00:00–23:59", "Personal de Aviación Civil de Grecia (OSYPA), dentro de la huelga general de 24 h de ADEDY",
     "Greek Civil Aviation Authority staff (OSYPA), joining the ADEDY 24-hour general strike",
     "Toda Grecia", "general", "Convocada; el sindicato garantiza un tercio del servicio; sin lista de vuelos cancelados",
     "Called; the union guarantees one third of normal service; no list of cancelled flights", "https://osypa.gr/enimerosi/anakoinoseis/item/1152-%CE%B7-%CE%BF%CF%83%CF%85%CF%80%CE%B1-%CF%83%CF%84%CE%B7%CE%BD-24%CF%89%CF%81%CE%B7-%CE%B1%CF%80%CE%B5%CF%81%CE%B3%CE%B9%CE%B1-%CF%84%CE%B7%CF%83-%CE%B1%CE%B4%CE%B5%CE%B4%CF%85-%CF%84%CE%B5%CF%84%CE%B1%CF%81%CF%84%CE%B7-25-%CE%BD%CE%BF%CE%B5%CE%BC%CE%B2%CF%81%CE%B9%CE%BF%CF%85-2026"),
    ("2026-11-26", "26–29 nov, toda la jornada", "26–29 Nov, all day", "Handling de SATA en los aeropuertos de Azores (SITAVA y SINTAC)", "SATA ground handling at Azores airports (SITAVA and SINTAC)",
     "Azores (Portugal)", "airport", "Convocada; SATA permite cambiar el vuelo sin coste", "Called; SATA allows free rebooking", SRC_SATA),
    ("2026-12-04", "4 dic, 00:00–23:59", "4 Dec, 00:00–23:59", "Huelga general en Italia (CUB, SGB, SI-COBAS y otros sindicatos de base), incluye el transporte aéreo", "General strike in Italy (CUB, SGB, SI-COBAS and other grassroots unions), air transport included",
     "Toda Italia", "general", "Convocada; ENAC confirma 24 h en el transporte aéreo; garantizados los vuelos con salida de 7:00 a 10:00 y de 18:00 a 21:00 y los intercontinentales de llegada", "Called; ENAC confirms 24 h for air transport; flights departing 07:00–10:00 and 18:00–21:00 and incoming long-haul flights are guaranteed", "https://www.enac.gov.it/app/uploads/2026/11/Comunicazione-Sciopero-generale-del-4-dicembre-2026-24-ore-Handling.pdf"),
    ("2026-12-04", "4 dic – 7 ene 2027", "4 Dec – 7 Jan 2027", "Vigilantes de los filtros de seguridad (I-SEC, lote 4), huelga convocada por el comité con CSIF",
     "Security screening staff (I-SEC, lot 4), strike called by the works committee with CSIF",
     "Barcelona-El Prat", "airport", "Huelga de nuevo el 1 ene pese al acuerdo del 22 dic; servicios mínimos del 90 %; I-SEC espera desconvocar de forma definitiva los paros del 5, 6 y 7 ene, según EFE (1 ene)", "On strike again on 1 Jan despite the 22 Dec agreement; minimum services of 90%; I-SEC expects the stoppages on 5, 6 and 7 Jan to be called off for good, according to EFE (1 Jan)", SRC_CSIF_BCN2),
    ("2026-12-14", "14 dic, 24 h", "14 Dec, 24 h", "Handling de Aviation Services (FAST-CONFSAL)", "Aviation Services ground handling (FAST-CONFSAL)",
     "Roma-Fiumicino (Italia)", "airport", "Convocada", "Scheduled", SRC_IT),
    ("2026-12-15", "15 dic, 24 h", "15 Dec, 24 h", "Control aéreo (ENAV) en Bolonia (UILT-UIL)", "Air traffic control (ENAV) at Bologna (UILT-UIL)",
     "Bolonia (Italia)", "atc", "Convocada", "Scheduled", SRC_IT),
    ("2026-12-16", "16 dic, 11:00–15:00", "16 Dec, 11:00–15:00", "Limpieza del aeropuerto de Bolonia", "Bologna airport cleaning staff",
     "Bolonia (Italia)", "airport", "Convocada", "Scheduled", SRC_IT),
    ("2026-12-17", "17–26 dic", "17–26 Dec", "Tripulantes de cabina de Air France (intersindical UNSA PNC y SNPNC-FO)", "Air France cabin crew (UNSA PNC and SNPNC-FO unions)",
     "Francia (vuelos de Air France)", "airline", "Desconvocada: los sindicatos levantaron el preaviso el 12 dic", "Called off: the unions lifted the strike notice on 12 Dec", SRC_SNPNC),
    ("2026-12-17", "17 dic 00:00 – 26 dic 23:59 (hora de París)", "17 Dec 00:00 – 26 Dec 23:59 (Paris time)", "Pilotos de Air France (SPAF y SNPL)", "Air France pilots (SPAF and SNPL unions)",
     "Francia (vuelos de Air France)", "airline", "Desconvocada: SPAF y SNPL levantaron el preaviso el 12 dic", "Called off: SPAF and SNPL lifted the strike notice on 12 Dec", SRC_SPAF),
    ("2026-12-17", "17–31 dic", "17–31 Dec", "Personal de la autoridad de aviación civil argentina (ANAC), sindicato ATE: guiado de aviones en tierra, bomberos e inspección",
     "Argentine civil aviation authority (ANAC) staff, ATE union: aircraft marshalling, fire crews and inspection",
     "Argentina (24 aeropuertos, incluidos Ezeiza y Aeroparque)", "airport", "Suspendida: el Gobierno dictó el 21 dic la conciliación obligatoria por 15 días y ATE la acata; próxima audiencia el 4 ene, según la prensa argentina", "Suspended: on 21 Dec the Government ordered 15 days of compulsory conciliation and ATE is complying; next hearing on 4 Jan, according to the Argentine press", SRC_ATE),
    ("2026-12-19", "19–23 dic", "19–23 Dec", "Tripulantes de cabina de easyJet con base en Portugal (SNPVAC)", "easyJet cabin crew based in Portugal (SNPVAC)",
     "Lisboa, Oporto y Faro (Portugal)", "airline", "Desconvocada por el sindicato el 18 nov; puede convocar nuevas acciones", "Called off by the union on 18 Nov; it may call new action", SRC_DGERT,
     ("/huelga-easyjet-portugal-diciembre/", "/en/easyjet-portugal-strike-december/")),
    ("2026-12-23", "23 dic, 5:00–17:00 (hora de Irlanda)", "23 Dec, 05:00–17:00 (Irish time)", "Tripulantes de cabina y personal de oficinas de Aer Lingus (Fórsa), 12 horas; trabajo a reglamento desde ese día", "Aer Lingus cabin crew and office staff (Fórsa), 12 hours; work-to-rule from this day",
     "Irlanda (vuelos de Aer Lingus)", "airline", "Desconvocada: Fórsa la retiró el 18 dic tras un acuerdo en la WRC, según la prensa irlandesa", "Called off: Fórsa withdrew it on 18 Dec after an agreement at the WRC, according to the Irish press", SRC_FORSA),
    # Overtime strike: same SITAVA communiqué as the 27–28 Dec row; its dates come from the Lusa news agency report on it (Observador, 11 Dec 2026).
    ("2026-12-25", "25 dic – 31 ene 2027, solo horas extra", "25 Dec – 31 Jan 2027, overtime only", "Horas extra del personal de tierra (handling) de Ryanair y Groundlink en Portugal (SITAVA)", "Overtime by Ryanair and Groundlink ground handling staff in Portugal (SITAVA)",
     "Portugal (bases de Ryanair)", "airport", "Convocada por el sindicato el 11 dic, según la agencia Lusa; servicios mínimos aún no publicados", "Called by the union on 11 Dec, according to the Lusa news agency; minimum services not yet published", SRC_SITAVA),
    ("2026-12-26", "26 dic, 5:00–19:00 (hora de Irlanda)", "26 Dec, 05:00–19:00 (Irish time)", "Tripulantes de cabina y personal de oficinas de Aer Lingus (Fórsa), 14 horas", "Aer Lingus cabin crew and office staff (Fórsa), 14 hours",
     "Irlanda (vuelos de Aer Lingus)", "airline", "Desconvocada: Fórsa la retiró el 18 dic tras un acuerdo en la WRC, según la prensa irlandesa", "Called off: Fórsa withdrew it on 18 Dec after an agreement at the WRC, according to the Irish press", SRC_FORSA),
    ("2026-12-27", "27–28 dic, 48 h", "27–28 Dec, 48 h", "Personal de tierra (handling) de Ryanair y Groundlink en Portugal (SITAVA)", "Ryanair and Groundlink ground handling staff in Portugal (SITAVA)",
     "Portugal (bases de Ryanair)", "airport", "Convocada; el Gobierno portugués fijó servicios mínimos el 24 dic (despacho n.º 83 de la DGERT): 86 vuelos (43 rotaciones) en Lisboa, Oporto, Faro y Funchal, según el sindicato", "Called; the Portuguese government set minimum services on 24 Dec (DGERT order no. 83): 86 flights (43 rotations) at Lisbon, Porto, Faro and Funchal, according to the union", SRC_DGERT83),
    ("2026-12-30", "30 dic – 3 ene 2027", "30 Dec – 3 Jan 2027", "Tripulantes de cabina de easyJet en Portugal (SNPVAC), cinco días", "easyJet cabin crew in Portugal (SNPVAC), five days",
     "Portugal (bases de easyJet)", "airline", "En curso; servicios mínimos fijados el 21 dic; easyJet ha cancelado 280 vuelos y prevé operar en torno al 61 % de los programados, según la aerolínea (Lusa, 29 dic)", "Under way; minimum services set on 21 Dec; easyJet has cancelled 280 flights and expects to operate about 61% of its schedule, according to the airline (Lusa, 29 Dec)", SRC_DGERT81,
     ("/huelga-easyjet-portugal-diciembre/", "/en/easyjet-portugal-strike-december/")),
    ("2027-01-15", "15 ene 2027, 24 h", "15 Jan 2027, 24 h", "Control aéreo de Italia (ENAV), huelga nacional (UILT-UIL)", "Italian air traffic control (ENAV), national strike (UILT-UIL)",
     "Toda Italia", "atc", "Convocada", "Scheduled", SRC_IT),
    ("2027-01-15", "15 ene 2027, 24 h (Padua y Roma: 13:00–17:00)", "15 Jan 2027, 24 h (Padua and Rome: 13:00–17:00)", "Control aéreo (ENAV) en Nápoles, Bari, Linate y los centros de control de Padua y Roma (UILT-UIL)",
     "Air traffic control (ENAV) at Naples, Bari, Linate and the Padua and Rome control centres (UILT-UIL)",
     "Nápoles, Bari, Milán-Linate, Padua y Roma (Italia)", "atc", "Convocada", "Scheduled", SRC_IT),
    # Palermo airport security (Securpol, OSR UILTUCS-UIL): Italy's MIT strike calendar, proclaimed 9 Dec 2026 (15 Jan) and 22 Dec 2026 (19 Feb).
    ("2027-01-15", "15 ene 2027, toda la jornada", "15 Jan 2027, all day", "Vigilantes de seguridad del aeropuerto (Securpol), sindicato UILTUCS-UIL",
     "Airport security staff (Securpol), UILTUCS-UIL union",
     "Palermo (Italia)", "airport", "Convocada", "Scheduled", SRC_IT),
    ("2027-02-19", "19 feb 2027, 00:01–23:39", "19 Feb 2027, 00:01–23:39", "Vigilantes de seguridad del aeropuerto (Securpol), sindicato UILTUCS-UIL, segunda jornada",
     "Airport security staff (Securpol), UILTUCS-UIL union, second day",
     "Palermo (Italia)", "airport", "Convocada el 22 dic", "Called on 22 Dec", SRC_IT),
    ("2027-01-15", "15 ene 2027, 24 h", "15 Jan 2027, 24 h", "Mantenimiento de los sistemas de control aéreo (Techno Sky, grupo ENAV)", "Air traffic control systems maintenance staff (Techno Sky, ENAV group)",
     "Toda Italia", "atc", "Convocada", "Scheduled", SRC_IT),
    ("2027-02-03", "3 feb 2027, 10:00–14:00", "3 Feb 2027, 10:00–14:00", "Personal del transporte aéreo (USB), dentro de la huelga de todo el transporte del 1 al 3 de febrero", "Air transport staff (USB), part of the 1–3 February strike across all transport",
     "Toda Italia", "general", "Convocada; el calendario oficial del Ministerio de Transportes italiano confirma el sector aéreo el 3 feb de 10:00 a 14:00", "Called; Italy's official Transport Ministry calendar confirms air transport on 3 Feb, 10:00–14:00", SRC_IT),
]

# English for the "where" column (the table above keeps it in Spanish); every place must have a translation (test_mantenimiento.py)
WHERE_EN = {
    "Barcelona-El Prat": "Barcelona-El Prat", "Madrid-Barajas": "Madrid-Barajas", "Bilbao": "Bilbao",
    "Jerez, A Coruña, Sevilla, Vigo, Fuerteventura, Lanzarote, La Palma, Madrid-Cuatro Vientos":
        "Jerez, A Coruña, Seville, Vigo, Fuerteventura, Lanzarote, La Palma, Madrid-Cuatro Vientos",
    "Irlanda (vuelos de Aer Lingus)": "Ireland (Aer Lingus flights)",
    "Leeds Bradford (Reino Unido)": "Leeds Bradford (UK)", "Bari (Italia)": "Bari (Italy)", "Toda Italia": "All of Italy",
    "Milán-Malpensa (Italia)": "Milan Malpensa (Italy)", "Venecia (Italia)": "Venice (Italy)", "Pisa y Florencia (Italia)": "Pisa and Florence (Italy)",
    "Roma-Fiumicino (Italia)": "Rome Fiumicino (Italy)", "Bolonia (Italia)": "Bologna (Italy)",
    "Nápoles, Bari, Milán-Linate, Padua y Roma (Italia)": "Naples, Bari, Milan Linate, Padua and Rome (Italy)",
    "Palermo (Italia)": "Palermo (Italy)",
    "Lisboa, Oporto y Faro (Portugal)": "Lisbon, Porto and Faro (Portugal)",
    "Azores (Portugal)": "Azores (Portugal)",
    "Portugal (bases de Ryanair)": "Portugal (Ryanair bases)",
    "Portugal (bases de easyJet)": "Portugal (easyJet bases)",
    "Toda Grecia": "All of Greece",
    "Argentina (24 aeropuertos, incluidos Ezeiza y Aeroparque)": "Argentina (24 airports, including Ezeiza and Aeroparque)",
    "Francia (vuelos de Air France)": "France (Air France flights)",
    "Toda España: posible impacto en tierra y en el transporte al aeropuerto": "All of Spain: possible impact on ground services and transport to the airport",
}

# Internal links from the calendar to the airport and airline pages (more useful pages per visit). Keys are the names as shown.
LINKS = {
    "es": {"Barcelona-El Prat": "/retraso-vuelo-aeropuerto-barcelona-el-prat/", "Bilbao": "/retraso-vuelo-aeropuerto-bilbao/", "Madrid-Barajas": "/retraso-vuelo-aeropuerto-madrid-barajas/",
           "Jerez": "/retraso-vuelo-aeropuerto-jerez/", "Sevilla": "/retraso-vuelo-aeropuerto-sevilla/", "Vigo": "/retraso-vuelo-aeropuerto-vigo/",
           "Fuerteventura": "/retraso-vuelo-aeropuerto-fuerteventura/", "Lanzarote": "/retraso-vuelo-aeropuerto-lanzarote/",
           "La Palma": "/retraso-vuelo-aeropuerto-la-palma/", "easyJet": "/compensacion-retraso-easyjet/"},
    "en": {"Barcelona-El Prat": "/en/barcelona-el-prat-airport-flight-delay/", "Bilbao": "/en/bilbao-airport-flight-delay/", "Madrid-Barajas": "/en/madrid-barajas-airport-flight-delay/",
           "Jerez": "/en/jerez-airport-flight-delay/", "Seville": "/en/seville-airport-flight-delay/", "Vigo": "/en/vigo-airport-flight-delay/",
           "Fuerteventura": "/en/fuerteventura-airport-flight-delay/", "Lanzarote": "/en/lanzarote-airport-flight-delay/",
           "La Palma": "/en/la-palma-airport-flight-delay/", "easyJet": "/en/easyjet-delay-compensation/"},
}


def linkify(l, text):
    """Escape text and link the airports/airlines that have their own page (one pass, longest names first)."""
    import re
    names = sorted(LINKS[l], key=len, reverse=True)
    rx = re.compile(r"(?<![\w-])(" + "|".join(re.escape(e(n)) for n in names) + r")(?![\w-])")
    return rx.sub(lambda m: f'<a href="{LINKS[l][m.group(1)]}">{m.group(1)}</a>', e(text))


# "If you fly from..." block under the table: the busiest airports and airlines, so a strike visitor finds their own page.
SEE_ALSO = {
    "es": ("Tu aeropuerto o tu aerolínea", [
        ("/retraso-vuelo-aeropuerto-madrid-barajas/", "Madrid-Barajas"), ("/retraso-vuelo-aeropuerto-barcelona-el-prat/", "Barcelona-El Prat"),
        ("/retraso-vuelo-aeropuerto-palma-de-mallorca/", "Palma de Mallorca"), ("/retraso-vuelo-aeropuerto-malaga/", "Málaga"),
        ("/retraso-vuelo-aeropuerto-alicante-elche/", "Alicante"), ("/retraso-vuelo-aeropuerto-valencia/", "Valencia"),
        ("/retraso-vuelo-aeropuerto-gran-canaria/", "Gran Canaria"), ("/retraso-vuelo-aeropuerto-tenerife-sur/", "Tenerife Sur"),
        ("/compensacion-retraso-ryanair/", "Ryanair"), ("/compensacion-retraso-vueling/", "Vueling"), ("/compensacion-retraso-iberia/", "Iberia"),
        ("/compensacion-retraso-easyjet/", "easyJet"), ("/compensacion-retraso-air-europa/", "Air Europa")],
        "Mira qué te corresponde en tu aeropuerto o con tu aerolínea, y cómo reclamarle:"),
    "en": ("Your airport or airline", [
        ("/en/madrid-barajas-airport-flight-delay/", "Madrid-Barajas"), ("/en/barcelona-el-prat-airport-flight-delay/", "Barcelona-El Prat"),
        ("/en/palma-de-mallorca-airport-flight-delay/", "Palma de Mallorca"), ("/en/malaga-airport-flight-delay/", "Málaga"),
        ("/en/alicante-airport-flight-delay/", "Alicante"), ("/en/tenerife-south-airport-flight-delay/", "Tenerife South"),
        ("/en/uk-airports-to-spain-flight-delay-compensation/", "UK airports to Spain"),
        ("/en/ryanair-delay-compensation/", "Ryanair"), ("/en/jet2-delay-compensation/", "Jet2"), ("/en/easyjet-delay-compensation/", "easyJet"),
        ("/en/tui-delay-compensation/", "TUI"), ("/en/vueling-delay-compensation/", "Vueling"), ("/en/british-airways-delay-compensation/", "British Airways")],
        "What you're owed at your airport or with your airline, and how to claim from it:"),
}

KIND = {
    "es": {"airline": "Plantilla de la aerolínea", "atc": "Control aéreo", "airport": "Aeropuerto / handling", "general": "Huelga general"},
    "en": {"airline": "Airline staff", "atc": "Air traffic control", "airport": "Airport / ground handling", "general": "General strike"},
}
COMP = {
    "es": {"airline": "Normalmente sí", "atc": "Normalmente no", "airport": "Depende", "general": "Depende"},
    "en": {"airline": "Usually yes", "atc": "Usually no", "airport": "It depends", "general": "It depends"},
}

CHECKER_JS = r"""
(function(){var f=document.getElementById('sk-form');if(!f)return;var L=document.documentElement.lang==='en',M=window.SK_MSG;
if(M){f.addEventListener('submit',function(ev){ev.preventDefault();var d=new Date(document.getElementById('sk-flight').value+'T12:00:00'),n=new Date(document.getElementById('sk-notice').value+'T12:00:00'),o=document.getElementById('sk-out');
if(isNaN(d)||isNaN(n)){o.textContent=M[0];return;}var days=Math.round((d-n)/864e5),k=document.getElementById('sk-kind').value;
o.textContent=(days<0?M[1]:days>=14?M[2]:k==='airline'?M[3]:k==='atc'?M[4]:M[5]).replace('{d}',days);});return;}
f.addEventListener('submit',function(ev){ev.preventDefault();var d=new Date(document.getElementById('sk-flight').value+'T12:00:00'),n=new Date(document.getElementById('sk-notice').value+'T12:00:00'),o=document.getElementById('sk-out');
if(isNaN(d)||isNaN(n)){o.textContent=L?'Enter both dates.':'Indica las dos fechas.';return;}
var days=Math.round((d-n)/864e5),k=document.getElementById('sk-kind').value;
var msg;if(days<0){msg=L?'The notice date is after the flight: check the dates.':'La fecha del aviso es posterior al vuelo: revisa las fechas.';}
else if(days>=14){msg=L?('You were told '+days+' days before: no fixed compensation for the cancellation, but you can still choose a full refund or a new flight.'):('Te avisaron con '+days+' días: no hay compensación fija por la cancelación, pero sí puedes elegir reembolso completo o vuelo alternativo.');}
else if(k==='airline'){msg=L?('Told '+days+' days before and it was the airline\'s own staff: you are very likely owed €250–€600 per passenger, plus a refund or new flight.'):('Te avisaron con '+days+' días y la huelga era de la propia plantilla de la aerolínea: muy probablemente te corresponden 250–600 € por pasajero, además de reembolso o vuelo alternativo.');}
else if(k==='atc'){msg=L?('Told '+days+' days before, but air traffic control strikes are usually extraordinary circumstances: compensation is unlikely. You are still owed a refund or new flight, plus meals and hotel while you wait.'):('Te avisaron con '+days+' días, pero las huelgas de control aéreo suelen ser circunstancia extraordinaria: es difícil cobrar compensación. Sí te deben reembolso o vuelo alternativo, y comida y hotel mientras esperas.');}
else{msg=L?('Told '+days+' days before. With airport or general strikes it depends on whether the airline could have avoided the cancellation: ask it in writing for the exact cause. Refund or new flight plus meals and hotel are owed either way.'):('Te avisaron con '+days+' días. En huelgas de aeropuerto o generales depende de si la aerolínea podía haber evitado la cancelación: pídele la causa por escrito. El reembolso o vuelo alternativo, y la comida y el hotel, te los deben igualmente.');}
o.textContent=msg;});})();
"""


MON = {m: i + 1 for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])}


def end_date(s):
    """Last day of a strike, from the English date text ("Until 30 Nov", "23 Oct – 2 Nov") or the start date."""
    import re
    start, wen = s[0], s[2]
    if wen.startswith("From ") and "open-ended" in wen:
        return "9999-12-31"  # open-ended strike with no announced end: keep it visible until edited out
    m = re.findall(r"(\d{1,2}) ([A-Z][a-z]{2})", wen)
    if not m:
        return start
    d, mon = int(m[-1][0]), MON[m[-1][1].lower()]
    y = int(start[:4]) + (1 if mon < int(start[5:7]) else 0)
    return f"{y:04d}-{mon:02d}-{d:02d}"


# Rows whose last day has passed are hidden in the browser, so an outdated calendar never shows past strikes as upcoming.
EXPIRE_JS = ("(function(){var t=new Date(),d=t.getFullYear()+'-'+('0'+(t.getMonth()+1)).slice(-2)+'-'+('0'+t.getDate()).slice(-2),n=0;"
             "document.querySelectorAll('tr[data-end]').forEach(function(r){if(r.getAttribute('data-end')<d){r.hidden=true}else n++});"
             "var m=document.getElementById('sk-none');if(m&&!n)m.hidden=false;})();")


def _rows(l):
    out = []
    for s in sorted(STRIKES, key=lambda x: x[0]):
        _, wes, wen, des, den, where, kind, ses, sen, src = s[:10]
        if l in ("it", "de", "pt"):
            when, what, st = X.ROWS[(s[0], den)][l]
            out.append(f"<tr data-end=\"{end_date(s)}\"><td>{e(when)}</td><td>{e(what)}<br><small>{e(X.WHERE[l][where])}</small></td><td>{X.KIND[l][kind]}</td><td>{X.COMP[l][kind]}</td>"
                       f"<td>{e(st)} · <a href=\"{src}\" rel=\"noopener\">{X.PAGE[l]['source']}</a></td></tr>")
            continue
        guide = s[10][0 if l == "es" else 1] if len(s) > 10 else None
        when, what, st = (wes, des, ses) if l == "es" else (wen, den, sen)
        if l == "en":
            where = WHERE_EN[where]
        g = f' · <a href="{guide}">{"guía" if l == "es" else "guide"}</a>' if guide else ""
        out.append(f"<tr data-end=\"{end_date(s)}\"><td>{e(when)}</td><td>{linkify(l, what)}<br><small>{linkify(l, where)}</small></td><td>{KIND[l][kind]}</td><td>{COMP[l][kind]}</td>"
                   f"<td>{e(st)} · <a href=\"{src}\" rel=\"noopener\">{'fuente' if l == 'es' else 'source'}</a>{g}</td></tr>")
    return "".join(out)


def build(ctx):
    paths = {"es": "/huelgas-vuelos-espana/", "en": "/en/flight-strikes-spain-europe/"}
    for l in ("es", "en"):
        other = "en" if l == "es" else "es"
        if l == "es":
            title = "Huelgas de vuelos noviembre y diciembre 2026: calendario"
            desc = "Huelgas de aviones en España, Italia y Portugal (easyJet, 30 dic–3 ene): calendario con fuentes oficiales y cuándo te pagan 250–600 €."
            h1 = "Huelgas que afectan a vuelos en España: calendario y tus derechos"
            lead = (f"Actualizado el {UPDATED['es']}. Estas son las huelgas convocadas que pueden afectar a vuelos con salida o llegada en España y a los destinos europeos más habituales. "
                    "Si te cancelan el vuelo con menos de 14 días de aviso, lo que decide si cobras 250–600 € es <strong>quién hace la huelga</strong>.")
            th = "<th>Cuándo</th><th>Qué y dónde</th><th>Tipo</th><th>¿Compensación?</th><th>Estado</th>"
            rules = f"""<h2>¿Me pagan si cancelan mi vuelo por huelga?</h2>
<ul><li><strong>Huelga de la plantilla de la propia aerolínea</strong> (pilotos, tripulantes): normalmente <strong>sí</strong>. El Tribunal de Justicia de la UE dice que no es una circunstancia extraordinaria (asunto C-28/20).</li>
<li><strong>Huelga de control aéreo</strong>: normalmente <strong>no</strong>, porque la aerolínea no la controla.</li>
<li><strong>Huelga de aeropuerto, handling o huelga general</strong>: <strong>depende</strong> de si la aerolínea podía haber evitado la cancelación. Pídele la causa por escrito.</li>
<li><strong>Siempre</strong>, sea cual sea la huelga: reembolso completo en 7 días o vuelo alternativo, y comida, bebida y hotel mientras esperas.</li>
<li><strong>Si te avisan con 14 días o más</strong>, no hay compensación fija por la cancelación. Por ejemplo, para la huelga general del 11 de noviembre, una cancelación avisada el 28 de octubre o antes no daría compensación.</li></ul>
<p>Guías: <a href="/huelga-general-11-noviembre-vuelos/">huelga general del 11 de noviembre y tu vuelo</a> · <a href="/huelga-easyjet-portugal-diciembre/">huelga de easyJet en Portugal: la del 19 al 23 de diciembre, desconvocada, y la convocada del 30 de diciembre al 3 de enero</a> · <a href="/huelgas-vuelos-navidad/">huelgas en Navidad</a> · <a href="/huelga-vueling/">¿hay huelga de Vueling?</a> · <a href="/huelga-ryanair/">¿y de Ryanair?</a> · <a href="/huelga-iberia/">¿y de Iberia?</a>.</p>"""
            checker = """<h2>¿Tengo derecho a algo? Compruébalo</h2>
<form id="sk-form" class="sk"><label>Fecha del vuelo <input type="date" id="sk-flight" required></label>
<label>Fecha en que te avisaron de la cancelación <input type="date" id="sk-notice" required></label>
<label>¿Quién hacía huelga? <select id="sk-kind"><option value="airline">La plantilla de la aerolínea</option><option value="atc">Control aéreo</option><option value="airport">Aeropuerto o handling</option><option value="general">Huelga general</option></select></label>
<button class="btn btn-sign" type="submit">Comprobar</button></form><p id="sk-out" class="lead" aria-live="polite"></p>
<p>¿Retraso en vez de cancelación? <a href="/">Calcula el importe exacto de tu ruta aquí</a>.</p>"""
            src = f"<p><small>Fuentes: <a href=\"{SRC_MIN}\">Ministerio de Transportes, servicios mínimos</a> · <a href=\"{SRC_IT}\">Ministerio de Infraestructuras y Transportes de Italia, calendario de huelgas</a> · <a href=\"{SRC_GEN}\">CCOO, huelga general del 11 de noviembre</a> · <a href=\"{SRC_LBA}\">Unite, aeropuerto de Leeds Bradford</a> · <a href=\"{SRC_DGERT81}\">DGERT (Portugal), servicios mínimos de easyJet</a>. Las convocatorias pueden cambiar o desconvocarse; revisa con tu aerolínea.</small></p>"
            faq = [("¿Me devuelven el dinero si cancelan mi vuelo por huelga?", "Sí. Sea cual sea la huelga, puedes elegir el reembolso completo del billete en 7 días o un vuelo alternativo, y la aerolínea debe darte comida y hotel si tienes que esperar."),
                   ("¿Me pagan compensación si la huelga es de controladores?", "Normalmente no: las huelgas de control aéreo se consideran circunstancias extraordinarias. Sí tienes derecho al reembolso o a un vuelo alternativo y a asistencia."),
                   ("¿Y si la huelga es de los pilotos o tripulantes de la aerolínea?", "Entonces normalmente sí: el Tribunal de Justicia de la UE considera que la huelga de la propia plantilla no es extraordinaria, así que te corresponden 250, 400 o 600 € si te avisan con menos de 14 días.")]
        else:
            title = "Spain flight strikes Nov–Dec 2026: dates and your rights"
            desc = "Flight strikes in Spain, Italy and Portugal (easyJet, 30 Dec–3 Jan): calendar with official sources and when you're owed €250–600."
            h1 = "Strikes affecting flights to and from Spain: calendar and your rights"
            lead = (f"Updated {UPDATED['en']}. These are the strikes called that may affect flights to and from Spain and the most common European connections. "
                    "If your flight is cancelled with less than 14 days' notice, what decides whether you get €250–€600 is <strong>who is on strike</strong>.")
            th = "<th>When</th><th>What and where</th><th>Type</th><th>Compensation?</th><th>Status</th>"
            rules = f"""<h2>Will I be compensated if my flight is cancelled by a strike?</h2>
<ul><li><strong>The airline's own staff on strike</strong> (pilots, cabin crew): usually <strong>yes</strong>. The EU Court of Justice ruled this is not an extraordinary circumstance (case C-28/20).</li>
<li><strong>Air traffic control strike</strong>: usually <strong>no</strong>, because the airline can't control it.</li>
<li><strong>Airport, ground handling or general strike</strong>: <strong>it depends</strong> on whether the airline could have avoided the cancellation. Ask it for the cause in writing.</li>
<li><strong>Always</strong>, whatever the strike: a full refund within 7 days or a new flight, plus meals, drinks and a hotel while you wait.</li>
<li><strong>Told 14 days or more in advance</strong>: no fixed compensation for the cancellation. For the 11 November general strike, a cancellation notified on or before 28 October would not carry compensation.</li></ul>
<p>Guides: <a href="/en/spain-general-strike-11-november-flights/">Spain general strike on 11 November and your flight</a> · <a href="/en/easyjet-portugal-strike-december/">easyJet Portugal cabin crew strikes: 19–23 December, called off, and the one called for 30 December to 3 January</a> · <a href="/en/christmas-flight-strikes/">Christmas strikes</a> · <a href="/en/vueling-strike/">is there a Vueling strike?</a> · <a href="/en/ryanair-strike/">Ryanair?</a> · <a href="/en/iberia-strike/">Iberia?</a>.</p>"""
            checker = """<h2>Am I owed anything? Check it</h2>
<form id="sk-form" class="sk"><label>Flight date <input type="date" id="sk-flight" required></label>
<label>Date you were told about the cancellation <input type="date" id="sk-notice" required></label>
<label>Who was on strike? <select id="sk-kind"><option value="airline">The airline's own staff</option><option value="atc">Air traffic control</option><option value="airport">Airport or ground handling</option><option value="general">General strike</option></select></label>
<button class="btn btn-sign" type="submit">Check</button></form><p id="sk-out" class="lead" aria-live="polite"></p>
<p>Delayed rather than cancelled? <a href="/en/">Work out the exact amount for your route here</a>.</p>"""
            src = f"<p><small>Sources: <a href=\"{SRC_MIN}\">Spanish Ministry of Transport, minimum services</a> · <a href=\"{SRC_IT}\">Italian Ministry of Infrastructure and Transport, strike calendar</a> · <a href=\"{SRC_GEN}\">CCOO, 11 November general strike</a> · <a href=\"{SRC_LBA}\">Unite, Leeds Bradford Airport</a> · <a href=\"{SRC_DGERT81}\">DGERT (Portugal), easyJet minimum services</a>. Strikes can change or be called off; check with your airline.</small></p>"
            faq = [("Do I get a refund if my flight is cancelled by a strike?", "Yes. Whatever the strike, you can choose a full refund within 7 days or a new flight, and the airline must provide meals and a hotel if you have to wait."),
                   ("Do I get compensation for an air traffic control strike?", "Usually not: ATC strikes count as extraordinary circumstances. You are still owed a refund or rerouting and care while you wait."),
                   ("What if the airline's pilots or cabin crew are on strike?", "Then usually yes: the EU Court of Justice treats an airline's own staff strike as not extraordinary, so you're owed €250, €400 or €600 if told less than 14 days before.")]
        faq_html = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in faq)
        faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
        body = f"""<div class="wrap prose"><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="board"><table><thead><tr>{th}</tr></thead><tbody>{_rows(l)}</tbody></table></div>
<p id="sk-none" class="lead" hidden>{'No quedan huelgas vigentes en este calendario. Consulta las fuentes de abajo por si hay convocatorias nuevas.' if l == 'es' else 'No strikes in this calendar are still ongoing. Check the sources below for new ones.'}</p>
<script>{EXPIRE_JS}</script>
<h2>{SEE_ALSO[l][0]}</h2><p>{SEE_ALSO[l][2]}</p><p class="see-also">{" · ".join(f'<a href="{u}">{t}</a>' for u, t in SEE_ALSO[l][1])}</p>
{checker}
{rules}
<h2>{'Preguntas frecuentes' if l == 'es' else 'Common questions'}</h2>{faq_html}
{src}</div>
<style>.sk{{display:grid;gap:12px;max-width:520px;margin:12px 0}}.sk label{{display:grid;gap:4px;font-weight:600}}.sk input,.sk select{{font:inherit;padding:10px;border:1px solid var(--line);border-radius:8px;background:transparent;color:inherit}}</style>
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
<script>{CHECKER_JS}</script>"""
        alts = {**paths, "it": "/it/scioperi-aerei/", "de": "/de/streik-fluege/", "pt": "/pt/greves-voos/"}
        ctx["emit"](l, paths[l], ctx["page"](l, title, desc, paths[l], body, alts, paths[other]))
    return list(paths.values()) + build_x(ctx)


MESI = {"it": ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"],
        "de": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"],
        "pt": ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]}


def build_x(ctx):
    """Italian, German and Portuguese calendars (same rows and sources; texts in strikes_i18n.py)."""
    paths = {"it": "/it/scioperi-aerei/", "de": "/de/streik-fluege/", "pt": "/pt/greves-voos/"}
    y, m, d = (int(x) for x in UPDATED["iso"].split("-"))
    upd = {"it": f"{d} {MESI['it'][m - 1]} {y}", "de": f"{d}. {MESI['de'][m - 1]} {y}", "pt": f"{d} de {MESI['pt'][m - 1]} de {y}"}
    for l in ("it", "de", "pt"):
        P = X.PAGE[l]
        srcs = (SRC_MIN, SRC_IT, SRC_GEN, SRC_LBA, SRC_DGERT81)
        src = f"<p><small>{P['sources']}: " + " · ".join(f'<a href="{u}">{n}</a>' for u, n in zip(srcs, P["src_names"])) + "</small></p>"
        faq_html = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in P["faq"])
        faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in P["faq"]]}
        home = f"/{l}/"
        body = f"""<div class="wrap prose"><h1>{P['h1']}</h1><p class="lead">{P['lead'].format(u=upd[l])}</p>
<div class="board"><table><thead><tr>{P['th']}</tr></thead><tbody>{_rows(l)}</tbody></table></div>
<p id="sk-none" class="lead" hidden>{P['none']}</p>
<script>{EXPIRE_JS}</script>
<h2>{P['see'][0]}</h2><p>{P['see'][1]} <a href="{home}">{P['see'][2]}</a></p>
{P['checker']}
{P['rules']}
<h2>{P['faq_h']}</h2>{faq_html}
{src}</div>
<style>.sk{{display:grid;gap:12px;max-width:520px;margin:12px 0}}.sk label{{display:grid;gap:4px;font-weight:600}}.sk input,.sk select{{font:inherit;padding:10px;border:1px solid var(--line);border-radius:8px;background:transparent;color:inherit}}</style>
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
<script>window.SK_MSG={json.dumps(X.CHECK[l], ensure_ascii=False)};</script>
<script>{CHECKER_JS}</script>"""
        alts = {"es": "/huelgas-vuelos-espana/", "en": "/en/flight-strikes-spain-europe/", **paths}
        ctx["emit"](l, paths[l], ctx["page"](l, P["title"], P["desc"], paths[l], body, alts, "/huelgas-vuelos-espana/"))
    return list(paths.values())
