"""Italian, German and Portuguese versions of the strike calendar. Each row of strikes.STRIKES is translated here, keyed by
(start date, English description); test_mantenimiento.py fails if a row has no translation."""

# (start, EN what) -> {"it": (when, what, status), "de": (...), "pt": (...)}
ROWS = {
    ("2026-10-01", "Control tower staff (SAERCO), open-ended strike"): {
        "it": ("Fino al 31 gen 2027", "Personale delle torri di controllo (SAERCO), sciopero a tempo indeterminato", "Con servizi minimi (prorogati fino al 31 gen 2027)"),
        "de": ("Bis 31. Jan. 2027", "Personal der Kontrolltürme (SAERCO), unbefristeter Streik", "Mit Mindestdiensten (verlängert bis 31. Jan. 2027)"),
        "pt": ("Até 31 jan 2027", "Pessoal das torres de controlo (SAERCO), greve por tempo indeterminado", "Com serviços mínimos (prorrogados até 31 jan 2027)")},
    ("2026-10-01", "Groundforce ground handling at El Prat (CGT), open-ended"): {
        "it": ("Fino al 30 nov", "Handling di Groundforce a El Prat (CGT), a tempo indeterminato", "Con servizi minimi fino al 30 nov; nessuna proroga pubblicata"),
        "de": ("Bis 30. Nov.", "Bodenabfertigung von Groundforce in El Prat (CGT), unbefristet", "Mindestdienste bis 30. Nov.; keine Verlängerung veröffentlicht"),
        "pt": ("Até 30 nov", "Assistência em escala da Groundforce em El Prat (CGT), por tempo indeterminado", "Serviços mínimos até 30 nov; sem prorrogação publicada")},
    ("2026-10-01", "Barajas baggage system (Outsmart), stoppages 06:00–07:00, 14:00–15:00 and 22:00–23:00"): {
        "it": ("Fino al 31 gen 2027 (lun, gio, ven, sab, dom)", "Sistema bagagli di Barajas (Outsmart), fermate 06:00–07:00, 14:00–15:00 e 22:00–23:00", "Nuovi orari dall'11 dic; servizi minimi pari al 50 % del personale di manutenzione fino al 31 gen 2027"),
        "de": ("Bis 31. Jan. 2027 (Mo, Do, Fr, Sa, So)", "Gepäcksystem in Barajas (Outsmart), Arbeitsniederlegungen 06:00–07:00, 14:00–15:00 und 22:00–23:00", "Neue Zeiten seit 11. Dez.; Mindestdienste mit 50 % des Wartungspersonals bis 31. Jan. 2027"),
        "pt": ("Até 31 jan 2027 (seg, qui, sex, sáb, dom)", "Sistema de bagagens de Barajas (Outsmart), paragens 06:00–07:00, 14:00–15:00 e 22:00–23:00", "Novo horário desde 11 dez; serviços mínimos de 50 % do pessoal de manutenção até 31 jan 2027")},
    ("2026-11-25", "Cleaning staff at terminals T1, T2 and T3 (Serveo), works council"): {
        "it": ("Dal 25 nov (23:00)", "Personale di pulizia dei terminal T1, T2 e T3 (Serveo), comitato aziendale", "Revocato il 26 nov dopo un preaccordo con Serveo, secondo il sindacato USO"),
        "de": ("Ab 25. Nov. (23:00)", "Reinigungspersonal der Terminals T1, T2 und T3 (Serveo), Betriebsrat", "Laut der Gewerkschaft USO am 26. Nov. nach einer Vorvereinbarung mit Serveo abgesagt"),
        "pt": ("Desde 25 nov (23:00)", "Pessoal de limpeza dos terminais T1, T2 e T3 (Serveo), comissão de trabalhadores", "Desconvocada a 26 nov após um pré-acordo com a Serveo, segundo o sindicato USO")},
    ("2026-11-17", "Airport cleaning staff (Bizkaia cleaning sector strike, ELA union)"): {
        "it": ("17–20 nov, intera giornata", "Personale di pulizia dell'aeroporto (sciopero del settore pulizie di Bizkaia, ELA)", "Con servizi minimi"),
        "de": ("17.–20. Nov., ganztägig", "Reinigungspersonal des Flughafens (Streik der Reinigungsbranche in Bizkaia, Gewerkschaft ELA)", "Mit Mindestdiensten"),
        "pt": ("17–20 nov, todo o dia", "Pessoal de limpeza do aeroporto (greve do setor de limpeza da Biscaia, ELA)", "Com serviços mínimos")},
    ("2026-11-20", "General strike in Italy (CGIL union)"): {
        "it": ("20 nov, intera giornata", "Sciopero generale in Italia (CGIL)", "Proclamato; non compare nel calendario del trasporto aereo, effetto sui voli non confermato"),
        "de": ("20. Nov., ganztägig", "Generalstreik in Italien (Gewerkschaft CGIL)", "Angekündigt; nicht im Kalender für den Luftverkehr, Auswirkung auf Flüge nicht bestätigt"),
        "pt": ("20 nov, todo o dia", "Greve geral em Itália (sindicato CGIL)", "Convocada; não consta do calendário do transporte aéreo, efeito nos voos não confirmado")},
    ("2026-11-21", "Italian air traffic control (ENAV), national strike (Filt CGIL and UGL TA)"): {
        "it": ("21 nov, 13:00–17:00", "Controllo del traffico aereo (ENAV), sciopero nazionale (Filt CGIL e UGL TA)", "Revocato secondo i sindacati; il calendario ufficiale del MIT lo riporta ancora"),
        "de": ("21. Nov., 13:00–17:00", "Italienische Flugsicherung (ENAV), landesweiter Streik (Filt CGIL und UGL TA)", "Laut Gewerkschaften abgesagt; der offizielle MIT-Kalender führt ihn noch"),
        "pt": ("21 nov, 13:00–17:00", "Controlo de tráfego aéreo de Itália (ENAV), greve nacional (Filt CGIL e UGL TA)", "Desconvocada segundo os sindicatos; o calendário oficial do MIT ainda a inclui")},
    ("2026-11-22", "Air traffic control (ENAV) at Malpensa"): {
        "it": ("22 nov, 13:00–17:00", "Controllo del traffico aereo (ENAV) a Malpensa", "Proclamato; ridotto da 24 a 4 ore"),
        "de": ("22. Nov., 13:00–17:00", "Flugsicherung (ENAV) in Mailand-Malpensa", "Angekündigt; von 24 auf 4 Std. verkürzt"),
        "pt": ("22 nov, 13:00–17:00", "Controlo de tráfego aéreo (ENAV) em Malpensa", "Convocada; reduzida de 24 h para 4 h")},
    ("2026-11-22", "Airport security staff (Sicuritalia IVRI)"): {
        "it": ("22 nov, 24 h", "Personale di sicurezza aeroportuale (Sicuritalia IVRI)", "Revocato (revoca pubblicata il 19 nov)"),
        "de": ("22. Nov., 24 Std.", "Sicherheitspersonal des Flughafens (Sicuritalia IVRI)", "Abgesagt (Absage am 19. Nov. veröffentlicht)"),
        "pt": ("22 nov, 24 h", "Pessoal de segurança do aeroporto (Sicuritalia IVRI)", "Desconvocada (revogação publicada a 19 nov)")},
    ("2026-11-22", "Toscana Aeroporti, GH Toscana and Consulta ground staff (USB)"): {
        "it": ("22 nov, 24 h", "Personale di terra di Toscana Aeroporti, GH Toscana e Consulta (USB)", "Revocato secondo i sindacati; il calendario ufficiale del MIT lo riporta ancora"),
        "de": ("22. Nov., 24 Std.", "Bodenpersonal von Toscana Aeroporti, GH Toscana und Consulta (USB)", "Laut Gewerkschaften abgesagt; der offizielle MIT-Kalender führt ihn noch"),
        "pt": ("22 nov, 24 h", "Pessoal de terra da Toscana Aeroporti, GH Toscana e Consulta (USB)", "Desconvocada segundo os sindicatos; o calendário oficial do MIT ainda a inclui")},
    ("2026-11-25", "Greek Civil Aviation Authority staff (OSYPA), joining the ADEDY 24-hour general strike"): {
        "it": ("25 nov, 00:00–23:59", "Personale dell'Aviazione civile greca (OSYPA), nello sciopero generale di 24 ore dell'ADEDY", "Proclamato; il sindacato garantisce un terzo del servizio; nessun elenco di voli cancellati"),
        "de": ("25. Nov., 00:00–23:59", "Personal der griechischen Zivilluftfahrtbehörde (OSYPA), im Rahmen des 24-stündigen Generalstreiks der ADEDY", "Angekündigt; die Gewerkschaft garantiert ein Drittel des Betriebs; keine Liste gestrichener Flüge"),
        "pt": ("25 nov, 00:00–23:59", "Pessoal da Aviação Civil da Grécia (OSYPA), na greve geral de 24 h da ADEDY", "Convocada; o sindicato garante um terço do serviço; sem lista de voos cancelados")},
    ("2026-11-26", "SATA ground handling at Azores airports (SITAVA and SINTAC)"): {
        "it": ("26–29 nov, intera giornata", "Handling di SATA negli aeroporti delle Azzorre (SITAVA e SINTAC)", "Proclamato; SATA consente di cambiare il volo senza costi"),
        "de": ("26.–29. Nov., ganztägig", "Bodenabfertigung von SATA an den Flughäfen der Azoren (SITAVA und SINTAC)", "Angekündigt; SATA erlaubt kostenlose Umbuchung"),
        "pt": ("26–29 nov, todo o dia", "Handling da SATA nos aeroportos dos Açores (SITAVA e SINTAC)", "Convocada; a SATA permite alterar o voo sem custos")},
    ("2026-12-04", "Security screening staff (I-SEC, lot 4), strike called by the works committee with CSIF"): {
        "it": ("4 dic – 7 gen 2027", "Addetti ai controlli di sicurezza (I-SEC, lotto 4), sciopero proclamato dal comitato aziendale con CSIF", "Di nuovo in sciopero il 1° gen nonostante l'accordo del 22 dic; servizi minimi del 90 %; I-SEC prevede la revoca definitiva degli scioperi del 5, 6 e 7 gen, secondo EFE (1° gen)"),
        "de": ("4. Dez. – 7. Jan. 2027", "Personal der Sicherheitskontrollen (I-SEC, Los 4), Streik des Betriebsrats mit CSIF", "Am 1. Jan. trotz der Einigung vom 22. Dez. erneut Streik; Mindestdienste 90 %; I-SEC erwartet die endgültige Absage der Streiks am 5., 6. und 7. Jan., laut EFE (1. Jan.)"),
        "pt": ("4 dez – 7 jan 2027", "Vigilantes dos controlos de segurança (I-SEC, lote 4), greve convocada pela comissão de trabalhadores com o CSIF", "Nova greve a 1 jan apesar do acordo de 22 dez; serviços mínimos de 90 %; a I-SEC espera desconvocar de forma definitiva as paralisações de 5, 6 e 7 jan, segundo a EFE (1 jan)")},
    ("2026-12-04", "General strike in Italy (CUB, SGB, SI-COBAS and other grassroots unions), air transport included"): {
        "it": ("4 dic, 00:00–23:59", "Sciopero generale in Italia (CUB, SGB, SI-COBAS e altri sindacati di base), compreso il trasporto aereo", "Proclamato; l'ENAC conferma 24 ore nel trasporto aereo; garantiti i voli in partenza dalle 7 alle 10 e dalle 18 alle 21 e gli intercontinentali in arrivo"),
        "de": ("4. Dez., 00:00–23:59", "Generalstreik in Italien (CUB, SGB, SI-COBAS und andere Basisgewerkschaften), einschließlich Luftverkehr", "Angekündigt; ENAC bestätigt 24 Std. im Luftverkehr; Abflüge 07:00–10:00 und 18:00–21:00 sowie ankommende Langstreckenflüge garantiert"),
        "pt": ("4 dez, 00:00–23:59", "Greve geral em Itália (CUB, SGB, SI-COBAS e outros sindicatos de base), inclui o transporte aéreo", "Convocada; a ENAC confirma 24 h no transporte aéreo; garantidos os voos com partida das 7:00 às 10:00 e das 18:00 às 21:00 e os intercontinentais de chegada")},
    ("2026-12-14", "Aviation Services ground handling (FAST-CONFSAL)"): {
        "it": ("14 dic, 24 h", "Handling di Aviation Services (FAST-CONFSAL)", "Proclamato"),
        "de": ("14. Dez., 24 Std.", "Bodenabfertigung von Aviation Services (FAST-CONFSAL)", "Angekündigt"),
        "pt": ("14 dez, 24 h", "Assistência em escala da Aviation Services (FAST-CONFSAL)", "Convocada")},
    ("2026-12-17", "Argentine civil aviation authority (ANAC) staff, ATE union: aircraft marshalling, fire crews and inspection"): {
        "it": ("17–31 dic", "Personale dell'autorità argentina per l'aviazione civile (ANAC), sindacato ATE: guida degli aerei a terra, vigili del fuoco e ispezione", "Sospeso: il 21 dic il Governo ha disposto la conciliazione obbligatoria per 15 giorni e ATE la rispetta; prossima udienza il 4 gen, secondo la stampa argentina"),
        "de": ("17.–31. Dez.", "Personal der argentinischen Luftfahrtbehörde (ANAC), Gewerkschaft ATE: Einweisung am Boden, Flughafenfeuerwehr und Kontrolle", "Ausgesetzt: Die Regierung ordnete am 21. Dez. eine 15-tägige Zwangsschlichtung an, ATE hält sich daran; nächste Anhörung am 4. Jan., laut argentinischer Presse"),
        "pt": ("17–31 dez", "Pessoal da autoridade de aviação civil argentina (ANAC), sindicato ATE: orientação de aviões em terra, bombeiros e inspeção", "Suspensa: a 21 dez o Governo decretou a conciliação obrigatória por 15 dias e a ATE cumpre-a; próxima audiência a 4 jan, segundo a imprensa argentina")},
    ("2026-12-17", "Air France cabin crew (UNSA PNC and SNPNC-FO unions)"): {
        "it": ("17–26 dic", "Assistenti di volo di Air France (UNSA PNC e SNPNC-FO)", "Revocato: i sindacati hanno ritirato il preavviso il 12 dic"),
        "de": ("17.–26. Dez.", "Flugbegleiter von Air France (Gewerkschaften UNSA PNC und SNPNC-FO)", "Abgesagt: die Gewerkschaften haben die Streikankündigung am 12. Dez. zurückgezogen"),
        "pt": ("17–26 dez", "Tripulantes de cabine da Air France (UNSA PNC e SNPNC-FO)", "Desconvocada: os sindicatos levantaram o pré-aviso a 12 dez")},
    ("2026-12-17", "Air France pilots (SPAF and SNPL unions)"): {
        "it": ("17 dic 00:00 – 26 dic 23:59 (ora di Parigi)", "Piloti di Air France (SPAF e SNPL)", "Revocato: i sindacati hanno ritirato il preavviso il 12 dic"),
        "de": ("17. Dez. 00:00 – 26. Dez. 23:59 (Pariser Zeit)", "Piloten von Air France (Gewerkschaften SPAF und SNPL)", "Abgesagt: die Gewerkschaften haben die Streikankündigung am 12. Dez. zurückgezogen"),
        "pt": ("17 dez 00:00 – 26 dez 23:59 (hora de Paris)", "Pilotos da Air France (SPAF e SNPL)", "Desconvocada: os sindicatos levantaram o pré-aviso a 12 dez")},
    ("2026-12-15", "Air traffic control (ENAV) at Bologna (UILT-UIL)"): {
        "it": ("15 dic, 24 h", "Controllo del traffico aereo (ENAV) a Bologna (UILT-UIL)", "Proclamato"),
        "de": ("15. Dez., 24 Std.", "Flugsicherung (ENAV) in Bologna (UILT-UIL)", "Angekündigt"),
        "pt": ("15 dez, 24 h", "Controlo de tráfego aéreo (ENAV) em Bolonha (UILT-UIL)", "Convocada")},
    ("2026-12-16", "Bologna airport cleaning staff"): {
        "it": ("16 dic, 11:00–15:00", "Personale delle pulizie dell'aeroporto di Bologna", "Proclamato"),
        "de": ("16. Dez., 11:00–15:00", "Reinigungspersonal des Flughafens Bologna", "Angekündigt"),
        "pt": ("16 dez, 11:00–15:00", "Pessoal de limpeza do aeroporto de Bolonha", "Convocada")},
    ("2026-12-19", "easyJet cabin crew based in Portugal (SNPVAC)"): {
        "it": ("19–23 dic", "Assistenti di volo di easyJet con base in Portogallo (SNPVAC)", "Revocato dal sindacato il 18 nov; possibili nuove azioni"),
        "de": ("19.–23. Dez.", "Kabinenpersonal von easyJet mit Basis in Portugal (SNPVAC)", "Von der Gewerkschaft am 18. Nov. abgesagt; neue Aktionen möglich"),
        "pt": ("19–23 dez", "Tripulantes de cabine da easyJet com base em Portugal (SNPVAC)", "Desconvocada pelo sindicato a 18 nov; pode haver novas ações")},
    ("2026-12-23", "Aer Lingus cabin crew and office staff (Fórsa), 12 hours; work-to-rule from this day"): {
        "it": ("23 dic, 5:00–17:00 (ora irlandese)", "Assistenti di volo e personale d'ufficio di Aer Lingus (Fórsa), 12 ore; sciopero bianco da quel giorno", "Revocato: Fórsa lo ha ritirato il 18 dic dopo un accordo alla WRC, secondo la stampa irlandese"),
        "de": ("23. Dez., 5:00–17:00 (irische Zeit)", "Kabinen- und Büropersonal von Aer Lingus (Fórsa), 12 Stunden; ab diesem Tag Dienst nach Vorschrift", "Abgesagt: Fórsa hat ihn am 18. Dez. nach einer Einigung bei der WRC zurückgezogen, laut irischer Presse"),
        "pt": ("23 dez, 5:00–17:00 (hora da Irlanda)", "Tripulantes de cabine e pessoal de escritório da Aer Lingus (Fórsa), 12 horas; greve de zelo a partir desse dia", "Desconvocada: a Fórsa retirou-a a 18 dez após um acordo na WRC, segundo a imprensa irlandesa")},
    ("2026-12-25", "Overtime by Ryanair and Groundlink ground handling staff in Portugal (SITAVA)"): {
        "it": ("25 dic – 31 gen 2027, solo straordinari", "Straordinari del personale di terra (handling) di Ryanair e Groundlink in Portogallo (SITAVA)", "Proclamato dal sindacato l'11 dic, secondo l'agenzia Lusa; servizi minimi non ancora pubblicati"),
        "de": ("25. Dez. – 31. Jan. 2027, nur Überstunden", "Überstunden des Bodenpersonals (Abfertigung) von Ryanair und Groundlink in Portugal (SITAVA)", "Laut der Nachrichtenagentur Lusa am 11. Dez. von der Gewerkschaft angekündigt; Mindestdienste noch nicht veröffentlicht"),
        "pt": ("25 dez – 31 jan 2027, só trabalho suplementar", "Trabalho suplementar do pessoal de terra (handling) da Ryanair e da Groundlink em Portugal (SITAVA)", "Convocada pelo sindicato a 11 dez, segundo a agência Lusa; serviços mínimos ainda não publicados")},
    ("2026-12-26", "Aer Lingus cabin crew and office staff (Fórsa), 14 hours"): {
        "it": ("26 dic, 5:00–19:00 (ora irlandese)", "Assistenti di volo e personale d'ufficio di Aer Lingus (Fórsa), 14 ore", "Revocato: Fórsa lo ha ritirato il 18 dic dopo un accordo alla WRC, secondo la stampa irlandese"),
        "de": ("26. Dez., 5:00–19:00 (irische Zeit)", "Kabinen- und Büropersonal von Aer Lingus (Fórsa), 14 Stunden", "Abgesagt: Fórsa hat ihn am 18. Dez. nach einer Einigung bei der WRC zurückgezogen, laut irischer Presse"),
        "pt": ("26 dez, 5:00–19:00 (hora da Irlanda)", "Tripulantes de cabine e pessoal de escritório da Aer Lingus (Fórsa), 14 horas", "Desconvocada: a Fórsa retirou-a a 18 dez após um acordo na WRC, segundo a imprensa irlandesa")},
    ("2026-12-27", "Ryanair and Groundlink ground handling staff in Portugal (SITAVA)"): {
        "it": ("27–28 dic, 48 h", "Personale di terra (handling) di Ryanair e Groundlink in Portogallo (SITAVA)", "Proclamato; il governo portoghese ha fissato servizi minimi il 24 dic (decreto n. 83 della DGERT): 86 voli (43 rotazioni) a Lisbona, Porto, Faro e Funchal, secondo il sindacato"),
        "de": ("27.–28. Dez., 48 Std.", "Bodenpersonal (Abfertigung) von Ryanair und Groundlink in Portugal (SITAVA)", "Angekündigt; die portugiesische Regierung hat am 24. Dez. Mindestdienste festgelegt (DGERT-Bescheid Nr. 83): laut Gewerkschaft 86 Flüge (43 Umläufe) in Lissabon, Porto, Faro und Funchal"),
        "pt": ("27–28 dez, 48 h", "Pessoal de terra (handling) da Ryanair e da Groundlink em Portugal (SITAVA)", "Convocada; o Governo fixou serviços mínimos a 24 dez (despacho n.º 83 da DGERT): 86 voos (43 rotações) em Lisboa, Porto, Faro e Funchal, segundo o sindicato")},
    ("2026-12-30", "easyJet cabin crew in Portugal (SNPVAC), five days"): {
        "it": ("30 dic – 3 gen 2027", "Assistenti di volo di easyJet in Portogallo (SNPVAC), cinque giorni", "In corso; servizi minimi fissati il 21 dic; easyJet ha cancellato 280 voli e prevede di operare circa il 61 % dei voli programmati, secondo la compagnia (Lusa, 29 dic)"),
        "de": ("30. Dez. – 3. Jan. 2027", "Kabinenpersonal von easyJet in Portugal (SNPVAC), fünf Tage", "Läuft; Mindestdienste am 21. Dez. festgelegt; easyJet hat 280 Flüge gestrichen und will rund 61 % der geplanten Flüge durchführen, laut der Airline (Lusa, 29. Dez.)"),
        "pt": ("30 dez – 3 jan 2027", "Tripulantes de cabine da easyJet em Portugal (SNPVAC), cinco dias", "Em curso; serviços mínimos fixados a 21 dez; a easyJet cancelou 280 voos e prevê operar cerca de 61 % dos voos programados, segundo a companhia (Lusa, 29 dez)")},
    ("2027-01-15", "Italian air traffic control (ENAV), national strike (UILT-UIL)"): {
        "it": ("15 gen 2027, 24 h", "Controllo del traffico aereo (ENAV), sciopero nazionale (UILT-UIL)", "Proclamato"),
        "de": ("15. Jan. 2027, 24 Std.", "Italienische Flugsicherung (ENAV), landesweiter Streik (UILT-UIL)", "Angekündigt"),
        "pt": ("15 jan 2027, 24 h", "Controlo de tráfego aéreo de Itália (ENAV), greve nacional (UILT-UIL)", "Convocada")},
    ("2027-02-03", "Air transport staff (USB), part of the 1–3 February strike across all transport"): {
        "it": ("3 feb 2027, 10:00–14:00", "Personale del trasporto aereo (USB), nell'ambito dello sciopero di tutti i trasporti dall'1 al 3 febbraio", "Proclamato; il calendario ufficiale del MIT conferma il settore aereo il 3 feb dalle 10:00 alle 14:00"),
        "de": ("3. Feb. 2027, 10:00–14:00", "Personal des Luftverkehrs (USB), im Rahmen des Streiks im gesamten Verkehrssektor vom 1. bis 3. Februar", "Angekündigt; der offizielle Kalender des italienischen Verkehrsministeriums bestätigt den Luftverkehr am 3. Feb., 10:00–14:00"),
        "pt": ("3 fev 2027, 10:00–14:00", "Pessoal do transporte aéreo (USB), no âmbito da greve de todos os transportes de 1 a 3 de fevereiro", "Convocada; o calendário oficial do Ministério dos Transportes italiano confirma o setor aéreo a 3 fev, das 10:00 às 14:00")},
    ("2027-01-15", "Air traffic control systems maintenance staff (Techno Sky, ENAV group)"): {
        "it": ("15 gen 2027, 24 h", "Personale di manutenzione dei sistemi di controllo del traffico aereo (Techno Sky, gruppo ENAV)", "Proclamato"),
        "de": ("15. Jan. 2027, 24 Std.", "Wartungspersonal der Flugsicherungssysteme (Techno Sky, ENAV-Gruppe)", "Angekündigt"),
        "pt": ("15 jan 2027, 24 h", "Pessoal de manutenção dos sistemas de controlo de tráfego aéreo (Techno Sky, grupo ENAV)", "Convocada")},
    ("2027-01-15", "Air traffic control (ENAV) at Naples, Bari, Linate and the Padua and Rome control centres (UILT-UIL)"): {
        "it": ("15 gen 2027, 24 h (Padova e Roma: 13:00–17:00)", "Controllo del traffico aereo (ENAV) a Napoli, Bari, Linate e centri di controllo di Padova e Roma (UILT-UIL)", "Proclamato"),
        "de": ("15. Jan. 2027, 24 Std. (Padua und Rom: 13:00–17:00)", "Flugsicherung (ENAV) in Neapel, Bari, Linate und in den Kontrollzentren Padua und Rom (UILT-UIL)", "Angekündigt"),
        "pt": ("15 jan 2027, 24 h (Pádua e Roma: 13:00–17:00)", "Controlo de tráfego aéreo (ENAV) em Nápoles, Bari, Linate e nos centros de controlo de Pádua e Roma (UILT-UIL)", "Convocada")},
    ("2027-01-15", "Airport security staff (Securpol), UILTUCS-UIL union"): {
        "it": ("15 gen 2027, intera giornata", "Personale di vigilanza e sicurezza dell'aeroporto (Securpol), sindacato UILTUCS-UIL", "Proclamato"),
        "de": ("15. Jan. 2027, ganztägig", "Sicherheitspersonal des Flughafens (Securpol), Gewerkschaft UILTUCS-UIL", "Angekündigt"),
        "pt": ("15 jan 2027, todo o dia", "Pessoal de segurança do aeroporto (Securpol), sindicato UILTUCS-UIL", "Convocada")},
    ("2027-02-19", "Airport security staff (Securpol), UILTUCS-UIL union, second day"): {
        "it": ("19 feb 2027, 00:01–23:39", "Personale di vigilanza e sicurezza dell'aeroporto (Securpol), sindacato UILTUCS-UIL, seconda giornata", "Proclamato il 22 dic"),
        "de": ("19. Feb. 2027, 00:01–23:39", "Sicherheitspersonal des Flughafens (Securpol), Gewerkschaft UILTUCS-UIL, zweiter Streiktag", "Am 22. Dez. angekündigt"),
        "pt": ("19 fev 2027, 00:01–23:39", "Pessoal de segurança do aeroporto (Securpol), sindicato UILTUCS-UIL, segundo dia", "Convocada a 22 dez")},
}

WHERE = {
    "it": {"Bilbao": "Bilbao (Spagna)", "Barcelona-El Prat": "Barcellona-El Prat", "Madrid-Barajas": "Madrid-Barajas",
           "Jerez, A Coruña, Sevilla, Vigo, Fuerteventura, Lanzarote, La Palma, Madrid-Cuatro Vientos":
               "Jerez, A Coruña, Siviglia, Vigo, Fuerteventura, Lanzarote, La Palma, Madrid-Cuatro Vientos (Spagna)",
           "Irlanda (vuelos de Aer Lingus)": "Irlanda (voli Aer Lingus)", "Leeds Bradford (Reino Unido)": "Leeds Bradford (Regno Unito)", "Bari (Italia)": "Bari", "Toda Italia": "Tutta Italia",
           "Milán-Malpensa (Italia)": "Milano Malpensa", "Venecia (Italia)": "Venezia", "Pisa y Florencia (Italia)": "Pisa e Firenze",
           "Roma-Fiumicino (Italia)": "Roma Fiumicino", "Bolonia (Italia)": "Bologna", "Nápoles, Bari, Milán-Linate, Padua y Roma (Italia)": "Napoli, Bari, Milano Linate, Padova e Roma", "Palermo (Italia)": "Palermo",
           "Lisboa, Oporto y Faro (Portugal)": "Lisbona, Porto e Faro (Portogallo)",
           "Azores (Portugal)": "Azzorre (Portogallo)", "Portugal (bases de Ryanair)": "Portogallo (basi Ryanair)", "Portugal (bases de easyJet)": "Portogallo (basi easyJet)", "Toda Grecia": "Tutta la Grecia", "Argentina (24 aeropuertos, incluidos Ezeiza y Aeroparque)": "Argentina (24 aeroporti, inclusi Ezeiza e Aeroparque)", "Francia (vuelos de Air France)": "Francia (voli Air France)",
           "Toda España: posible impacto en tierra y en el transporte al aeropuerto": "Tutta la Spagna: possibile impatto a terra e sui trasporti per l'aeroporto"},
    "de": {"Bilbao": "Bilbao (Spanien)", "Barcelona-El Prat": "Barcelona-El Prat", "Madrid-Barajas": "Madrid-Barajas",
           "Jerez, A Coruña, Sevilla, Vigo, Fuerteventura, Lanzarote, La Palma, Madrid-Cuatro Vientos":
               "Jerez, A Coruña, Sevilla, Vigo, Fuerteventura, Lanzarote, La Palma, Madrid-Cuatro Vientos (Spanien)",
           "Irlanda (vuelos de Aer Lingus)": "Irland (Aer-Lingus-Flüge)", "Leeds Bradford (Reino Unido)": "Leeds Bradford (Vereinigtes Königreich)", "Bari (Italia)": "Bari (Italien)", "Toda Italia": "Ganz Italien",
           "Milán-Malpensa (Italia)": "Mailand-Malpensa (Italien)", "Venecia (Italia)": "Venedig (Italien)", "Pisa y Florencia (Italia)": "Pisa und Florenz (Italien)",
           "Roma-Fiumicino (Italia)": "Rom-Fiumicino (Italien)", "Bolonia (Italia)": "Bologna (Italien)", "Nápoles, Bari, Milán-Linate, Padua y Roma (Italia)": "Neapel, Bari, Mailand-Linate, Padua und Rom (Italien)", "Palermo (Italia)": "Palermo (Italien)",
           "Lisboa, Oporto y Faro (Portugal)": "Lissabon, Porto und Faro (Portugal)",
           "Azores (Portugal)": "Azoren (Portugal)", "Portugal (bases de Ryanair)": "Portugal (Ryanair-Basen)", "Portugal (bases de easyJet)": "Portugal (easyJet-Basen)", "Toda Grecia": "Ganz Griechenland", "Argentina (24 aeropuertos, incluidos Ezeiza y Aeroparque)": "Argentinien (24 Flughäfen, darunter Ezeiza und Aeroparque)", "Francia (vuelos de Air France)": "Frankreich (Air-France-Flüge)",
           "Toda España: posible impacto en tierra y en el transporte al aeropuerto": "Ganz Spanien: mögliche Auswirkungen am Boden und auf die Anreise zum Flughafen"},
    "pt": {"Bilbao": "Bilbao (Espanha)", "Barcelona-El Prat": "Barcelona-El Prat (Espanha)", "Madrid-Barajas": "Madrid-Barajas (Espanha)",
           "Jerez, A Coruña, Sevilla, Vigo, Fuerteventura, Lanzarote, La Palma, Madrid-Cuatro Vientos":
               "Jerez, Corunha, Sevilha, Vigo, Fuerteventura, Lanzarote, La Palma, Madrid-Cuatro Vientos (Espanha)",
           "Irlanda (vuelos de Aer Lingus)": "Irlanda (voos da Aer Lingus)", "Leeds Bradford (Reino Unido)": "Leeds Bradford (Reino Unido)", "Bari (Italia)": "Bari (Itália)", "Toda Italia": "Toda a Itália",
           "Milán-Malpensa (Italia)": "Milão-Malpensa (Itália)", "Venecia (Italia)": "Veneza (Itália)", "Pisa y Florencia (Italia)": "Pisa e Florença (Itália)",
           "Roma-Fiumicino (Italia)": "Roma-Fiumicino (Itália)", "Bolonia (Italia)": "Bolonha (Itália)", "Nápoles, Bari, Milán-Linate, Padua y Roma (Italia)": "Nápoles, Bari, Milão-Linate, Pádua e Roma (Itália)", "Palermo (Italia)": "Palermo (Itália)",
           "Lisboa, Oporto y Faro (Portugal)": "Lisboa, Porto e Faro",
           "Azores (Portugal)": "Açores", "Portugal (bases de Ryanair)": "Portugal (bases da Ryanair)", "Portugal (bases de easyJet)": "Portugal (bases da easyJet)", "Toda Grecia": "Toda a Grécia", "Argentina (24 aeropuertos, incluidos Ezeiza y Aeroparque)": "Argentina (24 aeroportos, incluindo Ezeiza e Aeroparque)", "Francia (vuelos de Air France)": "França (voos da Air France)",
           "Toda España: posible impacto en tierra y en el transporte al aeropuerto": "Toda a Espanha: possível impacto em terra e no transporte para o aeroporto"},
}

KIND = {"it": {"airline": "Personale della compagnia", "atc": "Controllo del traffico aereo", "airport": "Aeroporto / handling", "general": "Sciopero generale"},
        "de": {"airline": "Personal der Fluggesellschaft", "atc": "Flugsicherung", "airport": "Flughafen / Bodenabfertigung", "general": "Generalstreik"},
        "pt": {"airline": "Pessoal da companhia", "atc": "Controlo de tráfego aéreo", "airport": "Aeroporto / assistência em escala", "general": "Greve geral"}}
COMP = {"it": {"airline": "Di norma sì", "atc": "Di norma no", "airport": "Dipende", "general": "Dipende"},
        "de": {"airline": "In der Regel ja", "atc": "In der Regel nein", "airport": "Kommt darauf an", "general": "Kommt darauf an"},
        "pt": {"airline": "Em regra, sim", "atc": "Em regra, não", "airport": "Depende", "general": "Depende"}}

# Messages of the "Am I owed anything?" checker: (no dates, notice after flight, >=14 days, own staff, ATC, other)
CHECK = {
    "it": ["Indica entrambe le date.", "La data dell'avviso è successiva al volo: controlla le date.",
           "Ti hanno avvisato con {d} giorni: nessuna compensazione fissa per la cancellazione, ma puoi comunque scegliere il rimborso completo o un volo alternativo.",
           "Avvisato con {d} giorni e lo sciopero era del personale della compagnia stessa: molto probabilmente ti spettano 250–600 € a passeggero, oltre al rimborso o a un volo alternativo.",
           "Avvisato con {d} giorni, ma gli scioperi del controllo aereo di solito sono circostanze eccezionali: è difficile ottenere la compensazione. Ti spettano comunque rimborso o volo alternativo, più pasti e albergo durante l'attesa.",
           "Avvisato con {d} giorni. Negli scioperi aeroportuali o generali dipende da se la compagnia poteva evitare la cancellazione: chiedile per iscritto la causa esatta. Rimborso o volo alternativo, più pasti e albergo, ti spettano in ogni caso."],
    "de": ["Bitte beide Daten eingeben.", "Das Datum der Mitteilung liegt nach dem Flug: Bitte prüfen Sie die Daten.",
           "Mitteilung {d} Tage vorher: keine feste Entschädigung für die Annullierung, aber Sie können volle Erstattung oder einen Ersatzflug wählen.",
           "Mitteilung {d} Tage vorher, und es streikte das eigene Personal der Fluggesellschaft: Ihnen stehen sehr wahrscheinlich 250–600 € pro Fluggast zu, dazu Erstattung oder Ersatzflug.",
           "Mitteilung {d} Tage vorher, aber Fluglotsenstreiks gelten meist als außergewöhnliche Umstände: Eine Entschädigung ist unwahrscheinlich. Erstattung oder Ersatzflug sowie Mahlzeiten und Hotel während der Wartezeit stehen Ihnen trotzdem zu.",
           "Mitteilung {d} Tage vorher. Bei Flughafen- oder Generalstreiks kommt es darauf an, ob die Fluggesellschaft die Annullierung hätte vermeiden können: Fragen Sie schriftlich nach der genauen Ursache. Erstattung oder Ersatzflug sowie Mahlzeiten und Hotel stehen Ihnen in jedem Fall zu."],
    "pt": ["Indique as duas datas.", "A data do aviso é posterior ao voo: verifique as datas.",
           "Foi avisado com {d} dias: não há indemnização fixa pelo cancelamento, mas pode escolher o reembolso total ou um voo alternativo.",
           "Avisado com {d} dias e a greve era do pessoal da própria companhia: muito provavelmente tem direito a 250–600 € por passageiro, além do reembolso ou de um voo alternativo.",
           "Avisado com {d} dias, mas as greves do controlo aéreo costumam ser circunstâncias extraordinárias: é difícil obter indemnização. Tem sempre direito a reembolso ou voo alternativo, e a refeições e hotel durante a espera.",
           "Avisado com {d} dias. Nas greves de aeroporto ou gerais, depende de a companhia ter podido evitar o cancelamento: peça-lhe por escrito a causa exata. Reembolso ou voo alternativo, e refeições e hotel, são-lhe sempre devidos."],
}

PAGE = {
    "it": dict(
        title="Scioperi aerei novembre–dicembre 2026: calendario e rimborsi",
        desc="Scioperi ENAV di novembre, sciopero generale in Spagna l'11 e easyJet Portogallo a dicembre: calendario con fonti ufficiali e quando spettano 250–600 €.",
        h1="Scioperi che colpiscono i voli: calendario e i tuoi diritti",
        lead="Aggiornato al {u}. Questi sono gli scioperi proclamati che possono colpire i voli da e per l'Italia, la Spagna e il Portogallo. Se il volo viene cancellato con meno di 14 giorni di preavviso, ciò che decide se ricevi 250–600 € è <strong>chi sciopera</strong>.",
        th="<th>Quando</th><th>Cosa e dove</th><th>Tipo</th><th>Compensazione?</th><th>Stato</th>",
        rules="""<h2>Mi pagano se cancellano il volo per sciopero?</h2>
<ul><li><strong>Sciopero del personale della compagnia</strong> (piloti, assistenti di volo): di norma <strong>sì</strong>. La Corte di giustizia dell'UE ha stabilito che non è una circostanza eccezionale (causa C-28/20).</li>
<li><strong>Sciopero del controllo del traffico aereo</strong> (ENAV): di norma <strong>no</strong>, perché la compagnia non può controllarlo.</li>
<li><strong>Sciopero aeroportuale, di handling o generale</strong>: <strong>dipende</strong> da se la compagnia poteva evitare la cancellazione. Chiedile la causa per iscritto.</li>
<li><strong>Sempre</strong>, qualunque sia lo sciopero: rimborso completo entro 7 giorni o volo alternativo, più pasti, bevande e albergo durante l'attesa.</li>
<li><strong>Se ti avvisano con 14 giorni o più</strong> di anticipo non c'è compensazione fissa per la cancellazione.</li></ul>
<p>In Italia, durante gli scioperi del trasporto aereo, i voli in partenza tra le 07:00 e le 10:00 e tra le 18:00 e le 21:00 sono di norma garantiti per legge (fasce di garanzia). Controlla comunque lo stato del tuo volo con la compagnia.</p>""",
        checker="""<h2>Mi spetta qualcosa? Verificalo</h2>
<form id="sk-form" class="sk"><label>Data del volo <input type="date" id="sk-flight" required></label>
<label>Data in cui ti hanno avvisato della cancellazione <input type="date" id="sk-notice" required></label>
<label>Chi scioperava? <select id="sk-kind"><option value="airline">Il personale della compagnia</option><option value="atc">Controllo del traffico aereo</option><option value="airport">Aeroporto o handling</option><option value="general">Sciopero generale</option></select></label>
<button class="btn btn-sign" type="submit">Verifica</button></form><p id="sk-out" class="lead" aria-live="polite"></p>
<p>Ritardo invece di cancellazione? <a href="/it/">Calcola l'importo esatto per la tua tratta</a>.</p>""",
        sources="Fonti",
        src_names=("Ministero dei Trasporti spagnolo, servizi minimi", "Ministero delle Infrastrutture e dei Trasporti, calendario degli scioperi", "CCOO, sciopero generale dell'11 novembre", "Unite, aeroporto di Leeds Bradford", "DGERT (Portogallo), servizi minimi easyJet"),
        none="Non ci sono più scioperi in corso in questo calendario. Consulta le fonti qui sotto per eventuali nuove proclamazioni.",
        faq_h="Domande frequenti", source="fonte", see=("Il tuo volo", "Calcola quanto ti spetta per la tua tratta, con lettera di reclamo gratuita:", "Calcolatore della compensazione"),
        faq=[("Mi rimborsano il biglietto se cancellano il volo per sciopero?", "Sì. Qualunque sia lo sciopero, puoi scegliere il rimborso completo del biglietto entro 7 giorni o un volo alternativo, e la compagnia deve darti pasti e albergo se devi aspettare."),
             ("Ricevo una compensazione se scioperano i controllori di volo?", "Di norma no: gli scioperi del controllo aereo sono considerati circostanze eccezionali. Hai comunque diritto al rimborso o a un volo alternativo e all'assistenza."),
             ("E se scioperano i piloti o gli assistenti di volo della compagnia?", "Allora di norma sì: la Corte di giustizia dell'UE considera che lo sciopero del personale della compagnia non è eccezionale, quindi ti spettano 250, 400 o 600 € se ti avvisano con meno di 14 giorni.")]),
    "de": dict(
        title="Streiks bei Flügen Nov.–Dez. 2026: Kalender und Entschädigung",
        desc="Fluglotsenstreiks in Italien, Generalstreik in Spanien am 11. November, easyJet Portugal im Dezember: Kalender mit amtlichen Quellen und wann 250–600 € zustehen.",
        h1="Streiks, die Flüge betreffen: Kalender und Ihre Rechte",
        lead="Stand: {u}. Diese angekündigten Streiks können Flüge nach und von Spanien, Italien und Portugal betreffen. Wird Ihr Flug weniger als 14 Tage vorher annulliert, entscheidet <strong>wer streikt</strong> darüber, ob Ihnen 250–600 € zustehen.",
        th="<th>Wann</th><th>Was und wo</th><th>Art</th><th>Entschädigung?</th><th>Status</th>",
        rules="""<h2>Bekomme ich Geld, wenn mein Flug wegen Streik annulliert wird?</h2>
<ul><li><strong>Streik des Personals der Fluggesellschaft</strong> (Piloten, Kabinenpersonal): in der Regel <strong>ja</strong>. Der Gerichtshof der EU hat entschieden, dass dies kein außergewöhnlicher Umstand ist (Rechtssache C-28/20).</li>
<li><strong>Fluglotsenstreik</strong>: in der Regel <strong>nein</strong>, weil die Fluggesellschaft ihn nicht beeinflussen kann.</li>
<li><strong>Streik am Flughafen, bei der Bodenabfertigung oder Generalstreik</strong>: <strong>kommt darauf an</strong>, ob die Fluggesellschaft die Annullierung hätte vermeiden können. Fragen Sie schriftlich nach der Ursache.</li>
<li><strong>Immer</strong>, egal bei welchem Streik: volle Erstattung innerhalb von 7 Tagen oder Ersatzflug sowie Mahlzeiten, Getränke und Hotel während der Wartezeit.</li>
<li><strong>Bei Mitteilung 14 Tage oder früher</strong> gibt es keine feste Entschädigung für die Annullierung.</li></ul>""",
        checker="""<h2>Steht mir etwas zu? Jetzt prüfen</h2>
<form id="sk-form" class="sk"><label>Flugdatum <input type="date" id="sk-flight" required></label>
<label>Datum der Mitteilung über die Annullierung <input type="date" id="sk-notice" required></label>
<label>Wer hat gestreikt? <select id="sk-kind"><option value="airline">Das Personal der Fluggesellschaft</option><option value="atc">Flugsicherung</option><option value="airport">Flughafen oder Bodenabfertigung</option><option value="general">Generalstreik</option></select></label>
<button class="btn btn-sign" type="submit">Prüfen</button></form><p id="sk-out" class="lead" aria-live="polite"></p>
<p>Verspätung statt Annullierung? <a href="/de/">Berechnen Sie hier den genauen Betrag für Ihre Strecke</a>.</p>""",
        sources="Quellen",
        src_names=("Spanisches Verkehrsministerium, Mindestdienste", "Italienisches Ministerium für Infrastruktur und Verkehr, Streikkalender", "CCOO, Generalstreik am 11. November", "Unite, Flughafen Leeds Bradford", "DGERT (Portugal), Mindestdienste easyJet"),
        none="In diesem Kalender laufen keine Streiks mehr. Prüfen Sie die Quellen unten auf neue Ankündigungen.",
        faq_h="Häufige Fragen", source="Quelle", see=("Ihr Flug", "Berechnen Sie, was Ihnen auf Ihrer Strecke zusteht, mit kostenlosem Anspruchsschreiben:", "Entschädigungsrechner"),
        faq=[("Bekomme ich mein Geld zurück, wenn mein Flug wegen Streik annulliert wird?", "Ja. Egal welcher Streik: Sie können die volle Erstattung des Tickets innerhalb von 7 Tagen oder einen Ersatzflug wählen, und die Fluggesellschaft muss Mahlzeiten und Hotel stellen, wenn Sie warten müssen."),
             ("Bekomme ich eine Entschädigung bei einem Fluglotsenstreik?", "In der Regel nicht: Fluglotsenstreiks gelten als außergewöhnliche Umstände. Erstattung oder Ersatzflug und Betreuung stehen Ihnen trotzdem zu."),
             ("Und wenn Piloten oder Kabinenpersonal der Fluggesellschaft streiken?", "Dann in der Regel ja: Der Gerichtshof der EU sieht einen Streik des eigenen Personals nicht als außergewöhnlich an, also stehen Ihnen 250, 400 oder 600 € zu, wenn die Mitteilung weniger als 14 Tage vorher kam.")]),
    "pt": dict(
        title="Greves nos voos novembro–dezembro 2026: calendário e direitos",
        desc="Greves nos voos em Portugal, Espanha e Itália (a da easyJet de 19 a 23 de dezembro foi desconvocada): calendário com fontes oficiais e quando recebe 250–600 €.",
        h1="Greves que afetam os voos: calendário e os seus direitos",
        lead="Atualizado a {u}. Estas são as greves convocadas que podem afetar voos de e para Portugal, Espanha e Itália. Se o voo for cancelado com menos de 14 dias de aviso, o que decide se recebe 250–600 € é <strong>quem faz greve</strong>.",
        th="<th>Quando</th><th>O quê e onde</th><th>Tipo</th><th>Indemnização?</th><th>Estado</th>",
        rules="""<h2>Pagam-me se o voo for cancelado por greve?</h2>
<ul><li><strong>Greve do pessoal da própria companhia</strong> (pilotos, tripulantes de cabine): em regra <strong>sim</strong>. O Tribunal de Justiça da UE decidiu que não é uma circunstância extraordinária (processo C-28/20).</li>
<li><strong>Greve do controlo de tráfego aéreo</strong>: em regra <strong>não</strong>, porque a companhia não a pode controlar.</li>
<li><strong>Greve no aeroporto, na assistência em escala ou greve geral</strong>: <strong>depende</strong> de a companhia ter podido evitar o cancelamento. Peça-lhe a causa por escrito.</li>
<li><strong>Sempre</strong>, seja qual for a greve: reembolso total no prazo de 7 dias ou voo alternativo, e refeições, bebidas e hotel durante a espera.</li>
<li><strong>Se for avisado com 14 dias ou mais</strong> de antecedência, não há indemnização fixa pelo cancelamento.</li></ul>
<p>A greve da easyJet de 19 a 23 de dezembro foi desconvocada pelo SNPVAC a 18 de novembro, mas o sindicato convocou outra, com serviços mínimos fixados, de 30 de dezembro a 3 de janeiro: veja <a href="/pt/greve-easyjet-portugal-dezembro/">o que mudou e o que pode reclamar se o voo for cancelado na mesma</a>.</p>""",
        checker="""<h2>Tenho direito a alguma coisa? Verifique</h2>
<form id="sk-form" class="sk"><label>Data do voo <input type="date" id="sk-flight" required></label>
<label>Data em que foi avisado do cancelamento <input type="date" id="sk-notice" required></label>
<label>Quem fez greve? <select id="sk-kind"><option value="airline">O pessoal da companhia</option><option value="atc">Controlo de tráfego aéreo</option><option value="airport">Aeroporto ou assistência em escala</option><option value="general">Greve geral</option></select></label>
<button class="btn btn-sign" type="submit">Verificar</button></form><p id="sk-out" class="lead" aria-live="polite"></p>
<p>Atraso em vez de cancelamento? <a href="/pt/">Calcule o montante exato para o seu percurso</a>.</p>""",
        sources="Fontes",
        src_names=("Ministério dos Transportes de Espanha, serviços mínimos", "Ministério das Infraestruturas e dos Transportes de Itália, calendário de greves", "CCOO, greve geral de 11 de novembro", "Unite, aeroporto de Leeds Bradford", "DGERT, serviços mínimos da greve da easyJet"),
        none="Já não há greves em curso neste calendário. Consulte as fontes abaixo para novas convocatórias.",
        faq_h="Perguntas frequentes", source="fonte", see=("O seu voo", "Calcule a que tem direito no seu percurso, com carta de reclamação gratuita:", "Calculadora de indemnização"),
        faq=[("Reembolsam-me o bilhete se o voo for cancelado por greve?", "Sim. Seja qual for a greve, pode escolher o reembolso total do bilhete no prazo de 7 dias ou um voo alternativo, e a companhia tem de lhe dar refeições e hotel se tiver de esperar."),
             ("Recebo indemnização se os controladores aéreos fizerem greve?", "Em regra, não: as greves do controlo aéreo são consideradas circunstâncias extraordinárias. Mantém o direito ao reembolso ou a um voo alternativo e à assistência."),
             ("E se fizerem greve os pilotos ou os tripulantes da companhia?", "Então, em regra, sim: o Tribunal de Justiça da UE considera que a greve do pessoal da própria companhia não é extraordinária, por isso tem direito a 250, 400 ou 600 € se for avisado com menos de 14 dias.")]),
}
UPDATED = {"it": "20 novembre 2026", "de": "20. November 2026", "pt": "20 de novembro de 2026"}
