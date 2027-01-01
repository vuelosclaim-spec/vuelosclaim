"""Evergreen guides (ES + EN): cancelled flight, denied boarding/overbooking, extraordinary circumstances.
Facts: Regulation (EC) 261/2004 arts 4, 5, 7, 8, 9, 10 and CJEU case law cited inline.
"""
import json
from html import escape as e

G = [
    {
        "paths": {"es": "/vuelo-cancelado-que-hacer/", "en": "/en/flight-cancelled-what-to-do/"},
        "es": {
            "title": "Vuelo cancelado: qué hacer, reembolso y compensación",
            "desc": "Te han cancelado el vuelo: reembolso o vuelo alternativo, asistencia y compensación de 250–600 €, la regla de los 14 días, plazos y cómo reclamar gratis.",
            "h1": "Vuelo cancelado: qué hacer y cuánto te deben",
            "lead": "Si te cancelan un vuelo que sale de la UE, o que llega a la UE con una aerolínea europea, el reglamento 261/2004 te da tres derechos a la vez. No tienes que elegir entre ellos.",
            "body": """<h2>1. Elige: reembolso o vuelo alternativo</h2>
<p>La aerolínea tiene que ofrecerte, a tu elección, el <strong>reembolso completo del billete en 7 días</strong> o un <strong>transporte alternativo</strong> lo antes posible (o en la fecha que prefieras). Si te han dado un vale o te han recolocado en un vuelo que no te sirve, puedes exigir el dinero.</p>
<h2>2. Asistencia mientras esperas</h2>
<p>Si esperas al vuelo alternativo: comida y bebida, dos llamadas o correos y, si hay que pasar la noche, <strong>hotel y traslado</strong>. Si no te lo dan, paga algo razonable, guarda los tickets y reclámalos después.</p>
<h2>3. Compensación de 250, 400 o 600 €</h2>
<p>Además del reembolso o el vuelo alternativo, te corresponde una cantidad fija por persona según la distancia: <strong>250 €</strong> hasta 1.500 km, <strong>400 €</strong> hasta 3.500 km (o más, si el vuelo es dentro de la UE) y <strong>600 €</strong> a partir de ahí. Salvo que se dé alguno de estos casos:</p>
<ul><li>Te avisaron con <strong>14 días o más</strong> de antelación.</li>
<li>Te avisaron con 7 a 13 días y el vuelo alternativo salía como mucho 2 h antes y llegaba menos de 4 h después del original.</li>
<li>Te avisaron con menos de 7 días y el alternativo salía como mucho 1 h antes y llegaba menos de 2 h después.</li>
<li>La causa fue una <a href="/circunstancias-extraordinarias-vuelo/">circunstancia extraordinaria</a> (meteorología que impide volar, huelga de controladores…).</li></ul>
<p>Si el vuelo alternativo te deja en destino con poco retraso (2, 3 o 4 h según la distancia), la aerolínea puede rebajar la compensación a la mitad.</p>
<h2>Cómo reclamar paso a paso</h2>
<ol><li>Haz captura del aviso de cancelación y pide el motivo por escrito.</li>
<li><a href="/">Calcula cuánto te corresponde</a> con la distancia real de tu ruta.</li>
<li>Reclama en el formulario de compensación de la aerolínea (no el de reembolso: son distintos).</li>
<li>Si no contesta en un mes o lo rechaza, reclama gratis en <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">AESA</a>.</li>
<li>Último paso: juicio verbal, sin abogado si la cantidad no pasa de 2.000 €. En España tienes 5 años para reclamar.</li></ol>
<p>Si hay huelgas a la vista, mira el <a href="/huelgas-vuelos-espana/">calendario de huelgas</a>: quién hace huelga decide si cobras.</p>""",
            "faq": [
                ("¿Me pueden dar un vale en vez de devolverme el dinero?", "Solo si tú lo aceptas por escrito. Por defecto tienes derecho al reembolso en dinero en 7 días."),
                ("¿Si acepto el reembolso pierdo la compensación?", "No. El reembolso y la compensación son derechos distintos y puedes reclamar los dos."),
                ("¿Cuánto me corresponde si me cancelan el vuelo el mismo día?", "Entre 250 y 600 € por persona según la distancia, salvo que la causa sea una circunstancia extraordinaria. Además del reembolso o vuelo alternativo."),
            ],
        },
        "en": {
            "title": "Flight cancelled? Refunds and £220–£520 compensation",
            "desc": "Flight cancelled? Your rights to a refund or new flight, food and hotel, £220–£520 / €250–€600 compensation, the 14-day rule and how to claim for free.",
            "h1": "Flight cancelled: what to do and what you're owed",
            "lead": "If a flight from the UK or EU is cancelled, or one into the UK/EU on a UK or EU airline, UK261 and EU261 give you three rights at the same time. You don't have to choose between them.",
            "body": """<h2>1. Choose: refund or new flight</h2>
<p>The airline must offer you, your choice, a <strong>full refund within 7 days</strong> or <strong>rerouting</strong> at the earliest opportunity (or on a later date that suits you). If you were given a voucher or rebooked onto a flight that doesn't work for you, you can insist on the money.</p>
<h2>2. Care while you wait</h2>
<p>While you wait for the new flight: meals and drinks, a way to communicate and, if you need to stay overnight, <strong>a hotel and transfers</strong>. If the airline doesn't arrange it, pay for something reasonable, keep the receipts and claim them back.</p>
<h2>3. Fixed compensation</h2>
<p>On top of the refund or rerouting, you're owed a fixed amount per passenger depending on distance: <strong>£220 / €250</strong> up to 1,500 km, <strong>£350 / €400</strong> up to 3,500 km (and any longer flight within the EU), <strong>£520 / €600</strong> beyond. Unless:</p>
<ul><li>You were told <strong>14 days or more</strong> before departure.</li>
<li>You were told 7–13 days before and the new flight left no more than 2 hours earlier and arrived less than 4 hours later.</li>
<li>You were told under 7 days before and the new flight left no more than 1 hour earlier and arrived less than 2 hours later.</li>
<li>The cause was an <a href="/en/extraordinary-circumstances-flight-delay/">extraordinary circumstance</a> (weather that makes flying unsafe, an air traffic control strike…).</li></ul>
<p>If the new flight gets you there only slightly late (2, 3 or 4 hours depending on distance), the airline can halve the compensation.</p>
<h2>How to claim</h2>
<ol><li>Screenshot the cancellation notice and ask for the reason in writing.</li>
<li><a href="/en/">Work out what you're owed</a> using your route's real distance.</li>
<li>Claim on the airline's compensation form (not the refund form: they're different).</li>
<li>A refusal, or no answer within 8 weeks (UK flights) or one month (flights from Spain): escalate for free to the airline's ADR scheme or the <a href="https://www.caa.co.uk/passengers-and-public/resolving-travel-problems/" rel="noopener">CAA</a> for flights from the UK, or AESA for flights from Spain.</li>
<li>Last resort: small claims court, no lawyer needed. You have 6 years in England and Wales (5 in Scotland).</li></ol>
<p>Strikes coming up? Check the <a href="/en/flight-strikes-spain-europe/">strike calendar</a>: who is striking decides whether you get paid.</p>""",
            "faq": [
                ("Can the airline give me a voucher instead of a refund?", "Only if you agree to it. By default you're entitled to your money back within 7 days."),
                ("If I take the refund, do I lose the compensation?", "No. The refund and the compensation are separate rights and you can claim both."),
                ("How much do I get if my flight is cancelled on the day?", "£220–£520 or €250–€600 per passenger depending on distance, unless the cause was extraordinary. That's on top of the refund or new flight."),
            ],
        },
    },
    {
        "paths": {"es": "/overbooking-compensacion/", "en": "/en/denied-boarding-overbooking-compensation/"},
        "es": {
            "title": "Overbooking: compensación si no te dejan embarcar",
            "desc": "Si no te dejan embarcar por overbooking te corresponden 250, 400 o 600 €, más reembolso o vuelo alternativo. Qué hacer en el mostrador y si conviene ser voluntario.",
            "h1": "Overbooking: qué te deben si no te dejan embarcar",
            "lead": "Si la aerolínea vende más plazas de las que tiene y te quedas en tierra contra tu voluntad, te corresponde compensación y la aerolínea no puede alegar circunstancias extraordinarias (Tribunal de Justicia de la UE, asunto C-22/11).",
            "body": """<h2>Lo que te corresponde</h2>
<ul><li><strong>Compensación inmediata</strong>: 250 € hasta 1.500 km, 400 € hasta 3.500 km (o más dentro de la UE), 600 € a partir de ahí, por persona.</li>
<li><strong>Reembolso o vuelo alternativo</strong>, a tu elección.</li>
<li><strong>Asistencia</strong>: comida, bebida y hotel si tienes que esperar al día siguiente.</li></ul>
<p>El reglamento dice que la compensación se paga "inmediatamente". Pídela en el mostrador y, si no te la dan, reclámala después con la tarjeta de embarque y una nota por escrito de la denegación.</p>
<h2>Requisitos</h2>
<ul><li>Tener reserva confirmada.</li>
<li>Presentarte a facturación a la hora indicada o, si no la había, 45 minutos antes de la salida.</li>
<li>Que no te nieguen el embarque por motivos justificados (salud, seguridad o documentación de viaje inadecuada, según el art. 2.j del reglamento).</li></ul>
<h2>¿Ser voluntario o no?</h2>
<p>Antes de denegar el embarque, la aerolínea tiene que pedir voluntarios. Si te ofreces, cobras lo que negocies (dinero, vale, puntos) más reembolso o vuelo alternativo, <strong>pero no la compensación fija</strong>. Solo merece la pena si lo que te ofrecen supera lo que te correspondería si te dejaran en tierra, y mejor en dinero que en vale.</p>
<h2>Qué hacer en el aeropuerto, paso a paso</h2>
<ol><li><strong>No firmes nada ni aceptes un vale</strong> sin saber si te tratan como voluntario: si firmas como voluntario, pierdes la compensación fija.</li>
<li><strong>Pide en el mostrador un documento o un correo</strong> que diga que te han denegado el embarque y por qué. Haz foto de la tarjeta de embarque y de la pantalla de salidas.</li>
<li><strong>Elige</strong> entre el reembolso del billete o el vuelo alternativo más próximo, y pide la asistencia (comida, bebida, llamadas y hotel si toca dormir allí).</li>
<li><strong>Pide la compensación en el momento.</strong> Si no te la pagan, reclámala por escrito a la aerolínea y, si no responde en un mes, a AESA.</li></ol>
<h2>Un ejemplo</h2>
<p>Tienes un vuelo Madrid–Londres (unos 1.250 km) y te quedas en tierra por overbooking. Te corresponden <strong>250 €</strong>. Si la aerolínea te reubica en un vuelo que llega a Londres como máximo 2 horas después de tu hora prevista, puede pagarte la mitad, <strong>125 €</strong> (art. 7.2 del reglamento). Si llegas más tarde, cobras los 250 € enteros. En un Madrid–Nueva York (más de 3.500 km) el importe es de 600 €, o 300 € si te reubican y llegas como máximo 4 horas tarde.</p>
<h2>Overbooking en un vuelo de conexión</h2>
<p>Si pierdes el segundo vuelo porque la aerolínea dio tu plaza a otro pasajero al ver que el primero llegaba con retraso, también cuenta como denegación de embarque y te corresponde compensación (Tribunal de Justicia de la UE, asunto C-321/11).</p>
<h2>Si te bajan de clase</h2>
<p>Si te sientan en una clase inferior a la que pagaste, te deben devolver el 30, 50 o 75% del precio de ese trayecto según la distancia.</p>
<p><a href="/">Calcula cuánto te corresponde por tu ruta</a> o compara <a href="/comparativa-empresas-reclamacion-vuelos/">reclamar tú o con una empresa</a>.</p>""",
            "faq": [
                ("¿Me pueden negar la compensación por overbooking alegando causas extraordinarias?", "No. El Tribunal de Justicia de la UE (asunto C-22/11) dice que la denegación de embarque no puede justificarse con circunstancias extraordinarias. Solo la eximen motivos razonables como salud, seguridad o documentación de viaje inadecuada."),
                ("¿Qué pasa si acepto ser voluntario?", "Recibes lo que acuerdes con la aerolínea más reembolso o vuelo alternativo, pero renuncias a la compensación fija de 250–600 €."),
                ("¿Cuánto tiempo tengo para reclamar el overbooking?", "En España, 5 años. Pero cuanto antes reclames, mejor."),
            ],
        },
        "en": {
            "title": "Denied boarding and overbooking compensation",
            "desc": "Bumped off an overbooked flight? You're owed £220–£520 / €250–€600 straight away, plus a refund or new flight. What to do at the gate and whether to volunteer.",
            "h1": "Overbooked flight: what you're owed if you're denied boarding",
            "lead": "If the airline sold more seats than it has and you're left behind against your will, you're owed compensation and the airline can't rely on extraordinary circumstances (CJEU, Case C-22/11).",
            "body": """<h2>What you're owed</h2>
<ul><li><strong>Compensation on the spot</strong>: £220 / €250 up to 1,500 km, £350 / €400 up to 3,500 km (or longer within the EU), £520 / €600 beyond, per passenger.</li>
<li><strong>A refund or a new flight</strong>, your choice.</li>
<li><strong>Care</strong>: food, drinks and a hotel if you have to wait until the next day.</li></ul>
<p>The rules say compensation must be paid "immediately". Ask for it at the desk and, if they won't, claim afterwards with your boarding pass and written confirmation that you were denied boarding.</p>
<h2>Conditions</h2>
<ul><li>A confirmed booking.</li>
<li>Checking in on time, or at least 45 minutes before departure if no time was given.</li>
<li>Not being refused for valid reasons (health, safety, security or inadequate travel documents, Article 2(j)).</li></ul>
<h2>Should you volunteer?</h2>
<p>Before bumping anyone, the airline must ask for volunteers. If you volunteer you get whatever you agree (cash, vouchers, points) plus a refund or new flight, <strong>but not the fixed compensation</strong>. Only worth it if the offer beats what you'd get if bumped, and cash is better than a voucher.</p>
<h2>What to do at the airport, step by step</h2>
<ol><li><strong>Don't sign anything or accept a voucher</strong> until you know whether you're being treated as a volunteer: if you sign as a volunteer, you give up the fixed compensation.</li>
<li><strong>Ask the desk for a document or email</strong> stating that you were denied boarding and why. Take photos of your boarding pass and the departures screen.</li>
<li><strong>Choose</strong> between a refund and the earliest alternative flight, and ask for care (meals, drinks, calls and a hotel if you have to stay overnight).</li>
<li><strong>Ask for compensation on the spot.</strong> If you don't get it, claim it from the airline in writing and, if they don't reply within a month, escalate to the national enforcement body (AESA in Spain, the CAA or an approved ADR scheme in the UK).</li></ol>
<h2>An example</h2>
<p>You're booked Madrid–London (about 1,250 km) and are bumped because of overbooking. You're owed <strong>€250</strong>. If the airline reroutes you on a flight that reaches London no more than 2 hours after your original arrival time, it can pay half, <strong>€125</strong> (Art. 7.2 of the Regulation). If you arrive later, you get the full €250. On Madrid–New York (over 3,500 km) it's €600, or €300 if you're rerouted and arrive no more than 4 hours late.</p>
<h2>Overbooking on a connecting flight</h2>
<p>If you miss your second flight because the airline gave your seat to someone else when it saw your first flight was running late, that also counts as denied boarding and you're owed compensation (EU Court of Justice, case C-321/11).</p>
<h2>Downgraded?</h2>
<p>If you're seated in a lower class than you paid for, you're owed 30%, 50% or 75% of that flight's price back depending on distance.</p>
<p><a href="/en/">Work out what you're owed for your route</a> or compare <a href="/en/flight-compensation-companies-compared/">claiming yourself vs a claims company</a>.</p>""",
            "faq": [
                ("Can the airline refuse overbooking compensation citing extraordinary circumstances?", "No. The Court of Justice of the EU (Case C-22/11) held that denied boarding cannot be justified by extraordinary circumstances. Only reasonable grounds such as health, safety, security or inadequate travel documents exempt the airline."),
                ("What happens if I volunteer?", "You get what you agree with the airline plus a refund or new flight, but you give up the fixed £220–£520 / €250–€600."),
                ("How long do I have to claim?", "Up to 6 years in England and Wales (5 in Scotland) and 5 years in Spain, but the sooner the better."),
            ],
        },
    },
    {
        "paths": {"es": "/circunstancias-extraordinarias-vuelo/", "en": "/en/extraordinary-circumstances-flight-delay/"},
        "es": {
            "title": "Circunstancias extraordinarias: cuándo no se paga",
            "desc": "Avería, huelga, tiempo, aves, tripulación enferma: qué cuenta como circunstancia extraordinaria según el Tribunal de Justicia de la UE, con las sentencias.",
            "h1": "Circunstancias extraordinarias: qué vale y qué no como excusa",
            "lead": "Es la excusa que más usan las aerolíneas para no pagar. Pero el Tribunal de Justicia de la UE la ha acotado mucho: tiene que ser algo ajeno a su actividad normal y que no pudiera evitar tomando todas las medidas razonables.",
            "body": """<h2>No son extraordinarias (te tienen que pagar)</h2>
<ul><li><strong>Averías técnicas</strong> detectadas en el mantenimiento o en la revisión antes de volar (sentencia C-549/07, Wallentin-Hermann).</li>
<li><strong>Huelga del propio personal</strong> de la aerolínea, pilotos o tripulantes (C-28/20, Airhelp contra SAS).</li>
<li><strong>Falta de tripulación o enfermedad repentina</strong> de un tripulante (C-156/22 a C-158/22, TAP).</li>
<li>Problemas de organización, retrasos en cadena por mala planificación o falta de aviones.</li></ul>
<h2>Sí suelen serlo (no hay compensación)</h2>
<ul><li>Meteorología que impide volar con seguridad.</li>
<li>Huelga de controladores aéreos. Las restricciones del control aéreo, solo si la aerolínea identifica su causa de fondo y demuestra que era extraordinaria (TJUE, C-108/26, 2026).</li>
<li>Choque con un pájaro (C-315/15, Pešková).</li>
<li>Un defecto de fabricación oculto que el fabricante o las autoridades revelan (C-257/14, van der Lans).</li>
<li>Un pasajero conflictivo que obliga a desviar el avión, o cierre del aeropuerto.</li></ul>
<h2>Ojo con los retrasos "en cadena"</h2>
<p>Si tu avión venía tarde de un vuelo anterior, la aerolínea solo puede usar esa causa si de verdad fue extraordinaria y si está directamente relacionada con tu retraso (C-74/19). Si te dicen "efecto dominó", pide el motivo concreto por escrito.</p>
<h2>Aunque sea extraordinaria, sigues teniendo derechos</h2>
<p>Reembolso o vuelo alternativo, comida, bebida y hotel mientras esperas. Lo único que se pierde es la compensación fija.</p>
<h2>Qué hacer si te lo alegan</h2>
<ol><li>Pide la causa exacta por escrito.</li>
<li>Comprueba si otros vuelos salieron a la misma hora del mismo aeropuerto: si salieron con normalidad, es un indicio que puedes alegar; la aerolínea tiene que probar la causa.</li>
<li>Si no te convence, reclama igualmente: la aerolínea tiene que demostrarlo, no tú. <a href="/">Calcula cuánto te corresponde</a>.</li></ol>""",
            "faq": [
                ("¿Una avería técnica es circunstancia extraordinaria?", "Normalmente no. El Tribunal de Justicia de la UE dice que las averías forman parte de la actividad normal de la aerolínea, salvo defectos de fabricación ocultos revelados por el fabricante."),
                ("¿La huelga de pilotos o tripulantes es circunstancia extraordinaria?", "No, si es personal de la propia aerolínea (sentencia C-28/20). Sí lo suele ser la huelga de controladores aéreos."),
                ("¿Quién tiene que demostrar la circunstancia extraordinaria?", "La aerolínea. Tiene que probar la causa y que tomó todas las medidas razonables para evitar el retraso o la cancelación."),
            ],
        },
        "en": {
            "title": "Extraordinary circumstances: when airlines don't pay",
            "desc": "Technical fault, strike, weather, bird strike, sick crew: what counts as an extraordinary circumstance under EU261/UK261 according to the courts, and what doesn't.",
            "h1": "Extraordinary circumstances: which airline excuses hold up",
            "lead": "It's the excuse airlines use most to avoid paying. But the EU Court of Justice has narrowed it a lot: it has to be outside the airline's normal activity and something it couldn't avoid even with all reasonable measures. UK courts follow the same case law.",
            "body": """<h2>Not extraordinary (they have to pay)</h2>
<ul><li><strong>Technical faults</strong> found during maintenance or pre-flight checks (case C-549/07, Wallentin-Hermann; followed in the UK in Jet2 v Huzar).</li>
<li><strong>The airline's own staff on strike</strong>, pilots or cabin crew (C-28/20, Airhelp v SAS).</li>
<li><strong>Crew shortages or a crew member falling ill</strong> suddenly (C-156/22 to C-158/22, TAP).</li>
<li>Poor planning, knock-on delays from the airline's own scheduling, or a lack of aircraft.</li></ul>
<h2>Usually extraordinary (no compensation)</h2>
<ul><li>Weather that makes flying unsafe.</li>
<li>Air traffic control strikes. ATC restrictions or system failures (like a NATS outage) only when the airline identifies the underlying cause and proves it was extraordinary (CJEU, C-108/26, 2026).</li>
<li>A bird strike (C-315/15, Pešková).</li>
<li>A hidden manufacturing defect revealed by the manufacturer or authorities (C-257/14, van der Lans).</li>
<li>A disruptive passenger forcing a diversion, or the airport closing.</li></ul>
<h2>Watch out for "knock-on" delays</h2>
<p>If your plane was late from an earlier flight, the airline can only rely on that if the earlier problem really was extraordinary and directly caused your delay (C-74/19). If they say "knock-on effect", ask for the exact reason in writing.</p>
<h2>Even if it is extraordinary, you keep your other rights</h2>
<p>A refund or new flight, plus food, drinks and a hotel while you wait. Only the fixed compensation is lost.</p>
<h2>What to do if the airline uses it</h2>
<ol><li>Ask for the exact cause in writing.</li>
<li>Check whether other flights left the same airport at the same time: if they left normally, that is evidence you can use; the airline has to prove its case.</li>
<li>If you're not convinced, claim anyway: the airline has to prove it, not you. <a href="/en/">Work out what you're owed</a>.</li></ol>""",
            "faq": [
                ("Is a technical fault an extraordinary circumstance?", "Usually not. Courts treat technical problems as part of an airline's normal operations, except hidden manufacturing defects revealed by the manufacturer."),
                ("Is a pilot or cabin crew strike extraordinary?", "Not if it's the airline's own staff (case C-28/20). Air traffic control strikes usually are."),
                ("Who has to prove the extraordinary circumstance?", "The airline. It has to prove the cause and that it took all reasonable measures to avoid the delay or cancellation."),
            ],
        },
    },
    {
        "paths": {"es": "/huelga-general-11-noviembre-vuelos/", "en": "/en/spain-general-strike-11-november-flights/"},
        "es": {
            "title": "Huelga 11 noviembre: vuelos, servicios mínimos y tus derechos",
            "desc": "¿Te cancelaron o retrasaron el vuelo por la huelga del 11N? Qué hacer ahora: reembolso, gastos de comida y hotel y cuándo te corresponden 250–600 €.",
            "h1": "Huelga general del 11 de noviembre: qué pasa con tu vuelo",
            "lead": "CCOO y UGT convocaron una huelga general de 24 horas en toda España el miércoles 11 de noviembre de 2026. Si tu vuelo de ese día se canceló o se retrasó, esto es lo que te corresponde y lo que puedes hacer ahora.",
            "body": """<div class="why" role="note" style="border-left:4px solid #0d6b3b;padding:.8em 1em;background:#e8f4ec"><p><strong>¿Te cancelaron o retrasaron el vuelo el 11N? Esto es lo que puedes hacer ahora:</strong></p>
<ol><li><strong>Reembolso u otro vuelo.</strong> Si te cancelaron el vuelo, eliges entre el reembolso del billete (en un máximo de 7 días) u otro vuelo lo antes posible. No aceptes un bono si prefieres el dinero.</li>
<li><strong>Gastos de asistencia.</strong> Si esperaste y la aerolínea no te dio comida, bebida u hotel, reclámale esos gastos con los tiques (art. 9 del Reglamento 261/2004).</li>
<li><strong>Compensación de 250–600 €: depende de quién hizo huelga.</strong> Si la cancelación se debió a la huelga del personal de la propia aerolínea, normalmente te corresponde (Tribunal de Justicia de la UE, C-28/20). Si se debió a la de controladores o personal del aeropuerto, la aerolínea puede alegar circunstancias extraordinarias. Pide por escrito a la aerolínea el motivo exacto y <a href="/">comprueba tu caso gratis</a>.</li>
<li><strong>Guarda todo:</strong> tarjeta de embarque, el aviso de cancelación o retraso y los tiques.</li></ol></div>
<h2>Cómo fue la huelga (actualizado el 11 de noviembre)</h2>
<ul><li><strong>Fecha:</strong> miércoles 11 de noviembre de 2026, de 00:00 a 24:00, en toda España. En empresas con turnos, el primer turno puede empezar antes de medianoche.</li>
<li><strong>Convocan:</strong> CCOO y UGT, con el apoyo de otros sindicatos.</li>
<li><strong>Servicios mínimos en aeropuertos: ya publicados.</strong> El Ministerio de Transportes ha publicado la resolución para la huelga general del 11 de noviembre en su <a href="https://www.transportes.gob.es/aviacion-civil/informacion-util-al-pasajero/huelga-servicios-minimos" rel="noopener">página oficial de servicios mínimos</a>. Según los resúmenes publicados, protege más los vuelos con las islas, Ceuta y Melilla (entre el 52 % y el 85 % según el aeropuerto) que los internacionales y peninsulares largos (39–64 %) y, sobre todo, que los peninsulares con alternativa por tierra de menos de 5 horas (en torno al 32 % en la mayoría de aeropuertos). Es decir: <strong>en un vuelo nacional corto, la mayoría de vuelos no está garantizada.</strong> Consulta las cifras de tu aeropuerto en la resolución oficial.</li>
<li><strong>Aerolíneas:</strong> según la información publicada a 8 de noviembre, Iberia, Iberia Express y Air Nostrum permiten cambiar la fecha de los vuelos del 11 o pedir el reembolso. Otras aerolíneas aún no han publicado avisos. Mira la web o la app de la tuya.</li></ul>
<p>Sigue el <a href="/huelgas-vuelos-espana/">calendario de huelgas</a>: lo actualizamos con fuentes oficiales.</p>
<h2>Si te cancelan el vuelo: siempre tienes estos derechos</h2>
<ul><li><strong>Reembolso en 7 días o vuelo alternativo</strong>, a tu elección (art. 8 del Reglamento 261/2004).</li>
<li><strong>Asistencia mientras esperas:</strong> comida, bebida y, si hay que pasar la noche, hotel y traslado (art. 9). Si no te lo dan, guarda los tickets y reclámalos.</li></ul>
<p>Estos dos derechos no dependen de quién haga huelga.</p>
<h2>La compensación de 250–600 €: depende</h2>
<ul><li><strong>Si te avisan de la cancelación con 14 días o más</strong> (para el 11 de noviembre, el 28 de octubre o antes): no hay compensación fija.</li>
<li><strong>Si la huelga es del personal de la propia aerolínea</strong> (tripulación, pilotos, su personal de tierra): el TJUE considera que no es una circunstancia extraordinaria (asunto C-28/20, Airhelp contra SAS). Si te avisan con menos de 14 días, normalmente te corresponde la compensación.</li>
<li><strong>Si la huelga es de controladores, del aeropuerto o de empresas ajenas a la aerolínea:</strong> suele considerarse circunstancia extraordinaria y normalmente no hay compensación.</li>
<li><strong>Huelga general:</strong> no hay una sentencia del TJUE específica. Lo que cuenta es qué personal paró y por qué se canceló tu vuelo. Por eso es clave pedir el motivo por escrito.</li></ul>
<h2>Qué hacer si vuelas el 11 de noviembre</h2>
<ol><li>Revisa la app o el correo de tu aerolínea los días previos.</li>
<li>Si te cancelan, haz captura del aviso, anota la fecha en que te avisaron y pide el motivo por escrito.</li>
<li>Elige reembolso o vuelo alternativo y guarda todos los tickets de gastos.</li>
<li><a href="/">Comprueba gratis si te corresponde compensación</a> y genera la carta para reclamar tú mismo.</li>
<li>Si la aerolínea no responde en un mes o lo rechaza, reclama gratis en <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">AESA</a>.</li></ol>
<p>Más detalle: <a href="/vuelo-cancelado-que-hacer/">vuelo cancelado, qué hacer</a>, <a href="/circunstancias-extraordinarias-vuelo/">circunstancias extraordinarias</a> y <a href="/huelga-vueling/">¿hay huelga de Vueling?</a></p>""",
            "faq": [
                ("¿Hay vuelos el 11 de noviembre de 2026?", "Sí, la huelga no cierra los aeropuertos, pero habrá cancelaciones y retrasos. El Ministerio de Transportes ya ha fijado servicios mínimos: protegen más los vuelos con las islas que los nacionales cortos."),
                ("¿Ya están publicados los servicios mínimos del 11N?", "Sí. El Ministerio de Transportes los ha publicado en su página de resoluciones de servicios mínimos, con porcentajes distintos por aeropuerto y tipo de vuelo."),
                ("¿Debo cancelar yo mi vuelo del 11 de noviembre?", "No. Si cancelas tú, puedes perder el reembolso y la compensación. Espera a que la aerolínea te avise o usa el cambio gratuito si tu aerolínea lo ofrece."),
                ("¿Me compensan si me cancelan el vuelo por la huelga general?", "Depende de cuándo te avisaron y de qué personal hizo huelga. Con aviso de 14 días o más, no. Si fue el personal de la propia aerolínea y te avisaron con menos, normalmente sí. El reembolso o vuelo alternativo y la asistencia te corresponden siempre."),
                ("¿Qué día es el límite de los 14 días para el 11 de noviembre?", "El 28 de octubre. Una cancelación comunicada ese día o antes no da derecho a compensación fija."),
            ],
        },
        "en": {
            "title": "Spain strike 11 November: flights, minimum services, rights",
            "desc": "Was your flight cancelled or delayed by Spain's 11 November strike? What to do now: refund, meals and hotel costs, and when you're owed €250–600.",
            "h1": "Spain general strike on 11 November: what it means for your flight",
            "lead": "Spain's two main unions, CCOO and UGT, called a 24-hour nationwide general strike on Wednesday 11 November 2026. If your flight that day was cancelled or delayed, here's what you're entitled to and what to do now.",
            "body": """<div class="why" role="note" style="border-left:4px solid #0d6b3b;padding:.8em 1em;background:#e8f4ec"><p><strong>Was your flight cancelled or delayed on 11 November? Here's what you can do now:</strong></p>
<ol><li><strong>Refund or another flight.</strong> If your flight was cancelled, you choose between a refund (within 7 days) or rerouting as soon as possible. Don't accept a voucher if you'd rather have the money.</li>
<li><strong>Care costs.</strong> If you had to wait and the airline didn't give you meals, drinks or a hotel, claim those costs back with your receipts (Art. 9 of Regulation 261/2004).</li>
<li><strong>€250–600 compensation: it depends on who was on strike.</strong> If the cancellation was caused by the airline's own staff striking, you're usually owed it (CJEU, C-28/20). If it was air traffic control or airport staff, the airline may claim extraordinary circumstances. Ask the airline in writing for the exact reason and <a href="/en/">check your case for free</a>.</li>
<li><strong>Keep everything:</strong> boarding pass, the cancellation or delay notice and your receipts.</li></ol></div>
<h2>How the strike went (updated 11 November)</h2>
<ul><li><strong>Date:</strong> Wednesday 11 November 2026, 00:00 to 24:00, across Spain. Shift workers may start before midnight.</li>
<li><strong>Called by:</strong> CCOO and UGT, backed by other unions.</li>
<li><strong>Airport minimum services: now published.</strong> Spain's Ministry of Transport has published its decision for the 11 November general strike on its <a href="https://www.transportes.gob.es/aviacion-civil/informacion-util-al-pasajero/huelga-servicios-minimos" rel="noopener">official minimum services page</a>. According to published summaries, flights to the islands, Ceuta and Melilla are better protected (52–85% depending on the airport) than international and long domestic flights (39–64%) and, above all, domestic flights with a land alternative under 5 hours (around 32% at most airports). In short: <strong>most short domestic flights are not guaranteed.</strong> Check your airport's figures in the official decision.</li>
<li><strong>Airlines:</strong> according to information published on 8 November, Iberia, Iberia Express and Air Nostrum let you change the date of 11 November flights or get a refund. Other airlines haven't posted notices yet. Check your airline's website or app.</li></ul>
<p>Keep an eye on our <a href="/en/flight-strikes-spain-europe/">strike calendar</a>, updated from official sources.</p>
<h2>If your flight is cancelled: you always get this</h2>
<ul><li><strong>A refund within 7 days or a new flight</strong>, your choice (Art. 8 of EU261; the same applies under UK261).</li>
<li><strong>Care while you wait:</strong> meals, drinks and, if you're stuck overnight, a hotel and transfers (Art. 9). If the airline doesn't provide it, keep your receipts and claim them back.</li></ul>
<p>These two rights don't depend on who is on strike.</p>
<h2>€250–600 / £220–520 compensation: it depends</h2>
<ul><li><strong>Cancellation notified 14 days or more in advance</strong> (for 11 November, on or before 28 October): no fixed compensation.</li>
<li><strong>The airline's own staff on strike</strong> (cabin crew, pilots, its ground staff): the EU Court of Justice says this is not an extraordinary circumstance (case C-28/20, Airhelp v SAS). With less than 14 days' notice, compensation usually applies.</li>
<li><strong>Air traffic control, airport or other outside staff on strike:</strong> usually treated as extraordinary, so usually no compensation.</li>
<li><strong>General strike:</strong> there's no specific EU Court ruling. What matters is which staff stopped work and why your flight was cancelled, so ask the airline for the reason in writing.</li></ul>
<h2>What to do if you're flying on 11 November</h2>
<ol><li>Check your airline's app or emails in the days before.</li>
<li>If your flight is cancelled, screenshot the notice, note the date you were told and ask for the reason in writing.</li>
<li>Choose a refund or a new flight and keep every receipt.</li>
<li><a href="/en/">Check for free whether compensation applies</a> and generate a claim letter to send yourself.</li>
<li>If the airline refuses or doesn't reply, escalate for free: AESA for flights from Spain, or the airline's ADR scheme or the <a href="https://www.caa.co.uk/passengers-and-public/resolving-travel-problems/" rel="noopener">CAA</a> for UK flights.</li></ol>
<p>More detail: <a href="/en/flight-cancelled-what-to-do/">flight cancelled, what to do</a>, <a href="/en/extraordinary-circumstances-flight-delay/">extraordinary circumstances</a> and <a href="/en/vueling-strike/">is there a Vueling strike?</a></p>""",
            "faq": [
                ("Will there be flights on 11 November 2026?", "Yes, the strike doesn't close airports, but expect cancellations and delays. Spain's Ministry of Transport has set minimum services, which protect island flights more than short domestic ones."),
                ("Have the 11 November minimum services been published?", "Yes. Spain's Ministry of Transport has published them on its minimum services page, with different percentages by airport and type of flight."),
                ("Should I cancel my 11 November flight myself?", "No. If you cancel, you can lose your refund and compensation. Wait for the airline to notify you, or use a free change if your airline offers one."),
                ("Do I get compensation if my flight is cancelled because of the general strike?", "It depends on when you were told and which staff went on strike. With 14 days' notice or more, no. If it was the airline's own staff and you were told with less notice, usually yes. A refund or new flight and care while you wait always apply."),
                ("What is the 14-day cut-off date for 11 November flights?", "28 October. A cancellation notified on or before that day carries no fixed compensation."),
            ],
        },
    },
    {
        "paths": {"es": "/huelga-easyjet-portugal-diciembre/", "en": "/en/easyjet-portugal-strike-december/", "pt": "/pt/greve-easyjet-portugal-dezembro/"},
        "es": {
            "title": "Huelga easyJet Portugal: 30 diciembre a 3 enero",
            "desc": "Huelga de easyJet en Portugal del 30 de diciembre al 3 de enero, con servicios mínimos; la del 19 al 23, desconvocada. Qué te corresponde si te cancelan.",
            "h1": "Huelga de easyJet en Portugal: del 30 de diciembre al 3 de enero",
            "lead": "El sindicato portugués de tripulantes SNPVAC desconvocó el 18 de noviembre la huelga del personal de cabina de easyJet con base en Portugal prevista del 19 al 23 de diciembre de 2026, pero el 11 de diciembre anunció otra del 30 de diciembre al 3 de enero. Si te cancelan con poco aviso, al ser una huelga de la propia plantilla normalmente te corresponde compensación.",
            "body": """<h2>Nueva huelga: del 30 de diciembre al 3 de enero (actualizado el 30 de diciembre)</h2>
<ul><li><strong>Qué se ha anunciado:</strong> cinco días de huelga de los tripulantes de cabina de easyJet con base en Portugal. El SNPVAC la anunció el 11 de diciembre, después de que el 88 % de los votantes rechazara la propuesta de la empresa (<a href="https://dinheirovivo.dn.pt/economia/tripulantes-da-easyjet-rejeitam-acordo-de-empresa-e-convocam-greve-de-30-de-dezembro-e-3-de-janeiro" rel="noopener">Dinheiro Vivo, con información de Lusa</a>).</li>
<li><strong>Vuelos programados esos días:</strong> 293, según la prensa: 188 en Oporto y 105 en Lisboa (<a href="https://cnnportugal.iol.pt/greve/greve-ryanair/easyjet-e-ryanair-convocam-greves-em-portugal-que-podem-afetar-o-trafego-aereo-no-natal/20261212/6b1d64840cf29f111c0f6a12" rel="noopener">CNN Portugal</a>). Son los vuelos que podrían verse afectados, no vuelos cancelados.</li>
<li><strong>Servicios mínimos (21 de diciembre):</strong> los ha fijado el Gobierno portugués (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-81-21-12-snpvac_easyjet-greve-30-e-31-de-dezembro-de-2026-e-1-2-e-3-de-janeiro-de-2027" rel="noopener">despacho n.º 81 de la DGERT</a>), que confirma los cinco días de huelga. Tiene en cuenta la proximidad del fin de año y los enlaces con Madeira. El detalle está en el PDF del despacho, enlazado en esa página.</li>
<li><strong>Vuelos cancelados (29 de diciembre):</strong> easyJet ha cancelado por adelantado 280 vuelos y prevé operar en torno al 61 % de los vuelos programados con origen o destino en Portugal, con aviones y tripulaciones de otras bases europeas, según explicó la aerolínea a la agencia Lusa (<a href="https://dinheirovivo.dn.pt/empresas/easyjet-cancela-280-voos-e-prev-operar-61-dos-voos-programados-durante-a-greve" rel="noopener">DN/Lusa</a>). No ha publicado la lista de vuelos ni consta qué rutas con España se ven afectadas: revisa tu reserva y los avisos de easyJet. La huelga está en el <a href="/huelgas-vuelos-espana/">calendario de huelgas</a>.</li>
<li><strong>El plazo de 14 días ya ha pasado:</strong> si easyJet te avisa a partir del 21 de diciembre, lo hace con menos de 14 días para cualquiera de los cinco días de huelga. Normalmente te corresponde compensación, salvo que te ofrezca un vuelo alternativo dentro de los márgenes de horario que fija el Reglamento 261/2004.</li>
<li><strong>Qué hacer ahora:</strong> no anules tu billete por tu cuenta. Espera a lo que te comunique easyJet y guarda el aviso con su fecha.</li></ul>
<h2>La huelga del 19 al 23 de diciembre: desconvocada</h2>
<p>El SNPVAC la desconvocó el 18 de noviembre, tras una reunión en la DGERT en la que easyJet presentó una propuesta para negociar (<a href="https://www.rtp.pt/noticias/economia/greve-dos-tripulantes-de-cabine-da-easyjet-prevista-para-dezembro-desconvocada_n1780005" rel="noopener">RTP</a>). Si aun así te cancelan o retrasan el vuelo en esas fechas, tus derechos son los que explicamos abajo.</p>
<h2>Lo que se convocó del 19 al 23 de diciembre</h2>
<ul><li><strong>Fechas:</strong> del 19 al 23 de diciembre de 2026, ambos incluidos.</li>
<li><strong>Quién:</strong> tripulantes de cabina de easyJet con base en <strong>Lisboa, Oporto y Faro</strong>, convocados por el SNPVAC.</li>
<li><strong>Servicios mínimos:</strong> los ha fijado el Gobierno portugués (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-51-25-09-easyjet_snpvac-greve-de-3-a-6-de-outubro-e-de-19-a-23-dezembro" rel="noopener">despacho de la DGERT</a>), con protección reforzada por la Navidad y para los enlaces con Madeira. El texto no publica una lista de vuelos garantizados.</li>
<li><strong>Precedente:</strong> en la huelga del 2 al 6 de octubre, el sindicato habló de 370 vuelos cancelados, la mayoría antes de empezar la huelga (<a href="https://www.rtp.pt/noticias/economia/greve-dos-tripulantes-da-easyjet-originou-o-cancelamento-de-370-voos-diz-sindicato_n1769960" rel="noopener">RTP</a>). easyJet dijo que canceló de forma preventiva para dar más previsibilidad.</li></ul>
<p>Una huelga así afecta sobre todo a los vuelos que operan tripulaciones de las bases portuguesas, es decir, los que salen de Lisboa, Oporto o Faro o vuelven a ellas. Los vuelos de easyJet con tripulaciones de otras bases, como las españolas, en principio no están convocados. Revisa siempre tu reserva.</p>
<h2>Si te cancelan el vuelo: siempre tienes estos derechos</h2>
<ul><li><strong>Reembolso en 7 días o vuelo alternativo</strong>, a tu elección (art. 8 del Reglamento 261/2004).</li>
<li><strong>Asistencia mientras esperas:</strong> comida, bebida y, si hay que pasar la noche, hotel y traslado (art. 9). Si no te lo dan, guarda los tickets y reclámalos.</li></ul>
<h2>La compensación de 250–600 €: aquí normalmente sí</h2>
<p>El Tribunal de Justicia de la UE dice que la huelga del personal de la propia aerolínea <strong>no es una circunstancia extraordinaria</strong> (asunto C-28/20, Airhelp contra SAS). Por eso, si te cancelan con menos de 14 días de aviso o llegas con más de 3 horas de retraso por la huelga, normalmente te corresponde la compensación:</p>
<ul><li><strong>250 €</strong> hasta 1.500 km (por ejemplo, la mayoría de vuelos entre Portugal y España).</li>
<li><strong>400 €</strong> entre 1.500 y 3.500 km, o cualquier vuelo más largo dentro de la UE.</li>
<li><strong>600 €</strong> a partir de 3.500 km fuera de la UE.</li></ul>
<h2>La fecha clave: 14 días antes de tu vuelo</h2>
<p>Si easyJet te avisa de la cancelación con 14 días o más de antelación, no hay compensación fija (sí reembolso o vuelo alternativo):</p>
<ul><li>Vuelo el <strong>19 de diciembre</strong>: un aviso el 5 de diciembre o antes no da compensación.</li>
<li>Vuelo el <strong>23 de diciembre</strong>: un aviso el 9 de diciembre o antes no da compensación.</li>
<li>Vuelo el <strong>30 de diciembre</strong>: un aviso el 16 de diciembre o antes no da compensación.</li>
<li>Vuelo el <strong>3 de enero</strong>: un aviso el 20 de diciembre o antes no da compensación.</li></ul>
<p>Guarda el correo o el SMS del aviso con su fecha: es lo que decide si cobras.</p>
<h2>Qué hacer si vuelas con easyJet esos días</h2>
<ol><li>Revisa la app o el correo de easyJet en las semanas previas.</li>
<li>Si te cancelan, haz captura del aviso y anota la fecha en que te avisaron.</li>
<li>Elige reembolso o vuelo alternativo y guarda todos los tickets de gastos.</li>
<li><a href="/">Calcula gratis cuánto te corresponde</a> con la distancia de tu ruta y genera la carta para reclamar tú mismo.</li>
<li>Reclama a easyJet por su formulario (mira <a href="/compensacion-retraso-easyjet/">cómo reclamar a easyJet</a>). Si no responde o lo rechaza, acude al organismo del país de salida: la ANAC en Portugal o <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">AESA</a> en España.</li></ol>
<p>Más detalle: <a href="/vuelo-cancelado-que-hacer/">vuelo cancelado, qué hacer</a>.</p>""",
            "faq": [
                ("¿Sigue en pie la huelga de easyJet en Portugal del 19 al 23 de diciembre?", "No. El SNPVAC la desconvocó el 18 de noviembre de 2026 para retomar la negociación con easyJet. Después, el 11 de diciembre, anunció otra huelga del 30 de diciembre al 3 de enero."),
                ("¿Hay huelga de easyJet en Portugal en Nochevieja?", "Está convocada. El sindicato SNPVAC comunicó el 11 de diciembre cinco días de huelga de tripulantes de cabina, del 30 de diciembre al 3 de enero. El Gobierno portugués fijó servicios mínimos el 21 de diciembre. El 29 de diciembre easyJet dijo a la agencia Lusa que ha cancelado 280 vuelos y prevé operar en torno al 61 % de los programados."),
                ("¿Me pagan compensación si easyJet cancela mi vuelo por la huelga?", "Normalmente sí, si te avisan con menos de 14 días: la huelga de la propia plantilla no es circunstancia extraordinaria (TJUE, C-28/20). Son 250, 400 o 600 € según la distancia, además del reembolso o vuelo alternativo."),
                ("¿Y si me avisan con más de 14 días?", "Entonces no hay compensación fija, pero sí puedes elegir el reembolso completo o un vuelo alternativo. Para un vuelo el 30 de diciembre, el límite es el 16 de diciembre."),
            ],
        },
        "pt": {
            "title": "Greve easyJet: 30 de dezembro a 3 de janeiro",
            "desc": "Greve na easyJet em Portugal de 30 de dezembro a 3 de janeiro, com serviços mínimos; a de 19 a 23, desconvocada. O que lhe é devido se o voo for cancelado.",
            "h1": "Greve da easyJet em Portugal: de 30 de dezembro a 3 de janeiro",
            "lead": "O SNPVAC desconvocou a 18 de novembro a greve dos tripulantes de cabine da easyJet com base em Portugal prevista de 19 a 23 de dezembro de 2026, mas a 11 de dezembro anunciou outra, de 30 de dezembro a 3 de janeiro. Se o seu voo for cancelado com pouco aviso, como é uma greve do pessoal da própria companhia, em regra tem direito a indemnização.",
            "body": """<h2>Nova greve: de 30 de dezembro a 3 de janeiro (atualizado a 30 de dezembro)</h2>
<ul><li><strong>O que foi anunciado:</strong> cinco dias de greve dos tripulantes de cabine da easyJet com base em Portugal. O SNPVAC anunciou-a a 11 de dezembro, depois de 88% dos votantes terem rejeitado a proposta da empresa (<a href="https://dinheirovivo.dn.pt/economia/tripulantes-da-easyjet-rejeitam-acordo-de-empresa-e-convocam-greve-de-30-de-dezembro-e-3-de-janeiro" rel="noopener">Dinheiro Vivo, com informação da Lusa</a>).</li>
<li><strong>Voos programados nesses dias:</strong> 293, segundo a imprensa: 188 no Porto e 105 em Lisboa (<a href="https://cnnportugal.iol.pt/greve/greve-ryanair/easyjet-e-ryanair-convocam-greves-em-portugal-que-podem-afetar-o-trafego-aereo-no-natal/20261212/6b1d64840cf29f111c0f6a12" rel="noopener">CNN Portugal</a>). São os voos que podem ser afetados, não voos cancelados.</li>
<li><strong>Serviços mínimos (21 de dezembro):</strong> foram fixados pelo Governo (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-81-21-12-snpvac_easyjet-greve-30-e-31-de-dezembro-de-2026-e-1-2-e-3-de-janeiro-de-2027" rel="noopener">despacho n.º 81, DGERT</a>), que confirma os cinco dias de greve. O despacho tem em conta a proximidade do fim do ano e as ligações à Madeira. O detalhe está no PDF do despacho, com ligação nessa página.</li>
<li><strong>Voos cancelados (29 de dezembro):</strong> a easyJet cancelou antecipadamente 280 voos e prevê operar cerca de 61 % dos voos programados de e para Portugal, com aviões e tripulações de outras bases europeias, segundo explicou a companhia à agência Lusa (<a href="https://dinheirovivo.dn.pt/empresas/easyjet-cancela-280-voos-e-prev-operar-61-dos-voos-programados-durante-a-greve" rel="noopener">DN/Lusa</a>). Não publicou a lista de voos: consulta a tua reserva e os avisos da easyJet. A greve está no <a href="/pt/greves-voos/">calendário de greves</a>.</li>
<li><strong>O prazo de 14 dias já passou:</strong> se a easyJet o avisar a partir de 21 de dezembro, fá-lo com menos de 14 dias para qualquer um dos cinco dias de greve. Em regra tem direito a indemnização, salvo se lhe oferecer um voo alternativo dentro das margens de horário previstas no Regulamento 261/2004.</li>
<li><strong>O que fazer agora:</strong> não cancele o bilhete por sua iniciativa. Aguarde a comunicação da easyJet e guarde o aviso com a data.</li></ul>
<h2>A greve de 19 a 23 de dezembro: desconvocada</h2>
<p>O SNPVAC desconvocou-a a 18 de novembro, após uma reunião na DGERT em que a easyJet apresentou uma proposta para negociar (<a href="https://www.rtp.pt/noticias/economia/greve-dos-tripulantes-de-cabine-da-easyjet-prevista-para-dezembro-desconvocada_n1780005" rel="noopener">RTP</a>). Se, mesmo assim, o seu voo for cancelado ou se atrasar nessas datas, os seus direitos são os que explicamos abaixo.</p>
<h2>O que tinha sido convocado de 19 a 23 de dezembro</h2>
<ul><li><strong>Datas:</strong> de 19 a 23 de dezembro de 2026, inclusive.</li>
<li><strong>Quem:</strong> tripulantes de cabine da easyJet com base em <strong>Lisboa, Porto e Faro</strong>, convocados pelo SNPVAC.</li>
<li><strong>Serviços mínimos:</strong> fixados pelo Governo (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-51-25-09-easyjet_snpvac-greve-de-3-a-6-de-outubro-e-de-19-a-23-dezembro" rel="noopener">despacho da DGERT</a>), com proteção reforçada para as deslocações de Natal e para as ligações à Madeira. O despacho não publica uma lista de voos garantidos.</li>
<li><strong>Precedente:</strong> na greve de 2 a 6 de outubro, o sindicato falou em 370 voos cancelados, a maioria antes de a greve começar (<a href="https://www.rtp.pt/noticias/economia/greve-dos-tripulantes-da-easyjet-originou-o-cancelamento-de-370-voos-diz-sindicato_n1769960" rel="noopener">RTP</a>). A easyJet disse que cancelou de forma preventiva para dar mais previsibilidade aos passageiros.</li></ul>
<p>Uma greve destas afeta sobretudo os voos operados por tripulações das bases portuguesas, ou seja, os que partem de Lisboa, Porto ou Faro ou regressam a estes aeroportos. Os voos da easyJet com tripulações de outras bases, como as do Reino Unido ou de Espanha, em princípio não estão abrangidos. Confirme sempre a sua reserva.</p>
<h2>Se o voo for cancelado: tem sempre estes direitos</h2>
<ul><li><strong>Reembolso no prazo de 7 dias ou voo alternativo</strong>, à sua escolha (art. 8.º do Regulamento 261/2004).</li>
<li><strong>Assistência durante a espera:</strong> refeições, bebidas e, se tiver de passar a noite, hotel e transporte (art. 9.º). Se não lhe derem nada, guarde os recibos e reclame-os.</li></ul>
<h2>A indemnização de 250–600 €: aqui, em regra, sim</h2>
<p>O Tribunal de Justiça da UE decidiu que a greve do pessoal da própria companhia <strong>não é uma circunstância extraordinária</strong> (processo C-28/20, Airhelp contra SAS). Por isso, se o voo for cancelado com menos de 14 dias de aviso ou chegar com mais de 3 horas de atraso por causa da greve, em regra tem direito a:</p>
<ul><li><strong>250 €</strong> até 1500 km (por exemplo, Lisboa–Madrid ou Porto–Paris).</li>
<li><strong>400 €</strong> entre 1500 e 3500 km, ou qualquer voo mais longo dentro da UE (por exemplo, Lisboa–Londres ou Faro–Berlim).</li>
<li><strong>600 €</strong> a partir de 3500 km fora da UE.</li></ul>
<h2>A data-chave: 14 dias antes do voo</h2>
<p>Se a easyJet o avisar do cancelamento com 14 dias ou mais de antecedência, não há indemnização fixa (mas tem direito a reembolso ou voo alternativo):</p>
<ul><li>Voo a <strong>19 de dezembro</strong>: um aviso até 5 de dezembro, inclusive, não dá indemnização.</li>
<li>Voo a <strong>23 de dezembro</strong>: um aviso até 9 de dezembro, inclusive, não dá indemnização.</li>
<li>Voo a <strong>30 de dezembro</strong>: um aviso até 16 de dezembro, inclusive, não dá indemnização.</li>
<li>Voo a <strong>3 de janeiro</strong>: um aviso até 20 de dezembro, inclusive, não dá indemnização.</li></ul>
<p>Guarde o e-mail ou a SMS do aviso, com a data: é isso que decide se recebe.</p>
<h2>O que fazer se voar com a easyJet nesses dias</h2>
<ol><li>Consulte a aplicação e o e-mail da easyJet nas semanas anteriores.</li>
<li>Se o voo for cancelado, faça uma captura do aviso e anote a data em que foi informado.</li>
<li>Escolha o reembolso ou o voo alternativo e guarde todos os recibos de despesas.</li>
<li><a href="/pt/">Calcule gratuitamente quanto lhe é devido</a> com a distância do seu percurso e gere a carta para reclamar sozinho.</li>
<li>Reclame à easyJet pelo formulário da companhia. Se não responder em 6 semanas ou recusar, reclame gratuitamente à <a href="https://www.anac.pt/vPT/Passageiros/DireitosPassageiro/comoapresentarumaqueixa/Paginas/Comoapresentarumareclamacao.aspx" rel="noopener">ANAC</a> (voos com partida de Portugal; até 3 anos a contar da data do voo) ou à <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">AESA</a> se o voo partiu de Espanha.</li></ol>""",
            "faq": [
                ("A greve da easyJet de 19 a 23 de dezembro mantém-se?", "Não. O SNPVAC desconvocou-a a 18 de novembro de 2026 para retomar as negociações com a easyJet. Depois, a 11 de dezembro, anunciou outra greve, de 30 de dezembro a 3 de janeiro."),
                ("Há greve da easyJet na passagem de ano?", "Está convocada. O SNPVAC comunicou a 11 de dezembro cinco dias de greve dos tripulantes de cabine, de 30 de dezembro a 3 de janeiro. O Governo fixou serviços mínimos a 21 de dezembro. A 29 de dezembro a easyJet disse à Lusa que cancelou 280 voos e prevê operar cerca de 61 % dos voos programados."),
                ("Recebo indemnização se a easyJet cancelar o meu voo por causa da greve?", "Em regra, sim, se for avisado com menos de 14 dias: a greve do pessoal da própria companhia não é uma circunstância extraordinária (TJUE, C-28/20). São 250, 400 ou 600 € consoante a distância, além do reembolso ou do voo alternativo."),
                ("E se me avisarem com mais de 14 dias?", "Nesse caso não há indemnização fixa, mas pode escolher o reembolso total ou um voo alternativo. Para um voo a 30 de dezembro, o limite é 16 de dezembro."),
            ],
        },
        "en": {
            "title": "easyJet Portugal strike: 30 December to 3 January",
            "desc": "easyJet cabin crew strike in Portugal, 30 December to 3 January, with minimum services; the 19–23 December one is off. What you're owed if you're cancelled.",
            "h1": "easyJet Portugal strike: 30 December to 3 January",
            "lead": "Portugal's cabin crew union SNPVAC called off on 18 November the strike by easyJet cabin crew based in Portugal planned for 19 to 23 December 2026, but on 11 December it announced another, from 30 December to 3 January. If you get a short-notice cancellation, it's the airline's own staff striking, so you're usually owed compensation.",
            "body": """<h2>New strike: 30 December to 3 January (updated 30 December)</h2>
<ul><li><strong>What has been announced:</strong> a five-day strike by easyJet cabin crew based in Portugal. SNPVAC announced it on 11 December, after 88% of voters rejected the company's offer (<a href="https://dinheirovivo.dn.pt/economia/tripulantes-da-easyjet-rejeitam-acordo-de-empresa-e-convocam-greve-de-30-de-dezembro-e-3-de-janeiro" rel="noopener">Dinheiro Vivo, citing the Lusa agency</a>, in Portuguese).</li>
<li><strong>Flights scheduled on those days:</strong> 293, according to press reports: 188 in Porto and 105 in Lisbon (<a href="https://cnnportugal.iol.pt/greve/greve-ryanair/easyjet-e-ryanair-convocam-greves-em-portugal-que-podem-afetar-o-trafego-aereo-no-natal/20261212/6b1d64840cf29f111c0f6a12" rel="noopener">CNN Portugal</a>). These are flights that could be affected, not cancelled flights.</li>
<li><strong>Minimum services (21 December):</strong> set by the Portuguese government (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-81-21-12-snpvac_easyjet-greve-30-e-31-de-dezembro-de-2026-e-1-2-e-3-de-janeiro-de-2027" rel="noopener">DGERT order no. 81</a>, in Portuguese), which confirms the five strike days. It takes into account the New Year period and links with Madeira. The detail is in the order's PDF, linked from that page.</li>
<li><strong>Cancelled flights (29 December):</strong> easyJet has cancelled 280 flights in advance and expects to operate about 61% of its scheduled flights to and from Portugal, using aircraft and crews from other European bases, the airline told the Lusa news agency (<a href="https://dinheirovivo.dn.pt/empresas/easyjet-cancela-280-voos-e-prev-operar-61-dos-voos-programados-durante-a-greve" rel="noopener">DN/Lusa</a>). It has not published the list of flights or said which routes to and from Spain are affected: check your booking and easyJet's messages. The strike is in our <a href="/en/flight-strikes-spain-europe/">strike calendar</a>.</li>
<li><strong>The 14-day cut-off has passed:</strong> if easyJet tells you from 21 December onwards, that is less than 14 days before any of the five strike days. You're usually owed compensation, unless it offers you a new flight within the time limits set by Regulation 261/2004.</li>
<li><strong>What to do now:</strong> don't cancel your ticket yourself. Wait for easyJet to contact you, and keep the notice with its date.</li></ul>
<h2>The 19–23 December strike: called off</h2>
<p>SNPVAC called it off on 18 November, after a meeting at Portugal's DGERT where easyJet presented a proposal for talks (<a href="https://www.rtp.pt/noticias/economia/greve-dos-tripulantes-de-cabine-da-easyjet-prevista-para-dezembro-desconvocada_n1780005" rel="noopener">RTP</a>). If your flight is still cancelled or delayed on those dates, your rights are as explained below.</p>
<h2>What had been called for 19–23 December</h2>
<ul><li><strong>Dates:</strong> 19 to 23 December 2026 inclusive.</li>
<li><strong>Who:</strong> easyJet cabin crew based in <strong>Lisbon, Porto and Faro</strong>, called by SNPVAC.</li>
<li><strong>Minimum services:</strong> set by the Portuguese government (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-51-25-09-easyjet_snpvac-greve-de-3-a-6-de-outubro-e-de-19-a-23-dezembro" rel="noopener">DGERT order</a>), with extra protection for Christmas travel and for Madeira. The order doesn't publish a list of protected flights.</li>
<li><strong>Precedent:</strong> during the 2–6 October strike, the union said 370 flights were cancelled, most of them before the strike started (<a href="https://www.rtp.pt/noticias/economia/greve-dos-tripulantes-da-easyjet-originou-o-cancelamento-de-370-voos-diz-sindicato_n1769960" rel="noopener">RTP</a>). easyJet said it cancelled early to give passengers more certainty.</li></ul>
<p>A strike like this mainly affects flights crewed from the Portuguese bases, so flights leaving from or returning to Lisbon, Porto or Faro. easyJet flights crewed from other bases, such as the UK or Spain, are not part of this strike, but check your booking.</p>
<h2>If your flight is cancelled: you always get this</h2>
<ul><li><strong>A refund within 7 days or a new flight</strong>, your choice (Art. 8 of EU261).</li>
<li><strong>Care while you wait:</strong> meals, drinks and, if you're stuck overnight, a hotel and transfers (Art. 9). Keep your receipts if the airline doesn't provide it.</li></ul>
<h2>€250–600 compensation: usually yes here</h2>
<p>The EU Court of Justice ruled that a strike by the airline's own staff is <strong>not an extraordinary circumstance</strong> (case C-28/20, Airhelp v SAS). So if your flight is cancelled with less than 14 days' notice, or you arrive more than 3 hours late because of the strike, you're usually owed:</p>
<ul><li><strong>€250</strong> up to 1,500 km.</li>
<li><strong>€400</strong> from 1,500 to 3,500 km, or any longer flight within the EU.</li>
<li><strong>€600</strong> beyond 3,500 km outside the EU.</li></ul>
<h2>The key date: 14 days before your flight</h2>
<p>If easyJet tells you about the cancellation 14 days or more before departure, there's no fixed compensation (you still get a refund or new flight):</p>
<ul><li>Flight on <strong>19 December</strong>: notice on or before 5 December means no compensation.</li>
<li>Flight on <strong>23 December</strong>: notice on or before 9 December means no compensation.</li>
<li>Flight on <strong>30 December</strong>: notice on or before 16 December means no compensation.</li>
<li>Flight on <strong>3 January</strong>: notice on or before 20 December means no compensation.</li></ul>
<p>Keep the cancellation email or text with its date: it decides whether you get paid.</p>
<h2>What to do if you're flying easyJet on those days</h2>
<ol><li>Check the easyJet app and your emails in the weeks before.</li>
<li>If you're cancelled, screenshot the notice and note the date you were told.</li>
<li>Choose a refund or new flight and keep every receipt.</li>
<li><a href="/en/">Work out what you're owed for free</a> using your route's distance, and generate a claim letter to send yourself.</li>
<li>Claim through easyJet's form (see <a href="/en/easyjet-delay-compensation/">how to claim from easyJet</a>). If it refuses or doesn't reply, go to the body in the country you flew from: ANAC in Portugal, AESA in Spain, or the airline's ADR scheme or the CAA for flights from the UK.</li></ol>
<p>More detail: <a href="/en/flight-cancelled-what-to-do/">flight cancelled, what to do</a>.</p>""",
            "faq": [
                ("Is the easyJet Portugal strike on 19–23 December still going ahead?", "No. SNPVAC called it off on 18 November 2026 to resume talks with easyJet. Then, on 11 December, it announced another strike from 30 December to 3 January."),
                ("Is there an easyJet strike in Portugal at New Year?", "Yes, one has been called. The SNPVAC union said on 11 December that cabin crew will strike for five days, from 30 December to 3 January. The Portuguese government set minimum services on 21 December. On 29 December easyJet told the Lusa news agency it has cancelled 280 flights and expects to operate about 61% of its schedule."),
                ("Will I get compensation if easyJet cancels my flight because of the strike?", "Usually yes, if you're told less than 14 days before: an airline's own staff strike is not extraordinary (CJEU, C-28/20). It's €250, €400 or €600 depending on distance, on top of a refund or new flight."),
                ("What if I'm told more than 14 days before?", "Then there's no fixed compensation, but you can still choose a full refund or a new flight. For a 30 December flight, the cut-off is 16 December."),
            ],
        },
    },
    {
        "paths": {"es": "/huelga-vueling/", "en": "/en/vueling-strike/"},
        "es": {
            "title": "Huelga Vueling 2026: ¿hay huelga convocada? Tus derechos",
            "desc": "¿Hay huelga de Vueling en 2026? Estado a 3 de noviembre según Transportes, cómo afecta la huelga general del 11N y qué te corresponde si cancelan tu vuelo.",
            "h1": "¿Hay huelga de Vueling en 2026?",
            "lead": "A 3 de noviembre de 2026 no hay ninguna huelga de la plantilla de Vueling (pilotos ni tripulantes de cabina) con servicios mínimos publicados por el Ministerio de Transportes. Pero hay otras huelgas que sí pueden afectar a tu vuelo de Vueling.",
            "body": """<h2>Lo que se sabe (actualizado el 3 de noviembre)</h2>
<ul><li><strong>Huelga de la plantilla de Vueling:</strong> no figura ninguna en las <a href="https://www.transportes.gob.es/aviacion-civil/informacion-util-al-pasajero/huelga-servicios-minimos" rel="noopener">resoluciones de servicios mínimos del Ministerio de Transportes</a>, que es donde se publican todas las huelgas del sector aéreo en España. Si se convoca, la añadiremos al <a href="/huelgas-vuelos-espana/">calendario de huelgas</a>.</li>
<li><strong>Huelga general del 11 de noviembre:</strong> ya pasó. Si tu vuelo de Vueling se canceló o se retrasó ese día, mira <a href="/huelga-general-11-noviembre-vuelos/">qué puedes hacer ahora</a>.</li>
<li><strong>Otras huelgas en aeropuertos hasta el 30 de noviembre:</strong> el handling de Groundforce en El Prat (CGT) y el control de torre de SAERCO (USCA y CCOO) tienen huelgas indefinidas con servicios mínimos. Afectan a las aerolíneas y aeropuertos que trabajan con esas empresas; pregunta a Vueling si tu vuelo puede verse afectado.</li></ul>
<p>Un precedente: entre noviembre de 2022 y enero de 2023, los tripulantes de cabina de Vueling (sindicato Stavla) convocaron huelga los viernes, domingos, lunes y festivos.</p>
<h2>Si Vueling cancela tu vuelo: siempre tienes estos derechos</h2>
<ul><li><strong>Reembolso en 7 días o vuelo alternativo</strong>, a tu elección (art. 8 del Reglamento 261/2004).</li>
<li><strong>Asistencia mientras esperas:</strong> comida, bebida y, si hay que pasar la noche, hotel y traslado (art. 9). Si no te lo dan, guarda los tickets y reclámalos.</li></ul>
<h2>¿Y la compensación de 250–600 €?</h2>
<ul><li><strong>Huelga de pilotos o tripulantes de Vueling:</strong> normalmente sí, si te avisan con menos de 14 días. El Tribunal de Justicia de la UE dice que la huelga de la propia plantilla no es una circunstancia extraordinaria (asunto C-28/20).</li>
<li><strong>Huelga de controladores o de empresas ajenas a Vueling:</strong> normalmente no, porque se considera circunstancia extraordinaria.</li>
<li><strong>Huelga general:</strong> no hay una sentencia específica. Depende de qué personal paró y por qué se canceló tu vuelo. Pide el motivo por escrito.</li>
<li><strong>Retraso de más de 3 horas</strong> por una huelga de la propia plantilla: mismos importes que una cancelación.</li></ul>
<h2>Qué hacer</h2>
<ol><li>Revisa la app y el correo de Vueling los días previos al vuelo.</li>
<li>Si te cancelan, haz captura del aviso, anota la fecha y pide el motivo por escrito.</li>
<li><a href="/">Comprueba gratis si te corresponde compensación</a> y genera la carta para reclamar tú mismo (mira también <a href="/compensacion-retraso-vueling/">cómo reclamar a Vueling</a>).</li>
<li>Si Vueling no responde en un mes o lo rechaza, reclama gratis en <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">AESA</a>.</li></ol>""",
            "faq": [
                ("¿Hay huelga de Vueling en noviembre o diciembre de 2026?", "A 3 de noviembre de 2026 no hay ninguna huelga de la plantilla de Vueling con servicios mínimos publicados por el Ministerio de Transportes. Sí hay una huelga general en toda España el 11 de noviembre y otras huelgas en aeropuertos hasta el 30 de noviembre."),
                ("¿Me paga Vueling si cancela mi vuelo por la huelga general del 11N?", "Depende de cuándo te avisaron y de qué personal paró. El reembolso o vuelo alternativo y la asistencia te corresponden siempre. La compensación de 250–600 € depende del motivo concreto de la cancelación."),
                ("¿Y si hacen huelga los tripulantes o pilotos de Vueling?", "Entonces normalmente sí te corresponde compensación si te avisan con menos de 14 días: la huelga de la propia plantilla no es circunstancia extraordinaria (TJUE, C-28/20)."),
            ],
        },
        "en": {
            "title": "Vueling strike 2026: is one called? Your rights",
            "desc": "Is there a Vueling strike in 2026? Status on 3 November from Spain's Ministry of Transport, how the 11 November general strike affects flights, and what you're owed.",
            "h1": "Is there a Vueling strike in 2026?",
            "lead": "As of 3 November 2026, there is no strike by Vueling's own staff (pilots or cabin crew) with minimum services published by Spain's Ministry of Transport. But other strikes can still affect your Vueling flight.",
            "body": """<h2>What we know (updated 3 November)</h2>
<ul><li><strong>Strike by Vueling staff:</strong> none appears in the <a href="https://www.transportes.gob.es/aviacion-civil/informacion-util-al-pasajero/huelga-servicios-minimos" rel="noopener">Ministry of Transport's minimum services orders</a>, where every aviation strike in Spain is published. If one is called, we'll add it to our <a href="/en/flight-strikes-spain-europe/">strike calendar</a>.</li>
<li><strong>General strike on 11 November:</strong> it's over. If your Vueling flight was cancelled or delayed that day, see <a href="/en/spain-general-strike-11-november-flights/">what you can do now</a>.</li>
<li><strong>Other airport strikes until 30 November:</strong> Groundforce ground handling at Barcelona El Prat (CGT) and SAERCO control tower staff (USCA and CCOO) have open-ended strikes with minimum services. They affect the airlines and airports that use those companies; ask Vueling whether your flight could be affected.</li></ul>
<p>A precedent: between November 2022 and January 2023, Vueling cabin crew (Stavla union) went on strike on Fridays, Sundays, Mondays and public holidays.</p>
<h2>If Vueling cancels your flight: you always get this</h2>
<ul><li><strong>A refund within 7 days or a new flight</strong>, your choice (Art. 8 of EU261).</li>
<li><strong>Care while you wait:</strong> meals, drinks and, if you're stuck overnight, a hotel and transfers (Art. 9). Keep your receipts if the airline doesn't provide it.</li></ul>
<h2>What about €250–600 compensation?</h2>
<ul><li><strong>Vueling pilots or cabin crew on strike:</strong> usually yes, with less than 14 days' notice. The EU Court of Justice says an airline's own staff strike is not an extraordinary circumstance (case C-28/20).</li>
<li><strong>Air traffic control or outside companies on strike:</strong> usually no, as it's treated as extraordinary.</li>
<li><strong>General strike:</strong> there's no specific ruling. It depends on which staff stopped work and why your flight was cancelled. Ask for the reason in writing.</li>
<li><strong>Delays over 3 hours</strong> caused by the airline's own staff striking: the same amounts as a cancellation.</li></ul>
<h2>What to do</h2>
<ol><li>Check the Vueling app and your emails in the days before you fly.</li>
<li>If you're cancelled, screenshot the notice, note the date and ask for the reason in writing.</li>
<li><a href="/en/">Check for free whether compensation applies</a> and generate a claim letter to send yourself (see also <a href="/en/vueling-delay-compensation/">how to claim from Vueling</a>).</li>
<li>If Vueling refuses or doesn't reply, escalate for free to AESA for flights from Spain, or to the airline's ADR scheme or the CAA for flights from the UK.</li></ol>""",
            "faq": [
                ("Is there a Vueling strike in November or December 2026?", "As of 3 November 2026, there is no strike by Vueling's own staff with minimum services published by Spain's Ministry of Transport. There is a nationwide general strike on 11 November and other airport strikes until 30 November."),
                ("Will Vueling compensate me if my flight is cancelled by the 11 November general strike?", "It depends on when you were told and which staff stopped work. A refund or new flight and care while you wait always apply. €250–600 compensation depends on the actual reason for the cancellation."),
                ("What if Vueling's cabin crew or pilots strike?", "Then you're usually owed compensation if you're told less than 14 days before: an airline's own staff strike is not extraordinary (CJEU, C-28/20)."),
            ],
        },
    },
]


MIN = "https://www.transportes.gob.es/aviacion-civil/informacion-util-al-pasajero/huelga-servicios-minimos"
AESA = "https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa"
def es_page(air, slug_comp, status_extra, precedent, faq_extra):
    return {
        "title": f"Huelga {air} 2026: ¿hay huelga convocada? Tus derechos",
        "desc": f"¿Hay huelga de {air} en 2026? Estado a 12 de noviembre, otras huelgas que pueden afectar a tu vuelo y qué te corresponde si {air} lo cancela.",
        "h1": f"¿Hay huelga de {air} en 2026?",
        "lead": f"A 12 de noviembre de 2026 no consta ninguna huelga convocada de la plantilla de {air} en España (pilotos, tripulantes de cabina o personal de tierra). Pero hay otras huelgas en aeropuertos que sí pueden afectar a tu vuelo.",
        "body": f"""<h2>Lo que se sabe (actualizado el 12 de noviembre)</h2>
<ul><li><strong>Huelga de la plantilla de {air}:</strong> no consta ninguna convocada. Todas las huelgas del sector aéreo en España llevan servicios mínimos que publica el <a href="{MIN}" rel="noopener">Ministerio de Transportes</a>; si se convoca una, la añadiremos al <a href="/huelgas-vuelos-espana/">calendario de huelgas</a>.</li>
<li><strong>Otras huelgas en aeropuertos (a 15 de diciembre):</strong> controladores de torre de SAERCO (Lanzarote, Fuerteventura, La Palma, Sevilla, Jerez, Vigo, A Coruña y Madrid-Cuatro Vientos) y sistema de equipajes de Barajas, con servicios mínimos hasta el 31 de enero de 2027. Pueden afectar a vuelos de {air} en esos aeropuertos.</li>{status_extra}</ul>
<p>{precedent}</p>
<h2>Si {air} cancela tu vuelo: siempre tienes estos derechos</h2>
<ul><li><strong>Reembolso en 7 días o vuelo alternativo</strong>, a tu elección (art. 8 del Reglamento 261/2004). No aceptes un bono si prefieres el dinero.</li>
<li><strong>Asistencia mientras esperas:</strong> comida, bebida y, si hay que pasar la noche, hotel y traslado (art. 9). Si no te lo dan, guarda los tiques y reclámalos.</li></ul>
<h2>¿Y la compensación de 250–600 €?</h2>
<ul><li><strong>Huelga de pilotos, tripulantes o personal propio de {air}:</strong> normalmente sí, si te avisan con menos de 14 días. El Tribunal de Justicia de la UE dice que la huelga de la propia plantilla no es una circunstancia extraordinaria (asunto C-28/20).</li>
<li><strong>Huelga de controladores aéreos o de empresas ajenas a {air}:</strong> normalmente no, porque se considera circunstancia extraordinaria.</li>
<li><strong>Retraso de más de 3 horas</strong> por una huelga de la propia plantilla: los mismos importes que una cancelación.</li></ul>
<h2>Qué hacer</h2>
<ol><li>Revisa la app y el correo de {air} los días previos al vuelo.</li>
<li>Si te cancelan, haz captura del aviso, anota la fecha y pide el motivo por escrito.</li>
<li><a href="/">Comprueba gratis si te corresponde compensación</a> y genera la carta para reclamar tú mismo (mira también <a href="/{slug_comp}/">cómo reclamar a {air}</a>).</li>
<li>Si {air} no responde en un mes o lo rechaza, reclama gratis en <a href="{AESA}" rel="noopener">AESA</a>.</li></ol>""",
        "faq": [
            (f"¿Hay huelga de {air} en noviembre o diciembre de 2026?", f"A 12 de noviembre de 2026 no consta ninguna huelga convocada de la plantilla de {air} en España. Sí hay huelgas en aeropuertos (controladores de torre de SAERCO y equipajes en Barajas, prorrogadas hasta el 31 de enero de 2027) que pueden afectar a algunos vuelos."),
            (f"¿Me paga {air} si cancela mi vuelo por una huelga?", f"Siempre tienes derecho al reembolso u otro vuelo y a la asistencia. La compensación de 250–600 € normalmente te corresponde si la huelga es de la propia plantilla de {air} y te avisan con menos de 14 días; si es de controladores o de empresas ajenas, normalmente no."),
        ] + faq_extra,
    }
def en_page(air, slug_comp, status_extra, precedent, faq_extra):
    return {
        "title": f"{air} strike 2026: is one called? Your rights",
        "desc": f"Is there a {air} strike in 2026? Status on 12 November, other strikes that can affect your flight, and what you're owed if {air} cancels it.",
        "h1": f"Is there a {air} strike in 2026?",
        "lead": f"As of 12 November 2026, no strike has been called by {air}'s own staff in Spain (pilots, cabin crew or ground staff). But other airport strikes can still affect your flight.",
        "body": f"""<h2>What we know (updated 12 November)</h2>
<ul><li><strong>Strike by {air} staff:</strong> none has been called. Every aviation strike in Spain gets minimum services published by the <a href="{MIN}" rel="noopener">Ministry of Transport</a>; if one is called, we'll add it to our <a href="/en/flight-strikes-spain-europe/">strike calendar</a>.</li>
<li><strong>Other airport strikes (as of 15 December):</strong> SAERCO control tower staff (Lanzarote, Fuerteventura, La Palma, Seville, Jerez, Vigo, A Coruña and Madrid-Cuatro Vientos) and the Madrid-Barajas baggage system, with minimum services until 31 January 2027. They can affect {air} flights at those airports.</li>{status_extra}</ul>
<p>{precedent}</p>
<h2>If {air} cancels your flight: you always get this</h2>
<ul><li><strong>A refund within 7 days or a new flight</strong>, your choice (Art. 8 of EU261). Don't accept a voucher if you'd rather have the money.</li>
<li><strong>Care while you wait:</strong> meals, drinks and, if you're stuck overnight, a hotel and transfers (Art. 9). Keep your receipts if the airline doesn't provide it.</li></ul>
<h2>What about €250–600 compensation?</h2>
<ul><li><strong>{air}'s own pilots, cabin crew or staff on strike:</strong> usually yes, with less than 14 days' notice. The EU Court of Justice says an airline's own staff strike is not an extraordinary circumstance (case C-28/20).</li>
<li><strong>Air traffic control or outside companies on strike:</strong> usually no, as it's treated as extraordinary.</li>
<li><strong>Delays over 3 hours</strong> caused by the airline's own staff striking: the same amounts as a cancellation.</li></ul>
<h2>What to do</h2>
<ol><li>Check the {air} app and your emails in the days before you fly.</li>
<li>If you're cancelled, screenshot the notice, note the date and ask for the reason in writing.</li>
<li><a href="/en/">Check for free whether compensation applies</a> and generate a claim letter to send yourself (see also <a href="/en/{slug_comp}/">how to claim from {air}</a>).</li>
<li>If {air} refuses or doesn't reply, escalate for free to AESA for flights from Spain, or to the airline's ADR scheme or the CAA for flights from the UK.</li></ol>""",
        "faq": [
            (f"Is there a {air} strike in November or December 2026?", f"As of 12 November 2026, no strike has been called by {air}'s own staff in Spain. There are airport strikes (SAERCO control towers and the Barajas baggage system, extended to 31 January 2027) that can affect some flights."),
            (f"Will {air} compensate me if a strike cancels my flight?", f"A refund or new flight and care while you wait always apply. €250–600 compensation is usually owed if {air}'s own staff are on strike and you're told less than 14 days before; for air traffic control or outside companies, usually not."),
        ] + faq_extra,
    }
RYAN_ES_PT = '\n<li><strong>Portugal, 27 y 28 de diciembre:</strong> el sindicato SITAVA ha convocado una huelga de 48 horas del personal de tierra (handling) de Ryanair y Groundlink en Portugal (<a href="https://www.sitava.pt/press_page/20/ryanair" rel="noopener">comunicado del SITAVA del 11 de diciembre</a>). Puede afectar a vuelos de Ryanair con salida o llegada en aeropuertos portugueses. El Gobierno portugués ha fijado servicios mínimos (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-83-24-12-sitava_ryanair-e-groundlink-greve-27-e-28-de-dezembro-de-2026" rel="noopener">despacho n.º 83 de la DGERT</a>, 24 de diciembre) de 86 vuelos (43 rotaciones) en Lisboa, Oporto, Faro y Funchal, <a href="https://eco.sapo.pt/2026/12/24/ryanair-e-easyjet-obrigadas-a-fazer-204-voos-na-greve-sindicato-considera-despacho-vergonhoso/" rel="noopener">según el sindicato</a> (24 de diciembre). También ha convocado una huelga de horas extra del 25 de diciembre al 31 de enero de 2027, <a href="https://observador.pt/2026/12/11/trabalhadores-do-handling-da-ryanair-em-greve-nos-dias-27-e-28-de-dezembro/" rel="noopener">según la agencia Lusa</a>. Las dos están en nuestro <a href="/huelgas-vuelos-espana/">calendario de huelgas</a>.</li>'
RYAN_EN_PT = '\n<li><strong>Portugal, 27 and 28 December:</strong> the SITAVA union has called a 48-hour strike by Ryanair and Groundlink ground handling staff in Portugal (<a href="https://www.sitava.pt/press_page/20/ryanair" rel="noopener">SITAVA communiqué of 11 December</a>). It may affect Ryanair flights to and from Portuguese airports. The Portuguese government has set minimum services (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-83-24-12-sitava_ryanair-e-groundlink-greve-27-e-28-de-dezembro-de-2026" rel="noopener">DGERT order no. 83</a>, 24 December) of 86 flights (43 rotations) at Lisbon, Porto, Faro and Funchal, <a href="https://eco.sapo.pt/2026/12/24/ryanair-e-easyjet-obrigadas-a-fazer-204-voos-na-greve-sindicato-considera-despacho-vergonhoso/" rel="noopener">according to the union</a> (24 December). It has also called an overtime strike from 25 December to 31 January 2027, <a href="https://observador.pt/2026/12/11/trabalhadores-do-handling-da-ryanair-em-greve-nos-dias-27-e-28-de-dezembro/" rel="noopener">according to the Lusa news agency</a>. Both are in our <a href="/en/flight-strikes-spain-europe/">strike calendar</a>.</li>'
RYAN_ES_PREC = "Precedentes: en 2022, los tripulantes de cabina de Ryanair en España (sindicatos USO y SITCPLA) hicieron huelga varios días a la semana entre junio y diciembre; y en agosto de 2025, UGT convocó huelga del personal de handling de Ryanair (Azul Handling) en sus bases españolas."
RYAN_EN_PREC = "Precedents: in 2022, Ryanair cabin crew in Spain (USO and SITCPLA unions) struck several days a week between June and December; and in August 2025, UGT called a strike by Ryanair's ground handling staff (Azul Handling) at its Spanish bases."
IB_ES_PREC = "Precedente: del 5 al 8 de enero de 2024, el personal de tierra (handling) de Iberia hizo huelga y la aerolínea canceló 444 vuelos, con más de 45.600 viajeros afectados."
IB_EN_PREC = "Precedent: from 5 to 8 January 2024, Iberia's ground handling staff went on strike and the airline cancelled 444 flights, affecting more than 45,600 passengers."
RYAN_ES_FAQ = [("¿La huelga del handling de Ryanair (Azul Handling) da derecho a compensación?", "No hay una sentencia específica. Azul Handling es una filial de Ryanair, así que conviene pedir por escrito el motivo de la cancelación y comprobar tu caso. El reembolso u otro vuelo y la asistencia te corresponden siempre.")]
RYAN_EN_FAQ = [("Does a strike by Ryanair's ground handling (Azul Handling) mean compensation?", "There is no specific ruling. Azul Handling is a Ryanair subsidiary, so ask for the reason for the cancellation in writing and check your case. A refund or new flight and care while you wait always apply.")]
IB_ES_FAQ = [("¿Afecta a Iberia Express o Air Nostrum?", "Son aerolíneas distintas, cada una con su plantilla. Una huelga de Iberia no afecta automáticamente a Iberia Express ni a Air Nostrum (que opera vuelos de Iberia Regional); mira quién opera tu vuelo en la tarjeta de embarque.")]
IB_EN_FAQ = [("Does it affect Iberia Express or Air Nostrum?", "They are separate airlines with their own staff. An Iberia strike doesn't automatically affect Iberia Express or Air Nostrum (which operates Iberia Regional flights); check who operates your flight on your boarding pass.")]
NEW = [
 {"paths": {"es": "/huelga-ryanair/", "en": "/en/ryanair-strike/"},
  "es": es_page("Ryanair","compensacion-retraso-ryanair",RYAN_ES_PT,RYAN_ES_PREC,RYAN_ES_FAQ),
  "en": en_page("Ryanair","ryanair-delay-compensation",RYAN_EN_PT,RYAN_EN_PREC,RYAN_EN_FAQ)},
 {"paths": {"es": "/huelga-iberia/", "en": "/en/iberia-strike/"},
  "es": es_page("Iberia","compensacion-retraso-iberia","",IB_ES_PREC,IB_ES_FAQ),
  "en": en_page("Iberia","iberia-delay-compensation","",IB_EN_PREC,IB_EN_FAQ)},
]

AESA_URL_G = "https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa"
EVERGREEN = [
 {"paths": {"es": "/retraso-vuelo-reclamar/", "en": "/en/flight-delay-compensation-how-to-claim/"},
  "es": {
   "title": "Retraso de vuelo: cuánto te pagan y cómo reclamar (2026)",
   "desc": "Si tu vuelo llega con 3 horas o más de retraso te corresponden 250, 400 o 600 €. Cuándo pagan, cuándo no, qué asistencia te deben y cómo reclamar gratis.",
   "h1": "Retraso de vuelo: cuánto te pagan y cómo reclamarlo",
   "lead": "Si tu vuelo llega a destino con 3 horas o más de retraso, normalmente te corresponde la misma compensación que si te lo cancelaran: 250, 400 o 600 € por pasajero, además de asistencia durante la espera. Aquí tienes cuándo se paga, cuándo no y cómo reclamarlo tú mismo.",
   "body": f"""<h2>Cuánto te corresponde</h2>
<ul><li><strong>250 €</strong> en vuelos de hasta 1.500 km.</li>
<li><strong>400 €</strong> entre 1.500 y 3.500 km, y en todos los vuelos dentro de la UE de más de 1.500 km.</li>
<li><strong>600 €</strong> en vuelos de más de 3.500 km. Si el retraso es de 3 a 4 horas en esos vuelos largos, la aerolínea puede pagar la mitad (300 €).</li></ul>
<p>Es una cantidad fija por persona, menores con billete incluidos, y no depende de lo que pagaste por el billete. <a href="/">Calcula tu caso con la distancia real de tu ruta</a>.</p>
<h2>Las tres condiciones</h2>
<ol><li><strong>El retraso se mide al llegar.</strong> Cuentan las horas de retraso en el destino final, y la hora de llegada es cuando se abre al menos una puerta del avión, no cuando aterriza (Tribunal de Justicia de la UE, asunto C-452/13).</li>
<li><strong>3 horas o más.</strong> El reglamento 261/2004 no habla de compensación por retraso, pero el Tribunal de Justicia la reconoció a partir de 3 horas (asuntos Sturgeon, C-402/07, y Nelson, C-581/10).</li>
<li><strong>El vuelo está cubierto:</strong> sale de un aeropuerto de la UE (con cualquier aerolínea), o llega a la UE con una aerolínea europea. Para vuelos que salen del Reino Unido se aplica una norma equivalente (UK261) con 220, 350 y 520 £.</li></ol>
<h2>Cuándo no te pagan</h2>
<p>La aerolínea queda libre si demuestra una <a href="/circunstancias-extraordinarias-vuelo/">circunstancia extraordinaria</a> que no pudo evitar: meteorología que impide volar, huelga de controladores o de personal ajeno a la aerolínea, decisiones de control aéreo o el choque con un ave (C-315/15). Un fallo técnico normal del avión <strong>no</strong> lo es (C-549/07), ni la huelga de la propia plantilla (C-28/20). Si te dicen «motivos operativos», pide el motivo exacto por escrito.</p>
<h2>Asistencia mientras esperas</h2>
<p>Aunque no haya compensación, si el retraso en la salida es de 2 horas o más (vuelos de hasta 1.500 km), 3 horas o más (hasta 3.500 km) o 4 horas o más (resto), la aerolínea tiene que darte comida y bebida, dos llamadas o correos y, si hay que dormir allí, hotel y traslado (art. 9). Si el retraso llega a 5 horas, puedes renunciar a volar y pedir el reembolso del billete.</p>
<h2>Cómo reclamar paso a paso</h2>
<ol><li><strong>Guarda las pruebas:</strong> tarjeta de embarque, captura del retraso en la app o en la pantalla del aeropuerto y los tiques de lo que hayas pagado.</li>
<li><strong>Reclama a la aerolínea por escrito</strong>, en su formulario de compensación (no en el de reembolso). Indica número de vuelo, fecha, horas de retraso e importe. Puedes <a href="/">generar la carta gratis</a>.</li>
<li><strong>Si no contestan en un mes o lo rechazan</strong>, reclama gratis en <a href="{AESA_URL_G}" rel="noopener">AESA</a> si el vuelo salía de España o era de una aerolínea española.</li>
<li><strong>Último paso:</strong> la vía judicial. En España, para reclamaciones de hasta 2.000 € no hace falta abogado ni procurador.</li></ol>
<p>Plazo: en España se suelen aplicar <strong>5 años</strong> desde el vuelo; en el Reino Unido, 6 años. Cuanto antes reclames, más fácil es probarlo.</p>
<h2>¿Reclamar tú o con una empresa?</h2>
<p>Reclamar tú es gratis y suele bastar con la carta y, si hace falta, AESA. Las empresas de reclamación se quedan normalmente entre el 25 % y el 50 % de lo que cobran. <a href="/comparativa-empresas-reclamacion-vuelos/">Compara las opciones</a>.</p>""",
   "faq": [
    ("¿Cuántas horas de retraso hacen falta para cobrar?", "3 horas o más de retraso en la llegada al destino final. Con menos de 3 horas no hay compensación, aunque sí puede haber derecho a asistencia (comida, bebida y hotel) según la distancia."),
    ("¿El retraso se cuenta desde la salida o la llegada?", "Desde la llegada. Y la hora de llegada es cuando se abre al menos una puerta del avión, no cuando aterriza (Tribunal de Justicia de la UE, asunto C-452/13)."),
    ("¿Me pagan si el retraso fue por una avería?", "Normalmente sí. Un problema técnico surgido durante el funcionamiento normal del avión no es una circunstancia extraordinaria (asunto C-549/07)."),
    ("¿Cuánto tiempo tengo para reclamar un retraso?", "En España se suelen aplicar 5 años desde la fecha del vuelo, y en el Reino Unido 6 años. Conviene reclamar cuanto antes."),
   ]},
  "en": {
   "title": "Flight delay compensation: how much and how to claim (2026)",
   "desc": "Flight 3+ hours late? You're usually owed €250, €400 or €600. When airlines pay, when they don't, the care you're owed and how to claim free.",
   "h1": "Flight delayed? How much you're owed and how to claim",
   "lead": "If your flight reaches its final destination 3 hours or more late, you're usually owed the same compensation as for a cancellation: €250, €400 or €600 per passenger, plus care while you wait. Here's when it's paid, when it isn't, and how to claim it yourself.",
   "body": f"""<h2>How much you're owed</h2>
<ul><li><strong>€250</strong> for flights up to 1,500 km.</li>
<li><strong>€400</strong> for 1,500–3,500 km, and for all intra-EU flights over 1,500 km.</li>
<li><strong>€600</strong> for flights over 3,500 km. If those long flights are 3 to 4 hours late, the airline can pay half (€300).</li></ul>
<p>It's a fixed amount per passenger, including children with a ticket, and doesn't depend on your fare. <a href="/en/">Work out your case using the real distance of your route</a>.</p>
<h2>The three conditions</h2>
<ol><li><strong>Delay is measured on arrival.</strong> What counts is the delay at your final destination, and arrival time is when at least one aircraft door opens, not touchdown (EU Court of Justice, case C-452/13).</li>
<li><strong>3 hours or more.</strong> Regulation 261/2004 doesn't mention compensation for delays, but the EU Court of Justice recognised it from 3 hours (Sturgeon, C-402/07, and Nelson, C-581/10).</li>
<li><strong>The flight is covered:</strong> it departs from an EU airport (any airline), or lands in the EU on an EU airline. Flights from the UK are covered by an equivalent rule (UK261) with £220, £350 and £520.</li></ol>
<h2>When you won't be paid</h2>
<p>The airline is off the hook if it proves an <a href="/en/extraordinary-circumstances-flight-delay/">extraordinary circumstance</a> it couldn't avoid: weather that makes flying unsafe, air traffic control or outside staff strikes, air traffic decisions or a bird strike (C-315/15). An ordinary technical fault is <strong>not</strong> one (C-549/07), nor is a strike by the airline's own staff (C-28/20). If they just say "operational reasons", ask for the exact reason in writing.</p>
<h2>Care while you wait</h2>
<p>Even without compensation, if departure is delayed 2 hours or more (flights up to 1,500 km), 3 hours or more (up to 3,500 km) or 4 hours or more (others), the airline must give you meals and drinks, two calls or emails and, if you're stuck overnight, a hotel and transfers (Art. 9). If the delay reaches 5 hours, you can choose not to fly and get a refund.</p>
<h2>How to claim, step by step</h2>
<ol><li><strong>Keep the evidence:</strong> boarding pass, a screenshot of the delay in the app or on the airport screens, and receipts for anything you paid.</li>
<li><strong>Claim from the airline in writing</strong>, using its compensation form (not the refund form). Include flight number, date, hours of delay and amount. You can <a href="/en/">generate the letter for free</a>.</li>
<li><strong>If they don't reply within a month or refuse</strong>, escalate for free: AESA for flights from Spain or on Spanish airlines; the CAA or an approved ADR scheme for UK flights.</li>
<li><strong>Last resort:</strong> court. In Spain, claims up to €2,000 don't need a lawyer.</li></ol>
<p>Time limit: in Spain, usually <strong>5 years</strong> from the flight; in the UK, 6 years. The sooner you claim, the easier it is to prove.</p>
<h2>Claim yourself or use a company?</h2>
<p>Claiming yourself is free and the letter, plus a regulator complaint if needed, is often enough. Claim companies usually keep 25% to 50% of what they recover. <a href="/en/flight-compensation-companies-compared/">Compare the options</a>.</p>""",
   "faq": [
    ("How many hours of delay do I need to be paid?", "3 hours or more on arrival at your final destination. Under 3 hours there's no compensation, though you may still be owed care (meals, drinks and a hotel) depending on distance."),
    ("Is the delay counted from departure or arrival?", "From arrival. And arrival time is when at least one aircraft door opens, not touchdown (EU Court of Justice, case C-452/13)."),
    ("Do I get paid if the delay was caused by a technical fault?", "Usually yes. A technical problem arising from the normal operation of the aircraft is not an extraordinary circumstance (case C-549/07)."),
    ("How long do I have to claim?", "Usually 5 years from the flight date in Spain and 6 years in the UK. It's best to claim as soon as possible."),
   ]}},
 {"paths": {"es": "/conexion-perdida-vuelo/", "en": "/en/missed-connecting-flight-compensation/"},
  "es": {
   "title": "Conexión perdida por retraso: compensación y qué hacer",
   "desc": "Si pierdes la conexión por un retraso y llegas 3 h tarde al destino final, pueden corresponderte 250–600 €. Cuándo cuenta y cómo reclamar.",
   "h1": "Conexión perdida: qué te corresponde si llegas tarde por un retraso",
   "lead": "Si el primer vuelo se retrasa, pierdes la conexión y llegas a tu destino final con 3 horas o más de retraso, normalmente te corresponde compensación por todo el viaje. La clave es que los vuelos estén en una misma reserva.",
   "body": """<h2>Cuándo te corresponde compensación</h2>
<ul><li><strong>Misma reserva:</strong> los dos vuelos se compraron juntos, con un único código de reserva. Si los compraste por separado, cada vuelo cuenta por su cuenta y la aerolínea del primero no responde de la conexión perdida.</li>
<li><strong>Retraso de 3 horas o más en el destino final</strong>, aunque el primer vuelo solo se retrasara un poco. Lo que cuenta es la llegada final (Tribunal de Justicia de la UE, asunto C-11/11).</li>
<li><strong>Sin circunstancia extraordinaria</strong> en el vuelo que causó el retraso.</li>
<li><strong>El viaje está cubierto:</strong> sale de la UE o llega a la UE con una aerolínea europea. Un viaje con una sola reserva que sale de la UE está cubierto aunque la escala sea fuera de Europa (asunto C-537/17).</li></ul>
<h2>Cuánto</h2>
<p>La distancia se calcula en línea recta entre el aeropuerto de origen y el destino final, sin sumar las escalas (asunto C-559/16): 250 € hasta 1.500 km, 400 € hasta 3.500 km (o más dentro de la UE) y 600 € a partir de ahí. <a href="/">Calcula tu caso</a>.</p>
<h2>Si te dieron tu plaza a otro</h2>
<p>Si la aerolínea, al ver que llegabas tarde, dio tu asiento del segundo vuelo a otro pasajero, eso es una denegación de embarque y también te corresponde compensación (asunto C-321/11). Mira la guía de <a href="/overbooking-compensacion/">overbooking</a>.</p>
<h2>Qué hacer en el aeropuerto</h2>
<ol><li>Ve al mostrador de transferencias de tu aerolínea: con una sola reserva te tienen que reubicar en el siguiente vuelo disponible sin coste.</li>
<li>Pide comida y bebida y, si tienes que dormir allí, hotel y traslado.</li>
<li>Guarda las tarjetas de embarque de todos los vuelos y anota la hora real de llegada al destino final.</li>
<li>Reclama a la aerolínea que operaba el vuelo retrasado y, si no responde en un mes, a <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">AESA</a>.</li></ol>
<h2>Si los vuelos eran de aerolíneas distintas</h2>
<p>Con una sola reserva sigue siendo una sola compensación por pasajero, no una por cada aerolínea. Se reclama a la aerolínea que operaba el vuelo que falló. Si el viaje salió de la UE, el primer vuelo lo operó una aerolínea europea y el segundo, con escala fuera de la UE, lo operaba una aerolínea de fuera de la UE en código compartido (vendido con el número de vuelo de la europea), también puedes reclamar a la aerolínea del primer vuelo aunque el retraso fuera en el segundo (asunto C-502/18).</p>
<h2>Si compraste los vuelos por separado</h2>
<p>Cada reserva es un contrato distinto. La aerolínea del segundo vuelo no tiene que recolocarte ni compensarte, y el billete nuevo corre de tu cuenta, salvo que la agencia o la web donde compraste ofrezca una garantía de conexión. Del primer vuelo solo puedes pedir compensación si él mismo llegó a su destino con 3 horas o más de retraso; en la <a href="/">calculadora</a> elige «Sí, con reservas separadas» e indica la escala y qué vuelo falló.</p>
<h2>Hotel o apartamento perdido en el destino</h2>
<p>El Reglamento 261/2004 no cubre las noches de hotel o apartamento que pierdes en el destino, ni otros gastos causados por el retraso. Puedes reclamarlos como daños a la aerolínea del vuelo retrasado según el Convenio de Montreal (art. 19), con facturas, hasta 6.303 DEG por pasajero (más de 7.000 €). La aerolínea puede descontar la compensación que ya te haya pagado. Con reservas separadas es más difícil de conseguir.</p>
<p>Si lo compraste como viaje combinado (por ejemplo, vuelo y hotel juntos en una agencia), el organizador o la agencia también responde de los servicios que no se prestaron.</p>
<p>Más detalles en la guía de <a href="/retraso-vuelo-reclamar/">cómo reclamar un retraso</a>.</p>""",
   "faq": [
    ("¿Me compensan si compré los vuelos por separado?", "Normalmente no por la conexión perdida: cada vuelo cuenta por separado. Solo podrías reclamar el primer vuelo si él mismo llegó con 3 horas o más de retraso."),
    ("¿Qué distancia se usa para calcular la compensación?", "La línea recta entre el aeropuerto de origen y el destino final, sin sumar las escalas (Tribunal de Justicia de la UE, asunto C-559/16)."),
    ("¿A qué aerolínea reclamo?", "A la que operaba el vuelo que se retrasó y te hizo perder la conexión. No a las dos: es una sola compensación por pasajero."),
    ("¿Me pagan el hotel o apartamento que perdí en el destino?", "El Reglamento 261/2004 no lo cubre, pero puedes reclamarlo como daño a la aerolínea del vuelo retrasado (Convenio de Montreal, art. 19), con facturas, hasta 6.303 DEG por pasajero."),
   ]},
  "en": {
   "title": "Missed connection due to a delay: compensation and what to do",
   "desc": "Missed a connection due to a delay and arrived 3+ hours late? You may be owed €250–600. When it counts, why one booking matters, how to claim.",
   "h1": "Missed connection: what you're owed if a delay makes you late",
   "lead": "If your first flight is delayed, you miss your connection and reach your final destination 3 hours or more late, you're usually owed compensation for the whole journey. The key is that the flights are on one booking.",
   "body": """<h2>When you're owed compensation</h2>
<ul><li><strong>One booking:</strong> both flights were bought together under a single booking reference. If you bought them separately, each flight counts on its own and the first airline isn't responsible for the missed connection.</li>
<li><strong>3 hours or more late at your final destination</strong>, even if the first flight was only slightly late. What counts is the final arrival (EU Court of Justice, case C-11/11).</li>
<li><strong>No extraordinary circumstance</strong> on the flight that caused the delay.</li>
<li><strong>The journey is covered:</strong> it starts in the EU, or lands in the EU on an EU airline. A single-booking journey from the EU is covered even if the connection is outside Europe (case C-537/17).</li></ul>
<h2>How much</h2>
<p>Distance is measured in a straight line between your origin and final destination, without adding the stops (case C-559/16): €250 up to 1,500 km, €400 up to 3,500 km (or more within the EU) and €600 beyond. <a href="/en/">Work out your case</a>.</p>
<h2>If your seat was given away</h2>
<p>If the airline, seeing you'd be late, gave your seat on the second flight to someone else, that's denied boarding and you're owed compensation too (case C-321/11). See the <a href="/en/denied-boarding-overbooking-compensation/">overbooking guide</a>.</p>
<h2>What to do at the airport</h2>
<ol><li>Go to your airline's transfer desk: on one booking they must rebook you on the next available flight at no cost.</li>
<li>Ask for meals and drinks and, if you have to stay overnight, a hotel and transfers.</li>
<li>Keep the boarding passes for every flight and note the actual arrival time at your final destination.</li>
<li>Claim from the airline that operated the delayed flight and, if they don't reply within a month, escalate to the national enforcement body (AESA in Spain, the CAA or an approved ADR scheme in the UK).</li></ol>
<h2>If the flights were on different airlines</h2>
<p>On one booking it's still one compensation per passenger, not one per airline. You claim from the airline that operated the flight that went wrong. If the journey left the EU, a European airline operated the first flight and the second one, connecting outside the EU, was operated by a non-EU airline under a code-share (sold under the European airline's flight number), you can also claim from the first airline even though the delay happened on the second flight (case C-502/18).</p>
<h2>If you bought the flights separately</h2>
<p>Each booking is a separate contract. The second airline doesn't have to rebook or compensate you, and the new ticket is at your own cost, unless the agency or website you booked with offers a connection guarantee. You can only claim for the first flight if it was itself 3 hours or more late at its own destination; in the <a href="/en/">calculator</a> choose «Yes, separate bookings» and enter the connecting airport and which flight went wrong.</p>
<h2>Hotel or apartment lost at your destination</h2>
<p>Regulation 261/2004 doesn't cover hotel or apartment nights you lose at your destination, or other costs caused by the delay. You can claim them as damages from the airline of the delayed flight under the Montreal Convention (Art. 19), with receipts, up to 6,303 SDR per passenger (over €7,000). The airline may deduct any compensation already paid. With separate bookings it's harder to win.</p>
<p>If you bought a package holiday (for example, flight and hotel together from an agency), the organiser or agency is also liable for the services you didn't get.</p>
<p>More in the guide on <a href="/en/flight-delay-compensation-how-to-claim/">how to claim for a delay</a>.</p>""",
   "faq": [
    ("Am I compensated if I bought the flights separately?", "Usually not for the missed connection: each flight counts separately. You could only claim for the first flight if it was itself 3 hours or more late."),
    ("What distance is used to work out compensation?", "The straight line between your origin and final destination, without adding the stops (EU Court of Justice, case C-559/16)."),
    ("Which airline do I claim from?", "The one that operated the flight that was delayed and made you miss your connection. Not both: it's one compensation per passenger."),
    ("Will I get back the hotel or apartment I lost at my destination?", "Regulation 261/2004 doesn't cover it, but you can claim it as damages from the airline of the delayed flight (Montreal Convention, Art. 19), with receipts, up to 6,303 SDR per passenger."),
   ]}},
 {"paths": {"es": "/equipaje-perdido-retrasado/", "en": "/en/lost-delayed-baggage-compensation/"},
  "es": {
   "title": "Equipaje perdido o retrasado: plazos e indemnización",
   "desc": "Maleta perdida, retrasada o rota: el parte en el aeropuerto, los plazos de 7 y 21 días, el límite de indemnización del Convenio de Montreal y cómo reclamar.",
   "h1": "Equipaje perdido, retrasado o dañado: qué hacer y cuánto te pagan",
   "lead": "El equipaje no lo regula el reglamento 261/2004, sino el Convenio de Montreal, y sus plazos son muy cortos. Si tu maleta no aparece, llega tarde o llega rota, esto es lo que tienes que hacer.",
   "body": """<h2>Antes de salir del aeropuerto: el parte (PIR)</h2>
<p>Ve al mostrador de equipajes de la aerolínea o de su agente en la sala de recogida y pide el <strong>parte de irregularidad de equipaje (PIR)</strong>. Te darán un código para seguir la maleta. Hazlo antes de salir de la zona de recogida: después es mucho más difícil.</p>
<h2>Los plazos (son cortos)</h2>
<ul><li><strong>Equipaje dañado:</strong> reclamación por escrito a la aerolínea en un máximo de <strong>7 días</strong> desde que lo recibes.</li>
<li><strong>Equipaje retrasado:</strong> reclamación por escrito en un máximo de <strong>21 días</strong> desde que te lo entregan, con los gastos que te ha causado.</li>
<li><strong>Equipaje perdido:</strong> si no aparece en 21 días, se considera perdido y puedes reclamar su valor.</li>
<li><strong>Para ir a juicio</strong>, el plazo es de 2 años desde la llegada.</li></ul>
<h2>Cuánto te pueden pagar</h2>
<p>El Convenio de Montreal fija un límite por pasajero expresado en derechos especiales de giro (DEG), una unidad del FMI. Tras la revisión de finales de 2024 el límite es de <strong>1.519 DEG</strong>, unos 1.800–1.900 € según el cambio. No es una cantidad fija: te pagan lo que demuestres hasta ese límite. Si llevas objetos de mucho valor, puedes declararlos al facturar para ampliar la responsabilidad.</p>
<h2>Gastos por maleta retrasada</h2>
<p>Mientras esperas la maleta, puedes comprar lo imprescindible (ropa, aseo, cargador) y reclamar esos gastos. Guarda los tiques y compra lo razonable: la aerolínea no paga una ropa nueva completa si la maleta llega al día siguiente.</p>
<h2>Cómo reclamar</h2>
<ol><li>Parte PIR en el aeropuerto.</li>
<li>Reclamación por escrito a la aerolínea dentro de plazo, con el código del parte, la tarjeta de embarque, la etiqueta de la maleta y los tiques. Guarda la confirmación de envío.</li>
<li>Si no responde o no estás de acuerdo, reclama a la oficina de consumo, al sistema de resolución alternativa de conflictos de la aerolínea si lo tiene o, en último término, en el juzgado (en España, sin abogado hasta 2.000 €).</li></ol>
<p>Si además tu vuelo se retrasó o se canceló, eso se reclama aparte: mira <a href="/retraso-vuelo-reclamar/">cómo reclamar un retraso</a>.</p>""",
   "faq": [
    ("¿Cuánto tiempo tengo para reclamar una maleta rota?", "7 días desde que la recibes, por escrito a la aerolínea. Y conviene hacer el parte (PIR) en el aeropuerto antes de salir."),
    ("¿Cuándo se considera perdida una maleta?", "Si no aparece en 21 días desde la fecha en que debía llegar. A partir de entonces puedes reclamar su valor."),
    ("¿Cuál es la indemnización máxima por equipaje?", "Hasta 1.519 derechos especiales de giro por pasajero (unos 1.800–1.900 € según el cambio), según el Convenio de Montreal. Te pagan lo que demuestres hasta ese límite."),
   ]},
  "en": {
   "title": "Lost or delayed baggage: deadlines and compensation",
   "desc": "Lost, delayed or damaged suitcase: the airport report, the 7- and 21-day deadlines, the Montreal Convention compensation limit and how to claim.",
   "h1": "Lost, delayed or damaged baggage: what to do and what you're owed",
   "lead": "Baggage isn't covered by Regulation 261/2004 but by the Montreal Convention, and its deadlines are very short. If your bag is missing, late or damaged, here's what to do.",
   "body": """<h2>Before you leave the airport: the report (PIR)</h2>
<p>Go to the airline's baggage desk (or its handling agent) in the reclaim hall and ask for a <strong>Property Irregularity Report (PIR)</strong>. You'll get a reference to track your bag. Do it before you leave the reclaim area: it's much harder afterwards.</p>
<h2>The deadlines (they're short)</h2>
<ul><li><strong>Damaged baggage:</strong> written complaint to the airline within <strong>7 days</strong> of receiving it.</li>
<li><strong>Delayed baggage:</strong> written complaint within <strong>21 days</strong> of getting it back, including the costs it caused you.</li>
<li><strong>Lost baggage:</strong> if it hasn't turned up after 21 days, it's treated as lost and you can claim its value.</li>
<li><strong>To go to court</strong>, the limit is 2 years from arrival.</li></ul>
<h2>How much you can get</h2>
<p>The Montreal Convention sets a limit per passenger in special drawing rights (SDR), an IMF unit. Since the review at the end of 2024 the limit is <strong>1,519 SDR</strong>, roughly €1,800–1,900 depending on the exchange rate. It isn't a fixed amount: you're paid what you can prove, up to that limit. If you carry high-value items, you can declare them at check-in to raise the airline's liability.</p>
<h2>Costs while your bag is delayed</h2>
<p>While you wait, you can buy essentials (clothes, toiletries, a charger) and claim them back. Keep the receipts and buy what's reasonable: the airline won't pay for a whole new wardrobe if the bag arrives the next day.</p>
<h2>How to claim</h2>
<ol><li>PIR at the airport.</li>
<li>Written claim to the airline within the deadline, with the PIR reference, boarding pass, bag tag and receipts. Keep proof that you sent it.</li>
<li>If they don't reply or you disagree, go to consumer services, the airline's alternative dispute resolution scheme if it has one, or as a last resort, the courts.</li></ol>
<p>If your flight was also delayed or cancelled, that's claimed separately: see <a href="/en/flight-delay-compensation-how-to-claim/">how to claim for a delay</a>.</p>""",
   "faq": [
    ("How long do I have to claim for a damaged bag?", "7 days from receiving it, in writing to the airline. And it's best to file a PIR at the airport before you leave."),
    ("When is a bag considered lost?", "If it hasn't arrived 21 days after it should have. From then you can claim its value."),
    ("What's the maximum baggage compensation?", "Up to 1,519 special drawing rights per passenger (roughly €1,800–1,900 depending on the exchange rate) under the Montreal Convention. You're paid what you can prove, up to that limit."),
   ]}},
]

MIN_G = "https://www.transportes.gob.es/aviacion-civil/informacion-util-al-pasajero/huelga-servicios-minimos"
IT_G = "https://www.mit.gov.it/come-fare-per/trasporti/calendario-scioperi-trasporti"
SRC_SITAVA_G = "https://www.sitava.pt/press_page/20/ryanair"
DGERT_G = "https://www.dgert.gov.pt/despacho-sm-n-o-51-25-09-easyjet_snpvac-greve-de-3-a-6-de-outubro-e-de-19-a-23-dezembro"
NAVIDAD = [
 {"paths": {"es": "/huelgas-vuelos-navidad/", "en": "/en/christmas-flight-strikes/"},
  "es": {
   "title": "Huelgas de vuelos en Navidad 2026: fechas y tus derechos",
   "desc": "Qué huelgas de aviones hay convocadas para Navidad 2026 en España y Europa, cuáles dan derecho a 250–600 € y qué hacer si te cancelan el vuelo.",
   "h1": "Huelgas de aviones en Navidad 2026: qué hay convocado y qué te deben",
   "lead": "Si vuelas entre mediados de diciembre y Reyes, esto es lo que hay convocado a 24 de diciembre de 2026, con su fuente, y lo que te corresponde si una huelga te cancela o retrasa el vuelo.",
   "body": f"""<h2>Lo convocado para Navidad (actualizado el 21 de diciembre)</h2>
<ul><li><strong>easyJet en Portugal, del 19 al 23 de diciembre: desconvocada.</strong> El sindicato de tripulantes SNPVAC la desconvocó el 18 de noviembre para negociar con easyJet, aunque no descarta nuevas acciones en diciembre. Todo el detalle en <a href="/huelga-easyjet-portugal-diciembre/">huelga de easyJet en Portugal</a>.</li>
<li><strong>Aer Lingus, 23 y 26 de diciembre: desconvocada.</strong> El sindicato irlandés Fórsa había convocado un paro de 12 horas el 23 de diciembre (de 5:00 a 17:00, hora de Irlanda), otro de 14 horas el 26 (de 5:00 a 19:00) y trabajo a reglamento desde el 23, por los despidos forzosos que planea la aerolínea. Tras negociar toda la noche del 17 al 18 de diciembre en la Comisión de Relaciones Laborales irlandesa (WRC), Fórsa ha confirmado que retira la huelga: a la plantilla afectada se le ofrecerá recolocación y formación en lugar de despidos, <a href="https://extra.ie/2026/12/18/news/aer-lingus-strike-action-suspended" rel="noopener">según la prensa irlandesa</a>. Aún no hemos localizado el comunicado oficial. Si tienes un vuelo de Aer Lingus esos días, debería operar con normalidad; si aun así te lo cancelan, tienes derecho a reembolso o vuelo alternativo y a asistencia, y a compensación si el motivo es de la propia aerolínea.</li>
<li><strong>Bélgica: preaviso en el control aéreo (skeyes) del 9 de diciembre al 9 de enero, sin días fijados.</strong> Los sindicatos CSC-Transcom/ACV y SLFP/VSOA lo presentaron el 23 de noviembre, el mismo día en que el espacio aéreo belga se cerró de 7:00 a 21:00 y se cancelaron casi todos los vuelos de Bruselas y Charleroi. Un preaviso no es una huelga: permite parar en esas fechas si fracasa la negociación, y los sindicatos dicen querer respetar las vacaciones. Si se fijan días, lo añadiremos al <a href="/huelgas-vuelos-espana/">calendario de huelgas</a>. Como es una huelga de control aéreo, normalmente no hay compensación, pero sí reembolso o vuelo alternativo y asistencia.</li>
<li><strong>easyJet en Portugal, del 30 de diciembre al 3 de enero: huelga en curso, con servicios mínimos (actualizado el 30 de diciembre).</strong> El sindicato SNPVAC anunció el 11 de diciembre cinco días de huelga de los tripulantes de cabina con base en Portugal, según la <a href="https://dinheirovivo.dn.pt/economia/tripulantes-da-easyjet-rejeitam-acordo-de-empresa-e-convocam-greve-de-30-de-dezembro-e-3-de-janeiro" rel="noopener">prensa portuguesa</a>. El Gobierno portugués fijó servicios mínimos el 21 de diciembre (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-81-21-12-snpvac_easyjet-greve-30-e-31-de-dezembro-de-2026-e-1-2-e-3-de-janeiro-de-2027" rel="noopener">despacho n.º 81 de la DGERT</a>). El 29 de diciembre easyJet explicó a la agencia Lusa que ha cancelado 280 vuelos y prevé operar en torno al 61 % de los programados con origen o destino en Portugal (<a href="https://dinheirovivo.dn.pt/empresas/easyjet-cancela-280-voos-e-prev-operar-61-dos-voos-programados-durante-a-greve" rel="noopener">DN/Lusa</a>); no ha publicado la lista, así que revisa tu reserva y no anules tu billete por tu cuenta. Como es una huelga de la propia plantilla, si te cancelan con menos de 14 días de aviso normalmente tienes derecho a compensación, además del reembolso o un vuelo alternativo. Más en <a href="/huelga-easyjet-portugal-diciembre/">huelga de easyJet en Portugal</a>.</li>
<li><strong>París (Roissy-Charles de Gaulle y Orly), del 17 al 20 de diciembre: desconvocada (actualizado el 17 de diciembre).</strong> Los sindicatos CGT y FO de Aéroports de Paris (ADP), el gestor de los aeropuertos de París, levantaron su preaviso el 16 de diciembre tras firmar un acuerdo con la dirección, según confirmaron la CGT y ADP a la agencia AFP. Si te cancelan o retrasan un vuelo en París por otra causa, tus derechos son los de siempre: reembolso o vuelo alternativo, asistencia y, según el motivo y el aviso, compensación.</li>
<li><strong>España, huelgas prorrogadas que siguen en Navidad:</strong> el 1 de diciembre el <a href="{MIN_G}" rel="noopener">Ministerio de Transportes</a> prorrogó hasta el <strong>31 de enero de 2027</strong> los servicios mínimos de la huelga indefinida de los controladores de torre de SAERCO (Lanzarote, Fuerteventura, La Palma, Sevilla, Jerez, Vigo, A Coruña y Madrid-Cuatro Vientos) y de los paros del sistema de equipajes de <strong>Madrid-Barajas</strong> (lunes, jueves, viernes, sábados y domingos). <strong>Los paros de Barajas cambiaron de horario el 11 de diciembre:</strong> ahora son de 6:00 a 7:00, de 14:00 a 15:00 y de 22:00 a 23:00, con servicios mínimos del 50 % de la plantilla de mantenimiento, según la <a href="https://cdn.transportes.gob.es/portal-web-transportes/aereo/huelga-servicios-minimos/2026/60_26-12-11%20--Resoluci%C3%B3n%20OUTSMART%20-SATE-MAD_vi.pdf" rel="noopener">resolución del Ministerio</a>. La huelga de limpieza de las terminales T1, T2 y T3 de Barajas se desconvocó el 26 de noviembre, según el sindicato USO. La huelga de handling de Groundforce en El Prat no tiene prórroga publicada. Todas están en el <a href="/huelgas-vuelos-espana/">calendario de huelgas</a>.</li>
<li><strong>Handling de Ryanair en Portugal, 27 y 28 de diciembre (48 h).</strong> El sindicato SITAVA anunció el 11 de diciembre una huelga del personal de tierra de Ryanair y Groundlink en Portugal (<a href="{SRC_SITAVA_G}" rel="noopener">comunicado del SITAVA</a>). Además, ha convocado una <strong>huelga de horas extra del 25 de diciembre al 31 de enero de 2027</strong>, <a href="https://observador.pt/2026/12/11/trabalhadores-do-handling-da-ryanair-em-greve-nos-dias-27-e-28-de-dezembro/" rel="noopener">según la agencia Lusa</a>. El Gobierno portugués ha fijado servicios mínimos para el 27 y 28 de diciembre (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-83-24-12-sitava_ryanair-e-groundlink-greve-27-e-28-de-dezembro-de-2026" rel="noopener">despacho n.º 83 de la DGERT</a>): 86 vuelos (43 rotaciones) en Lisboa, Oporto, Faro y Funchal, <a href="https://eco.sapo.pt/2026/12/24/ryanair-e-easyjet-obrigadas-a-fazer-204-voos-na-greve-sindicato-considera-despacho-vergonhoso/" rel="noopener">según el sindicato</a> (24 de diciembre); el resto de vuelos de Ryanair en Portugal esos días puede verse afectado. Si te cancelan el vuelo, siempre tienes derecho al reembolso o a un vuelo alternativo y a asistencia mientras esperas; revisa la app de Ryanair en los días previos.</li>
<li><strong>Azores, hasta el 31 de diciembre: huelga de horas extra en el handling de SATA.</strong> Empezó el 6 de noviembre y no tiene servicios mínimos, según la <a href="https://acores.rtp.pt/radio/trabalhadores-do-handling-da-sata-em-greve-as-horas-extraordinarias-ate-ao-final-do-ano/" rel="noopener">radio pública RTP Açores</a>; el diario portugués <a href="https://eco.sapo.pt/2026/12/18/natal-e-passagem-de-ano-marcados-por-greves-nos-transportes-veja-as-datas-das-paralisacoes" rel="noopener">ECO</a> la seguía dando por convocada el 18 de diciembre. Solo afecta a las horas extra. Si vuelas con SATA o Azores Airlines, revisa el estado de tu vuelo antes de ir al aeropuerto.</li>
<li><strong>Barcelona-El Prat, del 4 de diciembre al 7 de enero: los vigilantes de seguridad vuelven a la huelga el 1 de enero (actualizado el 1 de enero).</strong> <strong>Pese al acuerdo del 22 de diciembre, los trabajadores de los filtros de seguridad están en huelga este 1 de enero, según la agencia EFE (<a href="https://www.infobae.com/espana/agencias/2027/01/01/en-huelga-los-trabajadores-de-los-filtros-de-seguridad-del-aeropuerto-de-barcelona/" rel="noopener">vía Infobae</a>). Según I-SEC, el comité consideró que se daban las condiciones para suspender el paro de ese día, pero no pudo formalizarlo a tiempo; la empresa dice que se cumplen los servicios mínimos del 90 % y espera desconvocar de forma definitiva los paros previstos para el 5, el 6 y el 7 de enero. Hasta que se confirme, cuenta con colas en los controles esos días.</strong> Lo que sigue es la situación del 23 de diciembre. El comité y la empresa I-SEC llegaron a un acuerdo la noche del 22 de diciembre, con mediación de la Generalitat, y la huelga queda sin efecto desde el 23 de diciembre, incluidos los paros previstos para el 23, el 24 y el 31 de diciembre. La desconvocatoria será definitiva si I-SEC cumple sus compromisos (entre ellos, comunicar las vacaciones de enero antes del 29 de diciembre); si no hay acuerdo sobre las sanciones antes del 30 de diciembre, el conflicto vuelve a la mediación de la Generalitat, según Europa Press, Demócrata y Que.es (23 de diciembre). La prensa no aclara si el acuerdo incluye la huelga de los vigilantes de las instalaciones. Antes, el comité de los vigilantes de los filtros de seguridad (empresa I-SEC, lote 4) había convocado huelga, según el <a href="https://www.csif.es/es/articulo/cataluna/general/101283" rel="noopener">comunicado de CSIF del 3 de diciembre</a>. Los servicios mínimos son del 90 %, <a href="https://www.csif.es/es/articulo/cataluna/general/101444" rel="noopener">según CSIF</a>. La prensa sitúa nuevos paros en varios días entre el 21 de diciembre y el 7 de enero, y los vigilantes de las instalaciones del aeropuerto, de la misma empresa, han convocado huelga indefinida desde el 21 de diciembre, según <a href="https://www.aeropuertosenred.com/noticias/aeropuerto-barcelona/una-nueva-huelga-en-la-seguridad-de-barcelona-el-prat-para-navidad/" rel="noopener">Aeropuertos en Red</a> (17 de diciembre). Es una huelga de seguridad del aeropuerto, no de la aerolínea: si te cancelan el vuelo, te corresponden el reembolso o un vuelo alternativo y la asistencia, pero normalmente no la compensación de 250–600 €. Llega con tiempo de sobra a los controles.</li>
<li><strong>Italia:</strong> limpieza del <strong>aeropuerto de Bolonia el 16 de diciembre</strong> (11:00–15:00). Justo después de Reyes, el <strong>15 de enero de 2027</strong>, hay huelga nacional de control aéreo (ENAV y Techno Sky). En las huelgas aéreas italianas están garantizados los vuelos que salen de 7:00 a 10:00 y de 18:00 a 21:00. Las dos están en nuestro <a href="/huelgas-vuelos-espana/">calendario de huelgas</a>; confírmalas en el <a href="{IT_G}" rel="noopener">calendario oficial del Ministerio de Transportes italiano</a>.</li>
<li><strong>Argentina, del 17 al 31 de diciembre: huelga en 24 aeropuertos, incluidos Ezeiza y Aeroparque, suspendida por conciliación obligatoria (actualizado el 22 de diciembre).</strong> <strong>El lunes 21 de diciembre, tras una audiencia sin acuerdo, el Ministerio de Capital Humano dictó la conciliación obligatoria por 15 días, y el sindicato ATE anunció que la acata, así que debe dejar sin efecto las medidas mientras dure; la próxima audiencia es el 4 de enero, según Infobae y El Argentino (21 de diciembre).</strong> ATE ha avisado de que, si no hay acuerdo cuando venza el plazo, retomará la huelga. Lo que sigue es la situación anterior. El sindicato ATE <a href="https://ate.org.ar/261208-paro-aeropuertos/" rel="noopener">convocó del 15 al 31 de diciembre</a> al personal de la autoridad de aviación civil (ANAC) que guía los aviones en tierra, a los bomberos de aeropuerto y a los inspectores; el 14 de diciembre aplazó el inicio al jueves 17, según la prensa argentina. El 17 por la mañana el paro no había empezado y los vuelos operaban con normalidad, según la radio argentina Cadena 3. El 18 de diciembre el sindicato publicó una lista de 101 vuelos que podrían verse afectados del 22 al 31 de diciembre en nueve aeropuertos del interior (entre ellos Comodoro Rivadavia, Salta y Jujuy): 85 de Aerolíneas Argentinas, 13 de JetSMART y 3 de American Jet, según Infobae. La lista no incluye vuelos internacionales y la publicación no significa que las aerolíneas los hayan cancelado. Si tu vuelo enlaza en Argentina con uno de esos vuelos internos, consulta su estado antes de salir. Además, el <strong>lunes 21 de diciembre, de 10:00 a 14:00 (hora argentina)</strong>, hay paro general de la CGT, y los sindicatos de pilotos (APLA) y de tripulantes (AAA) anunciaron que en ese tramo no habrá vuelos comerciales en todo el país, salvo los sanitarios y de Estado, según La Tecla y El Cronista (17 y 18 de diciembre); ese mismo día ATE hace un paro de 24 horas con marcha a Aeroparque. A 18 de diciembre ninguna aerolínea ha anunciado cancelaciones. Si vuelas ese día desde o hacia Argentina, consulta el estado de tu vuelo. Si tu vuelo sale de España hacia Argentina, el Reglamento 261/2004 te protege con cualquier aerolínea; si sale de Argentina hacia España, solo si la aerolínea es europea (por ejemplo, Iberia o Air Europa). Como no es una huelga de tu aerolínea, normalmente no hay compensación, pero sí reembolso o vuelo alternativo y asistencia.</li>
<li><strong>Air France, del 17 al 26 de diciembre: desconvocada (actualizado el 13 de diciembre).</strong> La intersindical de tripulantes de cabina UNSA PNC y SNPNC-FO <a href="https://snpnc.org/ics-nos-specificites-enfin-reconnues-nous-levons-le-preavis/" rel="noopener">levantó su preaviso</a> el 12 de diciembre, y los sindicatos de pilotos SPAF y SNPL también retiraron el suyo para esas fechas. Si Air France te cancela el vuelo por otra causa, tus derechos son los de siempre: reembolso o vuelo alternativo y, según el motivo y el aviso, compensación.</li></ul>
<p><strong>Nuevo, 17 de diciembre: huelga de la policía del aeropuerto de Charleroi (Bruselas Sur), del 17 de diciembre al 3 de enero según Reuters.</strong> La agencia cita a un representante del sindicato CGSP. Los sindicatos policiales presentaron el preaviso en frente común por la falta de personal, pero la prensa belga (RTBF, con la agencia Belga) no da días concretos y dice que las acciones están por decidir: podrían ser paros, controles más estrictos en la frontera o protestas en la zona de llegadas. En lo publicado hasta el 16 de diciembre no hemos encontrado horarios, vuelos cancelados ni un comunicado oficial, así que aún no está en el calendario. Es distinto del preaviso del control aéreo belga. Si vuelas desde Charleroi, llega con más tiempo: si pierdes el vuelo por las colas, el Reglamento 261/2004 no prevé compensación. Si la aerolínea te cancela el vuelo por esta huelga, tienes derecho al reembolso o a un vuelo alternativo y a asistencia, pero normalmente no a los 250–600 €, porque no es personal de la aerolínea.</p>
<p>Las huelgas se convocan y desconvocan con pocos días de margen. En España la ley exige avisar con al menos 10 días en servicios públicos, así que lo que se convoque para Navidad debería conocerse como tarde a mediados de diciembre.</p>
<h2>¿Te pagan 250–600 € si una huelga te cancela el vuelo?</h2>
<ul><li><strong>Huelga de la plantilla de tu aerolínea</strong> (pilotos, tripulantes): normalmente <strong>sí</strong>, si te avisan con menos de 14 días. El Tribunal de Justicia de la UE dice que no es una circunstancia extraordinaria (asunto C-28/20).</li>
<li><strong>Huelga de controladores aéreos, seguridad o personal del aeropuerto:</strong> normalmente <strong>no</strong>, porque la aerolínea no la controla.</li>
<li><strong>En los dos casos</strong> te corresponden siempre el reembolso o un vuelo alternativo (art. 8) y comida, bebida y hotel si hace falta (art. 9).</li></ul>
<h2>Lo que cambia en Navidad</h2>
<ul><li><strong>Los vuelos van llenos.</strong> Si te cancelan, la aerolínea tiene que llevarte a destino «lo más rápidamente posible». Si solo te ofrece un vuelo días después, pide por escrito que te recoloque en otro vuelo, aunque sea de otra compañía, y guarda su respuesta.</li>
<li><strong>Niebla y nieve:</strong> el mal tiempo suele ser circunstancia extraordinaria, así que no hay compensación. Pero la asistencia (comida, hotel) sí te la deben, y la aerolínea tiene que demostrar que fue el tiempo y no otra cosa.</li>
<li><strong>Conexiones:</strong> si pierdes un enlace con todo en la misma reserva, cuenta el retraso con el que llegas al destino final. Más en <a href="/conexion-perdida-vuelo/">conexión perdida</a>.</li>
<li><strong>Si renuncias al viaje</strong> porque ya no tiene sentido llegar después de Nochebuena o Nochevieja, tienes derecho a que te devuelvan el billete (art. 8.1.a).</li></ul>
<h2>Qué hacer antes de volar</h2>
<ol><li>Revisa el correo y la app de la aerolínea en los días previos y el mismo día.</li>
<li>Si puedes elegir, vuela por la mañana: si algo falla, quedan más vuelos ese día para recolocarte.</li>
<li>Guarda tarjetas de embarque, avisos y tickets de lo que pagues.</li>
<li>Si te cancelan o llegas con más de 3 horas de retraso, <a href="/">calcula gratis si te corresponde compensación</a> y genera la carta para reclamar tú mismo.</li></ol>""",
   "faq": [
    ("¿Hay huelga de aviones en Navidad 2026?", "A 24 de diciembre de 2026 hay varias. En España siguen, hasta el 31 de enero, la de los controladores de torre de SAERCO y la del sistema de equipajes de Barajas. En Portugal, el SITAVA ha convocado huelga del handling de Ryanair el 27 y 28 de diciembre, y de horas extra del 25 de diciembre al 31 de enero, y el SNPVAC, la de tripulantes de easyJet del 30 de diciembre al 3 de enero. En Bélgica, el control aéreo tiene un preaviso hasta el 9 de enero, sin días fijados. En Argentina, la huelga de ATE en 24 aeropuertos del 17 al 31 de diciembre está suspendida desde el 22 de diciembre por una conciliación obligatoria de 15 días. La de los vigilantes de seguridad de Barcelona-El Prat está suspendida desde el 23 de diciembre tras un acuerdo con la empresa. Están desconvocadas la de los aeropuertos de París (Roissy y Orly) del 17 al 20 de diciembre, la de easyJet en Portugal del 19 al 23 de diciembre y las de tripulantes y pilotos de Air France del 17 al 26 de diciembre."),
    ("Si me cancelan el vuelo por huelga en Navidad, ¿qué me deben?", "Siempre el reembolso o un vuelo alternativo y asistencia mientras esperas. Además, 250–600 € si la huelga es de la plantilla de tu aerolínea y te avisan con menos de 14 días; si es de controladores o del aeropuerto, normalmente no."),
    ("¿Hay huelga de easyJet en Nochevieja?", "Está convocada en Portugal: el sindicato SNPVAC comunicó el 11 de diciembre cinco días de huelga de tripulantes de cabina, del 30 de diciembre al 3 de enero. El Gobierno portugués fijó servicios mínimos el 21 de diciembre. El 29 de diciembre easyJet dijo a la agencia Lusa que ha cancelado 280 vuelos y prevé operar en torno al 61 % de los programados."),
    ("¿Puedo pedir que me lleven en otra aerolínea?", "Puedes pedirlo. El reglamento obliga a llevarte a destino lo antes posible en condiciones comparables; si la aerolínea solo ofrece un vuelo muy posterior, pídelo por escrito y guarda la respuesta por si reclamas después."),
    ("¿Hay huelga de Aer Lingus en Navidad 2026?", "No. El sindicato Fórsa había convocado paros el 23 y el 26 de diciembre, pero el 18 de diciembre confirmó que los retira tras un acuerdo en la Comisión de Relaciones Laborales irlandesa (WRC), según la prensa irlandesa. Si aun así te cancelan el vuelo, tienes derecho a reembolso o vuelo alternativo y a asistencia."),
   ],
  },
  "en": {
   "title": "Christmas 2026 flight strikes: dates and your rights",
   "desc": "Which flight strikes are called for Christmas 2026 in Spain and Europe, which ones mean €250–600 compensation, and what to do if your flight is cancelled.",
   "h1": "Christmas 2026 flight strikes: what's called and what you're owed",
   "lead": "Flying between mid-December and early January? This is what has been called as of 24 December 2026, with sources, and what you're owed if a strike cancels or delays your flight.",
   "body": f"""<h2>What's called for Christmas (updated 21 December)</h2>
<ul><li><strong>easyJet in Portugal, 19 to 23 December: called off.</strong> The SNPVAC cabin crew union called it off on 18 November to negotiate with easyJet, but says it may call new action in December. Full details in <a href="/en/easyjet-portugal-strike-december/">easyJet Portugal strike</a>.</li>
<li><strong>Aer Lingus, 23 and 26 December: called off.</strong> The Irish union Fórsa had called a 12-hour stoppage on 23 December (05:00–17:00 Irish time), a 14-hour one on the 26th (05:00–19:00) and a work-to-rule from the 23rd, over the airline's planned compulsory redundancies. After overnight talks on 17–18 December at Ireland's Workplace Relations Commission (WRC), Fórsa has confirmed it is withdrawing the action: affected staff will be offered redeployment and retraining instead of redundancy, <a href="https://extra.ie/2026/12/18/news/aer-lingus-strike-action-suspended" rel="noopener">according to the Irish press</a>. We have not yet found the official statement. If you have an Aer Lingus flight on those days, it should operate normally; if it is cancelled anyway, you are entitled to a refund or a new flight and to care, and to compensation if the cause lies with the airline.</li>
<li><strong>Belgium: strike notice at air traffic control (skeyes) from 9 December to 9 January, no days set.</strong> The CSC-Transcom/ACV and SLFP/VSOA unions filed it on 23 November, the same day Belgian airspace closed from 07:00 to 21:00 and almost all Brussels and Charleroi flights were cancelled. A notice is not a strike: it allows walkouts on those dates if talks fail, and the unions say they want to spare the holidays. If days are set, we'll add them to our <a href="/en/flight-strikes-spain-europe/">strike calendar</a>. As it would be an air traffic control strike, compensation is normally not due, but a refund or new flight and care are.</li>
<li><strong>easyJet in Portugal, 30 December to 3 January: strike under way, with minimum services (updated 30 December).</strong> The SNPVAC union announced on 11 December a five-day strike by cabin crew based in Portugal, according to the <a href="https://dinheirovivo.dn.pt/economia/tripulantes-da-easyjet-rejeitam-acordo-de-empresa-e-convocam-greve-de-30-de-dezembro-e-3-de-janeiro" rel="noopener">Portuguese press</a>. The Portuguese government set minimum services on 21 December (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-81-21-12-snpvac_easyjet-greve-30-e-31-de-dezembro-de-2026-e-1-2-e-3-de-janeiro-de-2027" rel="noopener">DGERT order no. 81</a>). On 29 December easyJet told the Lusa news agency it has cancelled 280 flights and expects to operate about 61% of its scheduled flights to and from Portugal (<a href="https://dinheirovivo.dn.pt/empresas/easyjet-cancela-280-voos-e-prev-operar-61-dos-voos-programados-durante-a-greve" rel="noopener">DN/Lusa</a>); it has not published the list, so check your booking and don't cancel your ticket yourself. As this is a strike by the airline's own staff, if you're cancelled with less than 14 days' notice you are normally entitled to compensation, on top of a refund or a new flight. More in <a href="/en/easyjet-portugal-strike-december/">easyJet Portugal strike</a>.</li>
<li><strong>Paris (Roissy-Charles de Gaulle and Orly), 17 to 20 December: called off (updated 17 December).</strong> The CGT and FO unions at Aéroports de Paris (ADP), the operator of the Paris airports, lifted their strike notice on 16 December after signing an agreement with management, as the CGT and ADP confirmed to the AFP news agency. If a flight to or from Paris is cancelled or delayed for another reason, your usual rights apply: a refund or a new flight, care and, depending on the cause and notice, compensation.</li>
<li><strong>Spain, extended strikes running through Christmas:</strong> on 1 December Spain's <a href="{MIN_G}" rel="noopener">Ministry of Transport</a> extended to <strong>31 January 2027</strong> the minimum services for the open-ended strike by SAERCO control tower staff (Lanzarote, Fuerteventura, La Palma, Seville, Jerez, Vigo, A Coruña and Madrid-Cuatro Vientos) and for the stoppages at the <strong>Madrid-Barajas</strong> baggage system (Mondays, Thursdays, Fridays, Saturdays and Sundays). <strong>The Barajas stoppages changed hours on 11 December:</strong> they now run 06:00–07:00, 14:00–15:00 and 22:00–23:00, with minimum services of 50% of maintenance staff, according to the <a href="https://cdn.transportes.gob.es/portal-web-transportes/aereo/huelga-servicios-minimos/2026/60_26-12-11%20--Resoluci%C3%B3n%20OUTSMART%20-SATE-MAD_vi.pdf" rel="noopener">Ministry's order</a>. The cleaning strike at Barajas terminals T1, T2 and T3 was called off on 26 November, according to the USO union. No extension has been published for the Groundforce ground handling strike at El Prat. All are in our <a href="/en/flight-strikes-spain-europe/">strike calendar</a>.</li>
<li><strong>Ryanair ground handling in Portugal, 27 and 28 December (48 h).</strong> The SITAVA union announced on 11 December a strike by Ryanair and Groundlink ground handling staff in Portugal (<a href="{SRC_SITAVA_G}" rel="noopener">SITAVA communiqué</a>). It has also called an <strong>overtime strike from 25 December to 31 January 2027</strong>, <a href="https://observador.pt/2026/12/11/trabalhadores-do-handling-da-ryanair-em-greve-nos-dias-27-e-28-de-dezembro/" rel="noopener">according to the Lusa news agency</a>. The Portuguese government has set minimum services for 27 and 28 December (<a href="https://www.dgert.gov.pt/despacho-sm-n-o-83-24-12-sitava_ryanair-e-groundlink-greve-27-e-28-de-dezembro-de-2026" rel="noopener">DGERT order no. 83</a>): 86 flights (43 rotations) at Lisbon, Porto, Faro and Funchal, <a href="https://eco.sapo.pt/2026/12/24/ryanair-e-easyjet-obrigadas-a-fazer-204-voos-na-greve-sindicato-considera-despacho-vergonhoso/" rel="noopener">according to the union</a> (24 December); other Ryanair flights in Portugal on those days may be affected. If your flight is cancelled you're always owed a refund or a new flight and care while you wait; check your Ryanair app in the days before.</li>
<li><strong>Azores, until 31 December: overtime strike in SATA ground handling.</strong> It began on 6 November and has no minimum services, according to <a href="https://acores.rtp.pt/radio/trabalhadores-do-handling-da-sata-em-greve-as-horas-extraordinarias-ate-ao-final-do-ano/" rel="noopener">public radio RTP Açores</a>; the Portuguese newspaper <a href="https://eco.sapo.pt/2026/12/18/natal-e-passagem-de-ano-marcados-por-greves-nos-transportes-veja-as-datas-das-paralisacoes" rel="noopener">ECO</a> still listed it as called on 18 December. It only covers overtime. If you're flying with SATA or Azores Airlines, check your flight status before you go to the airport.</li>
<li><strong>Barcelona-El Prat, 4 December to 7 January: security staff back on strike on 1 January (updated 1 January).</strong> <strong>Despite the 22 December agreement, the security screening staff are on strike on 1 January, according to the EFE news agency (<a href="https://www.infobae.com/espana/agencias/2027/01/01/en-huelga-los-trabajadores-de-los-filtros-de-seguridad-del-aeropuerto-de-barcelona/" rel="noopener">via Infobae</a>). According to I-SEC, the works committee considered that the conditions were met to suspend that day's stoppage but could not formalise it in time; the company says the 90% minimum services are being met and expects the stoppages planned for 5, 6 and 7 January to be called off for good. Until that is confirmed, expect queues at security on those days.</strong> What follows is the situation on 23 December. The works committee and the contractor I-SEC reached an agreement on the night of 22 December, with mediation by the Catalan government, and the strike is off from 23 December, including the stoppages planned for 23, 24 and 31 December. The call-off becomes final if I-SEC meets its commitments (including announcing January holidays before 29 December); if there is no agreement on sanctions by 30 December, the dispute goes back to the Catalan government's mediation, according to Europa Press, Demócrata and Que.es (23 December). The press does not say whether the deal also covers the strike by the guards who protect the airport's facilities. Earlier, the works committee of the security screening staff (contractor I-SEC, lot 4) had called a strike, according to <a href="https://www.csif.es/es/articulo/cataluna/general/101283" rel="noopener">CSIF's notice of 3 December</a>. Minimum services are 90%, <a href="https://www.csif.es/es/articulo/cataluna/general/101444" rel="noopener">according to CSIF</a>. The press reports further stoppages on several days between 21 December and 7 January, and the guards who protect the airport's facilities, employed by the same company, have called an open-ended strike from 21 December, according to <a href="https://www.aeropuertosenred.com/noticias/aeropuerto-barcelona/una-nueva-huelga-en-la-seguridad-de-barcelona-el-prat-para-navidad/" rel="noopener">Aeropuertos en Red</a> (17 December). It is an airport security strike, not an airline one: if your flight is cancelled you're owed a refund or a new flight and care, but normally not the €250–600 compensation. Allow plenty of extra time for security.</li>
<li><strong>Italy:</strong> <strong>Bologna airport</strong> cleaning staff on <strong>16 December</strong> (11:00–15:00). Just after the holidays, on <strong>15 January 2027</strong>, there is a national air traffic control strike (ENAV and Techno Sky). During Italian aviation strikes, flights departing 07:00–10:00 and 18:00–21:00 are guaranteed. Both are in our <a href="/en/flight-strikes-spain-europe/">strike calendar</a>; confirm them in the <a href="{IT_G}" rel="noopener">Italian Transport Ministry's official calendar</a>.</li>
<li><strong>Argentina, 17 to 31 December: strike at 24 airports, including Ezeiza and Aeroparque, suspended by compulsory conciliation (updated 22 December).</strong> <strong>On Monday 21 December, after a hearing ended without agreement, the Ministry of Human Capital ordered 15 days of compulsory conciliation, and the ATE union said it will comply, so it must lift its action while it lasts; the next hearing is on 4 January, according to Infobae and El Argentino (21 December).</strong> ATE has warned that it will resume the strike if there is no deal when the period ends. What follows is the earlier situation. The ATE union <a href="https://ate.org.ar/261208-paro-aeropuertos/" rel="noopener">called it for 15 to 31 December</a> for civil aviation authority (ANAC) staff who marshal aircraft on the ground, airport fire crews and inspectors; on 14 December it put the start back to Thursday 17, according to the Argentine press. On the morning of the 17th the strike had not started and flights were running normally, according to Argentine radio network Cadena 3. On 18 December the union published a list of 101 flights that could be affected from 22 to 31 December at nine regional airports (including Comodoro Rivadavia, Salta and Jujuy): 85 by Aerolíneas Argentinas, 13 by JetSMART and 3 by American Jet, according to Infobae. The list includes no international flights, and its publication does not mean the airlines have cancelled them. If you connect in Argentina to one of those domestic flights, check its status before you travel. In addition, on <strong>Monday 21 December, from 10:00 to 14:00 (Argentine time)</strong>, there is a CGT general strike, and the pilots' (APLA) and cabin crew (AAA) unions have announced there will be no commercial flights nationwide during those hours, except medical and state flights, according to La Tecla and El Cronista (17 and 18 December); on the same day ATE holds a 24-hour strike with a march to Aeroparque. As of 18 December no airline has announced cancellations. If you fly to or from Argentina that day, check your flight's status. If you fly from Spain or another EU country to Argentina, Regulation 261/2004 covers you with any airline; if you fly from Argentina to the EU, only if the airline is European (Iberia or Air Europa, for example). As it isn't a strike by your airline's own staff, there's normally no compensation, but you are owed a refund or a new flight and care.</li>
<li><strong>Air France, 17 to 26 December: called off (updated 13 December).</strong> The cabin crew unions UNSA PNC and SNPNC-FO <a href="https://snpnc.org/ics-nos-specificites-enfin-reconnues-nous-levons-le-preavis/" rel="noopener">lifted their strike notice</a> on 12 December, and the pilot unions SPAF and SNPL also withdrew theirs for those dates. If Air France cancels your flight for another reason, your usual rights apply: a refund or a new flight and, depending on the cause and notice, compensation.</li></ul>
<p><strong>New, 17 December: police strike at Charleroi airport (Brussels South), from 17 December to 3 January according to Reuters.</strong> The agency quotes a representative of the CGSP union. The police unions filed the notice jointly over staff shortages, but the Belgian press (RTBF, with the Belga news agency) gives no specific days and says the action is still to be decided: it could mean walkouts, stricter border checks or protests in the arrivals area. In reports published up to 16 December we have found no hours, no cancelled flights and no official statement, so it is not in the calendar yet. It is separate from the Belgian air traffic control notice. If you fly from Charleroi, allow extra time: if you miss your flight because of the queues, Regulation 261/2004 does not provide for compensation. If the airline cancels your flight because of this strike, you're owed a refund or a new flight and care, but normally not the €250–600, because they are not the airline's staff.</p>
<p>Strikes are called and called off at short notice. In Spain, public-service strikes need at least 10 days' notice, so anything for Christmas should be known by mid-December at the latest.</p>
<h2>Do you get €250–600 if a strike cancels your flight?</h2>
<ul><li><strong>Your airline's own staff on strike</strong> (pilots, cabin crew): normally <strong>yes</strong>, if you're told less than 14 days before. The EU Court of Justice says it is not an extraordinary circumstance (case C-28/20).</li>
<li><strong>Air traffic control, security or airport staff on strike:</strong> normally <strong>no</strong>, because the airline can't control it.</li>
<li><strong>Either way</strong> you always get a refund or a new flight (Art. 8) and meals, drinks and a hotel if needed (Art. 9).</li></ul>
<h2>What's different at Christmas</h2>
<ul><li><strong>Flights are full.</strong> If you're cancelled, the airline must get you to your destination "at the earliest opportunity". If it only offers a flight days later, ask in writing to be rebooked on another flight, even with another airline, and keep its reply.</li>
<li><strong>Fog and snow:</strong> bad weather is usually an extraordinary circumstance, so no compensation. But care (meals, hotel) is still owed, and the airline has to prove it was the weather and not something else.</li>
<li><strong>Connections:</strong> if you miss a connection on a single booking, what counts is your delay at the final destination. More in <a href="/en/missed-connecting-flight-compensation/">missed connection</a>.</li>
<li><strong>If you give up the trip</strong> because arriving after Christmas Eve or New Year's Eve no longer makes sense, you're entitled to a ticket refund (Art. 8(1)(a)).</li></ul>
<h2>Before you fly</h2>
<ol><li>Check your emails and the airline app in the days before and on the day.</li>
<li>If you can choose, fly in the morning: if something goes wrong, there are more flights left that day to rebook you.</li>
<li>Keep boarding passes, notices and receipts for anything you pay.</li>
<li>If you're cancelled or arrive more than 3 hours late, <a href="/en/">check for free whether compensation applies</a> and generate a letter to claim yourself.</li></ol>""",
   "faq": [
    ("Are there flight strikes at Christmas 2026?", "As of 24 December 2026, several. In Spain, the SAERCO control tower strike and the Barajas baggage system stoppages continue until 31 January. In Portugal, the SITAVA union has called a Ryanair ground handling strike on 27 and 28 December, plus an overtime strike from 25 December to 31 January, and the SNPVAC union an easyJet cabin crew strike from 30 December to 3 January. In Belgium, air traffic control has a strike notice until 9 January with no days set. In Argentina, the ATE strike at 24 airports from 17 to 31 December has been suspended since 22 December by 15 days of compulsory conciliation. The security staff strike at Barcelona-El Prat has been suspended since 23 December after a deal with the company. The strike at the Paris airports (Roissy and Orly) on 17 to 20 December, the easyJet strike in Portugal on 19 to 23 December and the Air France cabin crew and pilot strikes on 17 to 26 December have been called off."),
    ("What am I owed if a strike cancels my Christmas flight?", "Always a refund or a new flight and care while you wait. On top of that, €250–600 if your airline's own staff are on strike and you're told less than 14 days before; for air traffic control or airport staff, normally not."),
    ("Is there an easyJet strike at New Year?", "Yes, one has been called in Portugal: the SNPVAC union said on 11 December that cabin crew will strike for five days, from 30 December to 3 January. The Portuguese government set minimum services on 21 December. On 29 December easyJet told the Lusa news agency it has cancelled 280 flights and expects to operate about 61% of its schedule."),
    ("Can I ask to be rebooked with another airline?", "You can ask. The Regulation requires the airline to get you to your destination as soon as possible under comparable conditions; if it only offers a much later flight, ask in writing and keep the reply in case you claim later."),
    ("Is there an Aer Lingus strike at Christmas 2026?", "No. The Fórsa union had called stoppages on 23 and 26 December, but on 18 December it confirmed it is withdrawing them after an agreement at Ireland's Workplace Relations Commission (WRC), according to the Irish press. If your flight is cancelled anyway, you are entitled to a refund or a new flight and to care."),
   ],
  },
 },
]

from guides_navidad import NAVIDAD2
G = G + NEW + EVERGREEN + NAVIDAD + NAVIDAD2


def build(ctx):
    urls = []
    for g in G:
        P = g["paths"]
        for l in [x for x in ("es", "en", "pt") if x in g]:
            other = "en" if l == "es" else "es"
            t = g[l]
            faq_html = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in t["faq"])
            ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
            home = {"es": "/", "en": "/en/", "pt": "/pt/"}[l]
            cta = {"es": "Calcular mi compensación", "en": "Work out my compensation", "pt": "Calcular a minha indemnização"}[l]
            body = f"""<div class="wrap prose"><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p>
<p><a class="btn btn-sign" href="{home}">{cta}</a></p>
{t['body']}
<h2>{ {"es": "Preguntas frecuentes", "en": "Common questions", "pt": "Perguntas frequentes"}[l] }</h2>{faq_html}</div>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>"""
            ctx["emit"](l, P[l], ctx["page"](l, t["title"], t["desc"], P[l], body, P, P[other]))
            urls.append(P[l])
    return urls
