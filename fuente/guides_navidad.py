"""Guías de temporada (nov. 2026): reforma europea 2027, medidas del equipaje de mano y vuelos adelantados/cambio de horario.
Solo datos comprobados: Reglamento (UE) 2026/2202 (fechas según el seguimiento legislativo del Parlamento Europeo),
medidas de equipaje leídas el 16-11-2026 en la web oficial de cada aerolínea y la sentencia del TJUE de 21-12-2021.
"""

EP_TRAIN = "https://www.europarl.europa.eu/legislative-train/spotlight-JD22/file-common-rules-on-compensation-to-passengers"
EP_TEXT = {"es": "https://data.europarl.europa.eu/distribution/doc/TA-10-2026-0238_es.pdf",
           "en": "https://data.europarl.europa.eu/distribution/doc/TA-10-2026-0238_en.pdf"}
R261 = {"es": "https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32004R0261",
        "en": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32004R0261"}
DOT_REFUND = "https://www.transportation.gov/briefing-room/what-airline-passengers-need-know-about-dots-automatic-refund-rule"
CURIA_2021 = "https://curia.europa.eu/juris/liste.jsf?num=C-146/20"
CURIA_ASH = "https://curia.europa.eu/juris/liste.jsf?num=C-12/11"

# Equipaje de mano, comprobado el 16-11-2026 en la web oficial de cada aerolínea.
# (nombre, gratis bajo el asiento (cm), maleta de cabina (cm, kg), cuándo incluye la maleta ES, EN, fuente)
BAGS = [
    ("Ryanair", (40, 30, 20), (55, 40, 20), 10, "Con «Prioridad y 2 piezas de equipaje de cabina» (de pago)", "With 'Priority & 2 cabin bags' (paid)",
     "https://help.ryanair.com/hc/es-es/articles/12888036565521"),
    ("Vueling", (40, 30, 20), (55, 40, 20), 10, "Tarifas Fly (eligiéndola), Fly Pro y Fly Grande, o pagándola", "Fly (if selected), Fly Pro and Fly Grande fares, or paid",
     "https://www.vueling.com/es/prepara-tu-viaje/equipaje/equipaje-de-cabina"),
    ("Iberia", (40, 30, 15), (56, 40, 25), 10, "Incluida en todas las tarifas", "Included in all fares",
     "https://www.iberia.com/es/luggage/hand-luggage/"),
    ("Air Europa", (40, 30, 15), (55, 35, 25), 10, "Incluida (turista)", "Included (economy)",
     "https://www.aireuropa.com/es/es/aea/informacion-para-volar/equipaje/equipaje-de-mano.html"),
    ("easyJet", (45, 36, 20), (56, 45, 25), 15, "De pago, o con easyJet Plus / Inclusive Plus", "Paid, or with easyJet Plus / Inclusive Plus",
     "https://www.easyjet.com/es/ayuda/equipaje/equipaje-de-mano"),
    ("Volotea", (40, 30, 20), (55, 40, 25), 10, "Con embarque prioritario o Megavolotea", "With priority boarding or Megavolotea",
     "https://www.volotea.com/es/equipaje/"),
]

def _dims(t):
    return " × ".join(str(v) for v in t) + " cm"

def bag_table(l):
    es = l == "es"
    head = ("<tr><th>Aerolínea</th><th>Gratis bajo el asiento</th><th>Maleta de cabina</th><th>¿Cuándo va incluida la maleta?</th></tr>" if es else
            "<tr><th>Airline</th><th>Free under-seat bag</th><th>Cabin bag</th><th>When is the cabin bag included?</th></tr>")
    rows = "".join(f'<tr><td><a href="{src}" rel="nofollow noopener" target="_blank">{n}</a></td><td>{_dims(f)}</td><td>{_dims(c)}, {kg} kg</td><td>{inc_es if es else inc_en}</td></tr>'
                   for n, f, c, kg, inc_es, inc_en, src in BAGS)
    return f'<div class="tbl"><table class="bg-t">{head}{rows}</table></div>'

def bag_checker(l):
    import json
    es = l == "es"
    data = json.dumps([[n, list(f), list(c)] for n, f, c, *_ in BAGS])
    lab = ("Alto (cm)", "Ancho (cm)", "Fondo (cm)", "Comprobar", "Introduce las tres medidas de tu maleta o mochila, incluidas asas y ruedas.") if es else \
          ("Height (cm)", "Width (cm)", "Depth (cm)", "Check", "Enter all three measurements of your bag, including handles and wheels.")
    js = ("(function(){var B=%s,L=%s,f=document.getElementById('bg-form');if(!f)return;f.addEventListener('submit',function(e){e.preventDefault();"
          "var v=['bg-a','bg-b','bg-c'].map(function(i){return parseFloat(document.getElementById(i).value.replace(',','.'))});var o=document.getElementById('bg-out');"
          "if(v.some(function(x){return !(x>0)})){o.textContent=L?'Introduce las tres medidas.':'Enter all three measurements.';return;}"
          "v.sort(function(a,b){return b-a});function fits(d){d=d.slice().sort(function(a,b){return b-a});return v[0]<=d[0]&&v[1]<=d[1]&&v[2]<=d[2]}"
          "var free=[],cab=[],no=[];B.forEach(function(r){if(fits(r[1]))free.push(r[0]);else if(fits(r[2]))cab.push(r[0]);else no.push(r[0])});"
          "var h='';if(free.length)h+='<p><strong>'+(L?'Gratis bajo el asiento en: ':'Free under the seat with: ')+free.join(', ')+'</strong></p>';"
          "if(cab.length)h+='<p>'+(L?'Solo como maleta de cabina (compartimento superior) en: ':'Only as a cabin bag (overhead locker) with: ')+cab.join(', ')+'</p>';"
          "if(no.length)h+='<p>'+(L?'No cabe en cabina en: ':'Too big for the cabin with: ')+no.join(', ')+'</p>';"
          "o.innerHTML=h+'<p class=\"lead\">'+(L?'Orientativo: comprueba siempre tu tarifa y el peso.':'Indicative only: always check your fare and the weight limit.')+'</p>'})})();") % (data, "true" if es else "false")
    st = ("<style>#bg-form .bg-g{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}#bg-form label{display:grid;gap:6px;font-weight:600;font-size:.9rem}"
          "#bg-form input{font:inherit;padding:12px;border:1px solid var(--line-strong,#bbb);border-radius:10px;width:100%;box-sizing:border-box}"
          "#bg-out p{margin:.4rem 0}.bg-t{width:100%;border-collapse:collapse;font-size:.95rem}.bg-t th,.bg-t td{border-bottom:1px solid var(--line,#ddd);padding:10px 8px;text-align:left;vertical-align:top}"
          ".tbl{overflow-x:auto}</style>")
    return (f'{st}<form id="bg-form" class="calc" style="margin:1rem 0"><p style="margin:0">{lab[4]}</p><div class="bg-g">'
            f'<label>{lab[0]}<input id="bg-a" inputmode="decimal" required></label>'
            f'<label>{lab[1]}<input id="bg-b" inputmode="decimal" required></label>'
            f'<label>{lab[2]}<input id="bg-c" inputmode="decimal" required></label></div>'
            f'<button type="submit" class="btn btn-sign">{lab[3]}</button></form><div id="bg-out" aria-live="polite"></div><script>{js}</script>')

TSTYLE = "<style>.bg-t{width:100%;border-collapse:collapse;font-size:.95rem}.bg-t th,.bg-t td{border-bottom:1px solid var(--line,#ddd);padding:10px 8px;text-align:left;vertical-align:top}.tbl{overflow-x:auto}</style>"

NAVIDAD2 = [
 {"paths": {"es": "/nuevas-normas-vuelos-2027/", "en": "/en/new-eu-air-passenger-rules-2027/"},
  "es": {
   "title": "Nuevas normas de vuelos 2027: qué cambia y qué sigue igual",
   "desc": "La UE reforma los derechos del pasajero aéreo (Reglamento 2026/2202), que se aplica desde el 23 de octubre de 2027. Qué cambia, qué no y qué vale hoy.",
   "h1": "Nuevas normas de vuelos en la UE: qué cambia en 2027 y qué vale estas Navidades",
   "lead": "La reforma de los derechos de los pasajeros aéreos ya es ley: es el Reglamento (UE) 2026/2202, publicado en el Diario Oficial de la UE el 2 de octubre de 2026. Pero no se aplica hasta el 23 de octubre de 2027. Hasta entonces, incluidas estas Navidades, sigue valiendo el Reglamento 261/2004 de siempre.",
   "body": f"""<h2>Las fechas clave</h2>
<ul><li><strong>7 de julio de 2026:</strong> el Parlamento Europeo aprueba el texto (<a href="{EP_TEXT['es']}" rel="noopener">resolución P10_TA(2026)0238</a>).</li>
<li><strong>2 de octubre de 2026:</strong> se publica en el Diario Oficial de la UE como Reglamento (UE) 2026/2202.</li>
<li><strong>23 de octubre de 2027:</strong> empieza a aplicarse (<a href="{EP_TRAIN}" rel="noopener">seguimiento legislativo del Parlamento Europeo</a>).</li></ul>
<h2>Qué sigue igual</h2>
<ul><li><strong>Compensación desde 3 horas de retraso:</strong> se mantiene el umbral de 3 horas. Los gobiernos habían propuesto subirlo a 4 o 6 horas y no salió adelante.</li>
<li><strong>Importes:</strong> 250 € hasta 1.500 km, 400 € entre 1.500 y 3.500 km y 600 € a partir de 3.500 km. En los vuelos más largos, la aerolínea puede pagar la mitad si llegas con menos de 4 horas de retraso, como ahora.</li>
<li><strong>Cancelaciones con menos de 14 días de aviso y overbooking:</strong> los mismos importes.</li>
<li><strong>Circunstancias extraordinarias:</strong> si la causa no depende de la aerolínea (mal tiempo, control aéreo…), no hay compensación, pero sí asistencia, y la aerolínea tiene que demostrarlo.</li></ul>
<h2>Qué cambia desde el 23 de octubre de 2027</h2>
<ul><li><strong>Objeto personal gratis:</strong> un bolso o mochila de hasta 40 × 30 × 15 cm bajo el asiento, en todas las aerolíneas.</li>
<li><strong>Maleta de cabina:</strong> no pasa a ser gratis. Las aerolíneas pueden seguir vendiendo tarifas sin ella, pero el precio debe mostrar claramente lo que cuesta.</li>
<li><strong>Vuelta garantizada:</strong> la aerolínea ya no podrá anularte la vuelta por no haber cogido la ida.</li>
<li><strong>Bonos:</strong> solo si tú los aceptas; si no los usas, te tienen que devolver el dinero.</li>
<li><strong>Más derechos al recolocarte:</strong> reglas más estrictas para llevarte a destino tras una cancelación o una conexión perdida, y más información durante las esperas en pista.</li></ul>
<p>Hay detalles que conviene leer en el texto definitivo antes de dar nada por hecho, como los nuevos plazos para presentar la reclamación. Iremos actualizando esta página.</p>
<h2>Y estas Navidades, ¿qué vale?</h2>
<p>La norma actual, el <a href="{R261['es']}" rel="noopener">Reglamento (CE) 261/2004</a>: si tu vuelo llega 3 horas o más tarde o te lo cancelan con menos de 14 días de aviso, pueden corresponderte 250, 400 o 600 € por pasajero, además del reembolso o un vuelo alternativo y comida y hotel mientras esperas. <a href="/">Calcula gratis cuánto te corresponde</a> o mira las <a href="/huelgas-vuelos-navidad/">huelgas de Navidad</a> y las <a href="/medidas-equipaje-de-mano/">medidas del equipaje de mano de cada aerolínea</a>.</p>""",
   "faq": [
    ("¿Las nuevas normas de vuelos ya están en vigor?", "Ya son ley (Reglamento (UE) 2026/2202, publicado el 2 de octubre de 2026), pero se aplican desde el 23 de octubre de 2027. Hasta entonces rige el Reglamento 261/2004."),
    ("¿La maleta de cabina será gratis desde 2027?", "No. Lo que será gratis en todas las aerolíneas es un objeto personal de hasta 40 × 30 × 15 cm bajo el asiento. La maleta de cabina se podrá seguir cobrando, aunque el precio tendrá que mostrarse con claridad."),
    ("¿Bajan las compensaciones por retraso?", "No. Se mantienen 250, 400 y 600 € según la distancia, a partir de 3 horas de retraso en la llegada."),
   ],
  },
  "en": {
   "title": "New EU air passenger rules 2027: what changes and what doesn't",
   "desc": "The EU has reformed air passenger rights (Regulation 2026/2202), applying from 23 October 2027. What changes, what stays the same and what applies now.",
   "h1": "New EU flight rules: what changes in 2027 and what applies this Christmas",
   "lead": "The reform of EU air passenger rights is now law: Regulation (EU) 2026/2202, published in the EU Official Journal on 2 October 2026. But it only applies from 23 October 2027. Until then, including this Christmas, Regulation 261/2004 still applies.",
   "body": f"""<h2>Key dates</h2>
<ul><li><strong>7 July 2026:</strong> the European Parliament approves the text (<a href="{EP_TEXT['en']}" rel="noopener">resolution P10_TA(2026)0238</a>).</li>
<li><strong>2 October 2026:</strong> published in the EU Official Journal as Regulation (EU) 2026/2202.</li>
<li><strong>23 October 2027:</strong> it starts to apply (<a href="{EP_TRAIN}" rel="noopener">European Parliament legislative train</a>).</li></ul>
<h2>What stays the same</h2>
<ul><li><strong>Compensation from a 3-hour delay:</strong> the 3-hour threshold is kept. Member states had proposed 4 or 6 hours; that was dropped.</li>
<li><strong>Amounts:</strong> €250 up to 1,500 km, €400 for 1,500–3,500 km and €600 above 3,500 km. On the longest flights the airline may pay half if you arrive less than 4 hours late, as now.</li>
<li><strong>Cancellations with under 14 days' notice and denied boarding:</strong> the same amounts.</li>
<li><strong>Extraordinary circumstances:</strong> if the cause is outside the airline's control (bad weather, air traffic control…) there's no compensation, but care still applies, and the airline has to prove it.</li></ul>
<h2>What changes from 23 October 2027</h2>
<ul><li><strong>Free personal item:</strong> a bag or backpack up to 40 × 30 × 15 cm under the seat, on every airline.</li>
<li><strong>Cabin bag:</strong> it does not become free. Airlines can still sell fares without one, but prices must show clearly what it costs.</li>
<li><strong>Return flight protected:</strong> airlines can no longer cancel your return because you missed the outbound.</li>
<li><strong>Vouchers:</strong> only if you accept them; if you don't use them, you get your money back.</li>
<li><strong>Stronger rerouting rights:</strong> stricter rules for getting you to your destination after a cancellation or missed connection, and more information during tarmac delays.</li></ul>
<p>Some details, such as new deadlines for filing a claim, are best read in the final text before relying on them. We'll keep this page updated.</p>
<h2>And this Christmas?</h2>
<p>The current rules apply: <a href="{R261['en']}" rel="noopener">Regulation (EC) 261/2004</a>. If your flight arrives 3+ hours late or is cancelled with less than 14 days' notice, you may be owed €250, €400 or €600 per passenger, plus a refund or new flight and meals and a hotel while you wait. <a href="/en/">Check for free what you're owed</a>, or see the <a href="/en/christmas-flight-strikes/">Christmas strikes</a> and <a href="/en/cabin-bag-size-by-airline/">cabin bag sizes by airline</a>.</p>""",
   "faq": [
    ("Are the new EU flight rules already in force?", "They are law (Regulation (EU) 2026/2202, published on 2 October 2026) but apply from 23 October 2027. Until then, Regulation 261/2004 applies."),
    ("Will cabin bags be free from 2027?", "No. What becomes free on every airline is a personal item up to 40 × 30 × 15 cm under the seat. Airlines can still charge for a cabin bag, but must show the price clearly."),
    ("Is delay compensation being cut?", "No. It stays at €250, €400 and €600 depending on distance, from a 3-hour arrival delay."),
   ],
  },
 },
 {"paths": {"es": "/medidas-equipaje-de-mano/", "en": "/en/cabin-bag-size-by-airline/"},
  "es": {
   "title": "Medidas del equipaje de mano por aerolínea (noviembre 2026)",
   "desc": "Medidas del bolso gratis y de la maleta de cabina en Ryanair, Vueling, Iberia, Air Europa, easyJet y Volotea, comprobadas en su web, y comprobador gratis.",
   "h1": "Medidas del equipaje de mano por aerolínea: ¿cabe tu maleta?",
   "lead": "Antes de volar en Navidad, comprueba qué puedes llevar gratis en cabina. Hemos revisado una por una las medidas en la web oficial de cada aerolínea el 16 de noviembre de 2026. Las medidas incluyen asas y ruedas.",
   "body": f"""<h2>Comprueba si cabe tu maleta</h2>
{bag_checker('es')}
<h2>Tabla de medidas por aerolínea</h2>
{bag_table('es')}
<p>El enlace de cada aerolínea lleva a su página oficial de equipaje. Las condiciones pueden cambiar: revisa siempre tu reserva antes de volar.</p>
<h2>Lo que conviene saber</h2>
<ul><li><strong>El bolso bajo el asiento es gratis en todas</strong>, pero sus medidas no son iguales: easyJet admite 45 × 36 × 20 cm; Iberia y Air Europa, 40 × 30 × 15 cm.</li>
<li><strong>Iberia y Air Europa incluyen la maleta de cabina de 10 kg</strong> en su tarifa turista. En Ryanair, Vueling (tarifa básica), easyJet y Volotea normalmente se paga aparte.</li>
<li><strong>Pagar en la puerta sale caro:</strong> por ejemplo, Volotea indica 65 € por pieza y trayecto si llevas la maleta a cabina sin haberla contratado.</li>
<li><strong>Con el avión lleno</strong>, la aerolínea puede mandar tu maleta a la bodega sin coste.</li></ul>
<h2>¿Cambiará en 2027?</h2>
<p>Sí, en parte. Con la reforma europea, desde el 23 de octubre de 2027 todas las aerolíneas tendrán que dejar llevar gratis un objeto personal de hasta 40 × 30 × 15 cm, pero la maleta de cabina se podrá seguir cobrando. Lo explicamos en <a href="/nuevas-normas-vuelos-2027/">nuevas normas de vuelos 2027</a>.</p>
<h2>Si tu maleta se pierde o llega tarde</h2>
<p>Tienes 7 días para reclamar los daños de una maleta facturada y 21 días si llega con retraso. Lo explicamos en <a href="/equipaje-perdido-retrasado/">equipaje perdido o retrasado</a>.</p>""",
   "faq": [
    ("¿Cuánto mide la maleta gratis de Ryanair?", "40 × 30 × 20 cm y debe caber bajo el asiento delantero. La maleta de cabina de 10 kg (55 × 40 × 20 cm) va con la opción de prioridad, que es de pago."),
    ("¿Qué aerolíneas incluyen la maleta de cabina de 10 kg?", "Entre las que hemos revisado, Iberia la incluye en todas sus tarifas y Air Europa en clase turista. En Ryanair, Vueling (tarifa básica), easyJet y Volotea normalmente se paga aparte."),
    ("¿Las medidas incluyen las ruedas y las asas?", "Sí. Todas las aerolíneas de la tabla miden la pieza completa, con asas, ruedas y bolsillos."),
   ],
  },
  "en": {
   "title": "Cabin bag size by airline (November 2026)",
   "desc": "Free under-seat bag and cabin bag sizes for Ryanair, Vueling, Iberia, Air Europa, easyJet and Volotea, checked on their websites, plus a free size checker.",
   "h1": "Cabin bag size by airline: will your bag fit?",
   "lead": "Before you fly this Christmas, check what you can take on board for free. We checked each airline's official website on 16 November 2026. Sizes include handles and wheels.",
   "body": f"""<h2>Check whether your bag fits</h2>
{bag_checker('en')}
<h2>Sizes by airline</h2>
{bag_table('en')}
<p>Each airline name links to its official baggage page. Rules can change: always check your booking before you fly.</p>
<h2>Worth knowing</h2>
<ul><li><strong>The under-seat bag is free on all of them</strong>, but sizes differ: easyJet allows 45 × 36 × 20 cm; Iberia and Air Europa 40 × 30 × 15 cm.</li>
<li><strong>Iberia and Air Europa include a 10 kg cabin bag</strong> in economy. On Ryanair, Vueling (basic fare), easyJet and Volotea it is usually paid separately.</li>
<li><strong>Paying at the gate is expensive:</strong> for example, Volotea charges €65 per bag per flight if you bring an unbooked cabin bag.</li>
<li><strong>On full flights</strong>, the airline may put your cabin bag in the hold free of charge.</li></ul>
<h2>Will it change in 2027?</h2>
<p>Partly. Under the EU reform, from 23 October 2027 every airline must let you bring a free personal item up to 40 × 30 × 15 cm, but cabin bags can still be charged. See <a href="/en/new-eu-air-passenger-rules-2027/">new EU air passenger rules 2027</a>.</p>
<h2>If your bag is lost or delayed</h2>
<p>You have 7 days to claim for a damaged checked bag and 21 days if it arrives late. See <a href="/en/lost-delayed-baggage-compensation/">lost or delayed baggage</a>.</p>""",
   "faq": [
    ("What size is Ryanair's free bag?", "40 × 30 × 20 cm, and it must fit under the seat in front. The 10 kg cabin bag (55 × 40 × 20 cm) comes with the paid Priority option."),
    ("Which airlines include a 10 kg cabin bag?", "Of those we checked, Iberia includes it on all fares and Air Europa in economy. On Ryanair, Vueling (basic fare), easyJet and Volotea it is usually paid separately."),
    ("Do the sizes include wheels and handles?", "Yes. All airlines in the table measure the whole bag, including handles, wheels and pockets."),
   ],
  },
 },
 {"paths": {"es": "/vuelo-adelantado-cambio-horario/", "en": "/en/flight-rescheduled-brought-forward-compensation/"},
  "es": {
   "title": "Me han adelantado el vuelo: ¿tengo derecho a compensación?",
   "desc": "Si la aerolínea adelanta tu vuelo más de una hora, la justicia europea lo trata como una cancelación: cuándo te corresponden 250–600 € y qué puedes pedir.",
   "h1": "Vuelo adelantado o cambio de horario: qué te corresponde",
   "lead": "En invierno las aerolíneas cambian muchos horarios. Si te adelantan el vuelo más de una hora, el Tribunal de Justicia de la UE considera que es una cancelación (sentencia de 21 de diciembre de 2021). Y una cancelación con poco aviso puede dar derecho a 250–600 € por pasajero.",
   "body": f"""<h2>La regla: adelanto de más de una hora = cancelación</h2>
<p>El <a href="{CURIA_2021}" rel="noopener">Tribunal de Justicia de la UE</a> (asuntos acumulados C-146/20, C-188/20, C-196/20 y C-270/20, y asuntos C-263/20 y C-395/20, de 21 de diciembre de 2021) decidió que un vuelo adelantado más de una hora se considera cancelado. A partir de ahí se aplican las reglas de las cancelaciones del <a href="{R261['es']}" rel="noopener">Reglamento 261/2004</a>.</p>
<h2>¿Me pagan? Depende de cuándo te avisaron</h2>
{TSTYLE}<div class="tbl"><table class="bg-t"><tr><th>Te avisaron…</th><th>¿Compensación?</th></tr>
<tr><td>14 días o más antes del vuelo</td><td>No</td></tr>
<tr><td>Entre 7 y 13 días antes</td><td>Sí, salvo que el vuelo nuevo salga como mucho 2 h antes y llegue menos de 4 h después del original</td></tr>
<tr><td>Menos de 7 días antes</td><td>Sí, salvo que el vuelo nuevo salga como mucho 1 h antes y llegue menos de 2 h después del original</td></tr></table></div>
<p>Fuente: art. 5.1.c del Reglamento 261/2004. Los importes son los de siempre: 250 €, 400 € o 600 € según la distancia.</p>
<h2>Ejemplo</h2>
<p>Caso hipotético: tienes un Madrid–Tenerife (unos 1.750 km) a las 18:00 y, 5 días antes, la aerolínea lo adelanta a las 16:00. Es un adelanto de 2 horas con menos de 7 días de aviso, así que se trata como una cancelación: pueden corresponderte 400 € por pasajero.</p>
<h2>Siempre puedes elegir</h2>
<ul><li><strong>Reembolso del billete</strong> en 7 días si el nuevo horario no te sirve (art. 8).</li>
<li><strong>Otro vuelo</strong> lo antes posible o en la fecha que te venga bien.</li>
<li>Guarda el correo o el aviso del cambio, con su fecha: es la prueba de cuándo te avisaron.</li></ul>
<h2>¿Y si me lo retrasan?</h2>
<p>Si el cambio es a una hora más tarde, lo que cuenta es a qué hora llegas comparado con el horario de tu billete. Si es un cambio importante y no te sirve, puedes pedir el reembolso. <a href="/">Introduce los datos de tu vuelo</a> y te decimos si te corresponde algo, o lee <a href="/vuelo-cancelado-que-hacer/">qué hacer si te cancelan el vuelo</a>.</p>""",
   "faq": [
    ("¿Me compensan si adelantan mi vuelo?", "Si lo adelantan más de una hora, el TJUE lo trata como una cancelación. Si te avisaron con menos de 14 días y el nuevo horario no cumple los márgenes del art. 5.1.c, pueden corresponderte 250–600 € por pasajero."),
    ("¿Puedo pedir el reembolso si cambian el horario?", "Si el cambio equivale a una cancelación, sí: puedes elegir el reembolso del billete en 7 días o un vuelo alternativo."),
    ("¿Qué pruebas necesito?", "El correo o el SMS de la aerolínea con el cambio y su fecha, y la confirmación de tu reserva original con el horario inicial."),
   ],
  },
  "en": {
   "title": "Flight brought forward? When you're owed compensation",
   "desc": "If your airline brings your flight forward by more than an hour, EU case law treats it as a cancellation: when you're owed €250–600 and what you can ask for.",
   "h1": "Flight brought forward or rescheduled: what you're owed",
   "lead": "Airlines change a lot of schedules in winter. If your flight is brought forward by more than an hour, the EU Court of Justice treats it as a cancellation (ruling of 21 December 2021). And a short-notice cancellation can mean €250–600 per passenger.",
   "body": f"""<h2>The rule: more than one hour earlier = cancellation</h2>
<p>The <a href="{CURIA_2021}" rel="noopener">EU Court of Justice</a> (joined cases C-146/20, C-188/20, C-196/20 and C-270/20, and cases C-263/20 and C-395/20, 21 December 2021) ruled that a flight brought forward by more than one hour counts as cancelled. The cancellation rules of <a href="{R261['en']}" rel="noopener">Regulation 261/2004</a> then apply.</p>
<h2>Will I be paid? It depends on when you were told</h2>
{TSTYLE}<div class="tbl"><table class="bg-t"><tr><th>You were told…</th><th>Compensation?</th></tr>
<tr><td>14 days or more before the flight</td><td>No</td></tr>
<tr><td>7 to 13 days before</td><td>Yes, unless the new flight leaves no more than 2 h earlier and arrives less than 4 h later than the original</td></tr>
<tr><td>Less than 7 days before</td><td>Yes, unless the new flight leaves no more than 1 h earlier and arrives less than 2 h later than the original</td></tr></table></div>
<p>Source: Article 5(1)(c) of Regulation 261/2004. The usual amounts apply: €250, €400 or €600 depending on distance.</p>
<h2>Example</h2>
<p>Hypothetical case: you're booked Madrid–Tenerife (about 1,750 km) at 18:00 and, 5 days before, the airline moves it to 16:00. That's 2 hours earlier with under 7 days' notice, so it's treated as a cancellation: you may be owed €400 per passenger.</p>
<h2>You can always choose</h2>
<ul><li><strong>A refund</strong> within 7 days if the new time doesn't work for you (Art. 8).</li>
<li><strong>Another flight</strong> as soon as possible or on a date that suits you.</li>
<li>Keep the email or notice of the change, with its date: it proves when you were told.</li></ul>
<h2>What if it's moved later?</h2>
<p>If the flight is moved later, what counts is your arrival time compared with your original booking. If it's a major change that doesn't work for you, you can ask for a refund. <a href="/en/">Enter your flight</a> and we'll tell you if you're owed anything, or read <a href="/en/flight-cancelled-what-to-do/">what to do if your flight is cancelled</a>.</p>""",
   "faq": [
    ("Am I compensated if my flight is brought forward?", "If it's more than an hour earlier, the CJEU treats it as a cancellation. If you were told less than 14 days before and the new times fall outside the Article 5(1)(c) margins, you may be owed €250–600 per passenger."),
    ("Can I get a refund if the schedule changes?", "If the change amounts to a cancellation, yes: you can choose a refund within 7 days or an alternative flight."),
    ("What evidence do I need?", "The airline's email or text with the change and its date, and your original booking confirmation showing the original times."),
   ],
  },
 },
 {"paths": {"es": "/vuelo-cancelado-estados-unidos/", "en": "/en/us-flight-cancelled-eu261-compensation/"},
  "es": {
   "title": "Vuelo cancelado en Estados Unidos: qué te corresponde (UE y EE. UU.)",
   "desc": "Vuelo a o desde Nueva York u otra ciudad de EE. UU. cancelado o retrasado: cuándo se aplica el reglamento europeo (hasta 600 €) y cuándo solo el reembolso.",
   "h1": "Vuelo cancelado o retrasado en Estados Unidos: qué te corresponde",
   "lead": "Las cancelaciones masivas en Estados Unidos también dejan en tierra a pasajeros que vuelan desde o hacia España. Lo que te corresponde depende de dos cosas: desde dónde sale el vuelo y qué aerolínea lo opera.",
   "body": f"""<h2>¿Se aplica el reglamento europeo a tu vuelo?</h2>
{TSTYLE}<div class="tbl"><table class="bg-t"><tr><th>Tu vuelo</th><th>¿Reglamento 261/2004?</th></tr>
<tr><td>Sale de España o de otro país de la UE hacia EE. UU. (cualquier aerolínea)</td><td>Sí</td></tr>
<tr><td>Sale de EE. UU. hacia la UE con una aerolínea europea (Iberia, Air Europa, Level, Air France, Lufthansa…)</td><td>Sí</td></tr>
<tr><td>Sale de EE. UU. hacia la UE con una aerolínea no europea (American, Delta, United…)</td><td>No: se aplican las normas de EE. UU.</td></tr>
<tr><td>Vuelo interno dentro de EE. UU.</td><td>No, aunque lo hayas comprado en España</td></tr></table></div>
<p>Fuente: art. 3.1 del <a href="{R261["es"]}" rel="noopener">Reglamento (CE) 261/2004</a>. Si el vuelo cancelado forma parte de una misma reserva con salida en la UE, cuenta el viaje entero hasta el destino final.</p>
<h2>Si se aplica el reglamento europeo</h2>
<ul><li><strong>Siempre</strong>: puedes elegir entre el reembolso del billete en 7 días o otro vuelo lo antes posible (art. 8), y la aerolínea te debe comida, bebida y hotel si tienes que esperar (art. 9).</li>
<li><strong>Compensación</strong>: en un vuelo de más de 3.500 km, como Madrid–Nueva York, pueden corresponderte <strong>600 €</strong> por pasajero si te cancelan con menos de 14 días de aviso o llegas con más de 3 horas de retraso (300 € si te recolocan y llegas con menos de 4 horas de retraso, art. 7.2).</li>
<li><strong>Excepción</strong>: si la causa es una tormenta, una nevada o un cierre ordenado por el control aéreo de EE. UU. (la FAA), normalmente es una <a href="/circunstancias-extraordinarias-vuelo/">circunstancia extraordinaria</a> y no hay compensación. El reembolso o el vuelo alternativo y la asistencia te los deben igualmente.</li></ul>
<h2>Si se aplican solo las normas de EE. UU.</h2>
<p>El Departamento de Transporte de EE. UU. obliga a las aerolíneas a <a href="{DOT_REFUND}" rel="noopener">devolver automáticamente el dinero</a> si cancelan el vuelo o lo cambian de forma importante (más de 3 horas en vuelos internos o más de 6 en internacionales) y no aceptas la alternativa que te ofrecen. La devolución es a tu forma de pago original. Lo que no existe en EE. UU. es una compensación fija como la europea: comidas u hotel dependen de la política de cada aerolínea.</p>
<h2>Ejemplo</h2>
<p>Caso hipotético: vuelas Nueva York–Madrid con Iberia y te cancelan el vuelo el mismo día por una avería del avión. Se aplica el reglamento europeo porque Iberia es una aerolínea de la UE: tienes derecho a otro vuelo o al reembolso, a hotel y comida mientras esperas, y normalmente a 600 €. Si el mismo vuelo fuese con una aerolínea estadounidense, te correspondería el reembolso, pero no los 600 €.</p>
<h2>Qué hacer</h2>
<ol><li>Guarda la tarjeta de embarque, el aviso de cancelación y los tickets de lo que pagues.</li>
<li>Pide por escrito el motivo de la cancelación.</li>
<li>Si tu vuelo entra en el reglamento europeo, <a href="/">calcula gratis cuánto te corresponde</a> y genera la carta para reclamar tú mismo.</li></ol>""",
   "faq": [
    ("¿Me compensan si me cancelan un vuelo Nueva York–Madrid?", "Si lo opera una aerolínea europea, se aplica el reglamento 261/2004 y pueden corresponderte 600 € por pasajero, salvo circunstancias extraordinarias como una tormenta o un cierre del control aéreo. Si lo opera una aerolínea de EE. UU., solo tienes derecho al reembolso según las normas de EE. UU."),
    ("¿Y si el vuelo sale de Madrid hacia Nueva York?", "Se aplica siempre el reglamento europeo, sea cual sea la aerolínea, porque el vuelo sale de la UE."),
    ("¿Un cierre de la FAA da derecho a compensación?", "Normalmente no: un cierre decidido por el control aéreo es una circunstancia extraordinaria. Pero si tu vuelo entra en el reglamento europeo, te siguen debiendo el reembolso o un vuelo alternativo y la asistencia mientras esperas."),
    ("¿Y si el retraso o la cancelación se debe a una caída informática de la aerolínea?", "Si tu vuelo entra en el reglamento europeo, un fallo de los propios sistemas informáticos de la aerolínea forma parte de su actividad normal y no suele considerarse una circunstancia extraordinaria: si llegas con 3 horas o más de retraso o te cancelan con menos de 14 días de aviso, normalmente te corresponde la compensación. Distinto es si el fallo es del control aéreo (la FAA), que normalmente sí lo es."),
   ],
  },
  "en": {
   "title": "US flight cancelled: what you're owed (EU261 and US rules)",
   "desc": "Flight to or from New York or another US city cancelled or delayed: when EU261 applies (up to €600) and when you only get a refund under US rules.",
   "h1": "Flight cancelled or delayed in the US: what you're owed",
   "lead": "Mass cancellations in the US also strand passengers flying to and from Europe. What you're owed depends on two things: where the flight departs from and which airline operates it.",
   "body": f"""<h2>Does EU261 apply to your flight?</h2>
{TSTYLE}<div class="tbl"><table class="bg-t"><tr><th>Your flight</th><th>EU Regulation 261/2004?</th></tr>
<tr><td>Departs Spain or another EU country to the US (any airline)</td><td>Yes</td></tr>
<tr><td>Departs the US to the EU on a European airline (Iberia, Air Europa, Level, Air France, Lufthansa…)</td><td>Yes</td></tr>
<tr><td>Departs the US to the EU on a non-EU airline (American, Delta, United…)</td><td>No: US rules apply</td></tr>
<tr><td>Domestic flight within the US</td><td>No, even if you booked it in Europe</td></tr></table></div>
<p>Source: Article 3(1) of <a href="{R261["en"]}" rel="noopener">Regulation (EC) 261/2004</a>. If the cancelled flight is part of a single booking departing the EU, the whole journey to the final destination counts.</p>
<h2>If EU261 applies</h2>
<ul><li><strong>Always</strong>: you can choose a refund within 7 days or another flight as soon as possible (Art. 8), and the airline owes you meals, drinks and a hotel if you have to wait (Art. 9).</li>
<li><strong>Compensation</strong>: on a flight over 3,500 km, such as Madrid–New York, you may be owed <strong>€600</strong> per passenger if it's cancelled with less than 14 days' notice or you arrive more than 3 hours late (€300 if you're rerouted and arrive less than 4 hours late, Art. 7(2)).</li>
<li><strong>Exception</strong>: storms, snow or a ground stop ordered by US air traffic control (the FAA) are normally <a href="/en/extraordinary-circumstances-flight-delay/">extraordinary circumstances</a>, so no compensation. The refund or rerouting and the care are still owed.</li></ul>
<h2>If only US rules apply</h2>
<p>The US Department of Transportation requires airlines to <a href="{DOT_REFUND}" rel="noopener">refund you automatically</a> if they cancel your flight or change it significantly (more than 3 hours on domestic flights or more than 6 on international ones) and you don't accept the alternative offered. The refund goes back to your original form of payment. What US rules don't have is fixed compensation like the EU's: meals or hotels depend on each airline's policy.</p>
<h2>Example</h2>
<p>Hypothetical case: you fly New York–Madrid with Iberia and the flight is cancelled on the day because of a technical fault. EU261 applies because Iberia is an EU airline: you're entitled to another flight or a refund, a hotel and meals while you wait, and normally €600. If the same flight were with a US airline, you'd get a refund but not the €600.</p>
<h2>What to do</h2>
<ol><li>Keep your boarding pass, the cancellation notice and receipts for anything you pay for.</li>
<li>Ask the airline in writing for the reason for the cancellation.</li>
<li>If your flight is covered by EU261, <a href="/en/">check for free what you're owed</a> and generate a letter to claim yourself.</li></ol>""",
   "faq": [
    ("Am I compensated if my New York–Madrid flight is cancelled?", "If a European airline operates it, EU261 applies and you may be owed €600 per passenger, unless there are extraordinary circumstances such as a storm or an air traffic control ground stop. If a US airline operates it, you're only entitled to a refund under US rules."),
    ("What if the flight departs Madrid for New York?", "EU261 always applies, whatever the airline, because the flight departs the EU."),
    ("Does an FAA ground stop mean compensation?", "Normally not: a stop ordered by air traffic control is an extraordinary circumstance. But if your flight is covered by EU261, you're still owed a refund or rerouting and care while you wait."),
    ("What if the delay or cancellation is caused by an airline IT outage?", "If your flight is covered by EU261, a failure of the airline's own IT systems is part of its normal operations and is rarely treated as an extraordinary circumstance: if you arrive 3 hours or more late, or the flight is cancelled with less than 14 days' notice, compensation is normally due. It's different if the failure is in air traffic control (the FAA), which normally is extraordinary."),
   ],
  },
 },
 {"paths": {"es": "/aerolinea-deja-de-volar-quiebra/", "en": "/en/airline-stops-flying-bankruptcy/"},
  "es": {
   "title": "Aerolínea que deja de volar o en quiebra: qué te corresponde",
   "desc": "Tu aerolínea quiebra o cancela sus vuelos, como Norse Atlantic (plazo: 4 de enero), Plus Ultra o Fly2Galicia: reembolso, compensación y cómo reclamar.",
   "h1": "Tu aerolínea deja de volar o entra en quiebra: qué te corresponde",
   "lead": "Cuando una aerolínea suspende sus vuelos por problemas económicos, como ha ocurrido con Plus Ultra en noviembre de 2026, miles de pasajeros se quedan con un billete que no se va a volar. Tus derechos no desaparecen: un vuelo que no se opera es una cancelación, y el Reglamento 261/2004 sigue aplicándose. Lo que cambia es lo difícil que puede ser cobrar.",
   "body": f"""<h2>Qué te corresponde</h2>
<ul><li><strong>Reembolso u otro vuelo</strong>: si tu vuelo sale de la UE, o llega a la UE con una aerolínea europea (como Plus Ultra), tienes derecho a elegir entre el reembolso del billete en 7 días o un transporte alternativo hasta tu destino lo antes posible (arts. 5 y 8 del <a href="{R261["es"]}" rel="noopener">Reglamento (CE) 261/2004</a>).</li>
<li><strong>Asistencia</strong>: si estás esperando un vuelo alternativo, la aerolínea te debe comida, bebida y, si hace falta, hotel y traslados (art. 9).</li>
<li><strong>Compensación</strong>: si te avisan con menos de 14 días de antelación, pueden corresponderte 250, 400 o 600 € por pasajero según la distancia (art. 7), salvo que la aerolínea demuestre circunstancias extraordinarias.</li></ul>
<h2>El problema: cobrar a una aerolínea en crisis</h2>
<p>Si la aerolínea no paga, tu reembolso o tu compensación pasa a ser una deuda más de la empresa. Si se declara el concurso de acreedores, se publica en el BOE: vigila ese anuncio, porque abre el plazo para comunicar tu crédito a la administración concursal. Cuanto antes reclames por escrito, mejor documentado estará.</p>
<h2>Qué hacer, paso a paso</h2>
<ol><li><strong>Guarda todo</strong>: reserva, billete, tarjeta de embarque, el aviso de cancelación y los tickets de lo que pagues (hotel, comida, otro billete).</li>
<li><strong>Reclama por escrito a la aerolínea</strong> el reembolso o el vuelo alternativo, y la compensación si te avisaron con menos de 14 días. <a href="/">Calcula gratis cuánto te corresponde</a> y genera la carta.</li>
<li><strong>Si compraste en una agencia o en un paquete</strong> (vuelo más hotel), reclama también a la agencia u organizador del viaje.</li>
<li><strong>Si pagaste con tarjeta</strong>, pregunta a tu banco si puede retroceder el cargo de un servicio que no se ha prestado.</li>
<li><strong>Si en un mes no te responden</strong> o no estás de acuerdo, puedes reclamar gratis ante la <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">Agencia Estatal de Seguridad Aérea (AESA)</a>.</li></ol>
<h2>Norse Atlantic: reclama antes del 4 de enero de 2027</h2>
<p>La aerolínea noruega Norse Atlantic Airways AS está en quiebra y todos sus vuelos están cancelados. Si tenías un billete, el plazo para presentar tu reclamación en la quiebra termina el <strong>4 de enero de 2027</strong>, según la <a href="https://www.luftfartstilsynet.no/om-oss/nyheter/nyheter-2026/berort-av-norse-sin-konkurs/" rel="noopener">autoridad noruega de aviación civil (Luftfartstilsynet)</a> y la <a href="https://www.konsumentverket.se/fragor-och-svar/3282388/norse-atlantic-airways-har-gatt-i-konkurs-vad-har-jag-ratt-till/" rel="noopener">agencia sueca de consumo (Konsumentverket)</a>.</p>
<ul><li><strong>Si pagaste con tarjeta</strong>, pide el reembolso a tu banco cuanto antes. La autoridad noruega recomienda avisar al emisor de la tarjeta lo antes posible.</li>
<li><strong>Presenta tu reclamación al administrador concursal</strong> por correo electrónico, en norse@rosom.no, a más tardar el 4 de enero. Adjunta la reserva y los justificantes de pago.</li>
<li><strong>Si era un viaje combinado</strong> (vuelo más hotel), dirígete al organizador del viaje.</li>
<li><strong>No hay garantía de cobro</strong>: la autoridad noruega advierte de que no puede asegurar la devolución. Por eso conviene intentar primero la vía de la tarjeta, sin dejar pasar el plazo.</li></ul>
<h2>Fly2Galicia: sin vuelos y sin fecha de inicio (a 17 de diciembre de 2026)</h2>
<p>Fly2Galicia canceló el 1 de diciembre todos sus vuelos desde Santiago hasta el día 20, horas antes del primero. El 17 de diciembre descartó empezar el día 20 porque no tiene aviones y, según la agencia EFE, no ha dado una fecha nueva. Vendía ocho rutas: Alicante, Granada, Zaragoza, Bruselas, Milán-Malpensa, Múnich, Praga y Venecia.</p>
<ul><li><strong>Si tu vuelo está cancelado</strong>, tienes derecho a elegir entre el reembolso o un transporte alternativo. Pídelo por escrito ya: la empresa dice que informará de los trámites y los plazos, pero no los ha publicado.</li>
<li><strong>Si vuelas más adelante</strong>, pide por escrito que te confirmen si tu vuelo se va a operar y con qué aerolínea. No des el viaje por hecho, y no renuncies a tu billete sin que te confirmen antes el reembolso.</li>
<li><strong>Compensación</strong>: puede corresponderte si te avisaron con menos de 14 días. Cobrarla puede ser más difícil: el Reglamento 261/2004 se dirige a la aerolínea que opera el vuelo, y Fly2Galicia vende los billetes pero no es una aerolínea, según recogió la prensa de AESA en agosto. Reclama a la empresa que te vendió el billete y, si la conoces, también a la aerolínea prevista.</li>
<li><strong>Dónde reclamar si no responden</strong>: en los servicios de <a href="https://consumo.xunta.gal/" rel="noopener">consumo de la Xunta de Galicia</a> o los de tu comunidad, y ante <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">AESA</a>. Si pagaste con tarjeta, pregunta también a tu banco.</li></ul>
<h2>Ejemplo</h2>
<p>Caso hipotético: tienes un Madrid–Lima para dentro de una semana y la aerolínea anuncia que deja de volar. Tienes derecho a elegir entre el reembolso o que te lleven a Lima lo antes posible, a asistencia mientras esperas y, como te avisan con menos de 14 días y el vuelo supera los 3.500 km, a reclamar 600 € por pasajero. Si la aerolínea no te ofrece alternativa y compras otro billete por tu cuenta, guarda el justificante: normalmente puedes reclamar su coste.</p>""",
   "faq": [
    ("¿Me devuelven el dinero si mi aerolínea deja de volar?", "Tienes derecho al reembolso en 7 días o a un vuelo alternativo según el Reglamento 261/2004. Si la aerolínea no paga, reclama por escrito, pregunta a tu banco por el contracargo si pagaste con tarjeta y, si se declara el concurso de acreedores, comunica tu crédito a la administración concursal."),
    ("¿También me corresponde compensación?", "Si te avisan con menos de 14 días y no hay circunstancias extraordinarias, pueden corresponderte 250, 400 o 600 € por pasajero según la distancia. Cobrarla depende de la situación de la aerolínea."),
    ("¿Y si el billete lo compré en una agencia?", "Reclama también a la agencia. Si era un viaje combinado (vuelo más hotel, por ejemplo), el organizador del viaje responde de que se preste."),
    ("¿Qué pasa con mi vuelo de Fly2Galicia?", "A 17 de diciembre de 2026 Fly2Galicia no vuela: canceló todos sus vuelos desde Santiago hasta el 20 de diciembre, ha descartado empezar ese día por falta de aviones y no ha dado una fecha nueva. Si tu vuelo está cancelado, tienes derecho a elegir entre el reembolso o un transporte alternativo. Pídelo por escrito a la empresa, guarda todo y, si no responde, acude a los servicios de consumo de tu comunidad y a AESA."),
    ("¿Qué pasa con mis vuelos de Norse Atlantic?", "Norse Atlantic anunció el 27 de noviembre de 2026 que su filial operadora noruega, Norse Atlantic Airways AS, pedía la quiebra ante el tribunal de Agder: todos sus vuelos están cancelados y ha dejado de vender billetes. Tienes hasta el 4 de enero de 2027 para enviar tu reclamación al administrador concursal (norse@rosom.no), según la autoridad noruega de aviación civil; si pagaste con tarjeta, pide antes a tu banco el contracargo y revisa tu seguro de viaje. Es una aerolínea noruega y Noruega aplica el Reglamento 261/2004 por el Acuerdo EEE: si tu vuelo sale de la UE, de Noruega o del Reino Unido (allí rige la norma británica equivalente), o llega a la UE o a Noruega con Norse, tienes derecho a elegir entre el reembolso en 7 días o un vuelo alternativo y, si te avisan con menos de 14 días, puede corresponderte compensación. Reclama por escrito y guarda todo."),
   ],
  },
  "en": {
   "title": "Airline stops flying or goes bust: what you're owed",
   "desc": "Your airline goes bust or cancels its flights, like Norse Atlantic (claim by 4 January), Plus Ultra or Fly2Galicia: refunds, compensation and how to claim.",
   "h1": "Your airline stops flying or goes bust: what you're owed",
   "lead": "When an airline suspends its flights because of financial trouble, as Plus Ultra did in November 2026, thousands of passengers are left with tickets that won't be flown. Your rights don't disappear: a flight that isn't operated is a cancellation, and Regulation 261/2004 still applies. What changes is how hard it can be to get paid.",
   "body": f"""<h2>What you're owed</h2>
<ul><li><strong>Refund or another flight</strong>: if your flight departs the EU, or arrives in the EU on a European airline (such as Plus Ultra), you can choose between a refund within 7 days or rerouting to your destination as soon as possible (Arts. 5 and 8 of <a href="{R261["en"]}" rel="noopener">Regulation (EC) 261/2004</a>).</li>
<li><strong>Care</strong>: while you wait for an alternative flight, the airline owes you meals, drinks and, if needed, a hotel and transfers (Art. 9).</li>
<li><strong>Compensation</strong>: if you're told less than 14 days in advance, you may be owed €250, €400 or €600 per passenger depending on distance (Art. 7), unless the airline proves extraordinary circumstances.</li></ul>
<h2>The problem: getting paid by an airline in crisis</h2>
<p>If the airline doesn't pay, your refund or compensation becomes one more of the company's debts. If insolvency proceedings are opened in Spain, they are published in the BOE (the Official State Gazette): watch for that notice, because it starts the deadline to submit your claim to the insolvency administrator. The sooner you claim in writing, the better documented it will be.</p>
<h2>What to do, step by step</h2>
<ol><li><strong>Keep everything</strong>: booking, ticket, boarding pass, the cancellation notice and receipts for anything you pay for (hotel, meals, a new ticket).</li>
<li><strong>Claim in writing from the airline</strong> for the refund or rerouting, and compensation if you were told less than 14 days ahead. <a href="/en/">Check for free what you're owed</a> and generate the letter.</li>
<li><strong>If you booked through an agency or as a package</strong> (flight plus hotel), claim from the agency or tour organiser too.</li>
<li><strong>If you paid by card</strong>, ask your bank whether it can reverse the charge for a service that wasn't provided.</li>
<li><strong>If there's no reply within a month</strong> or you disagree, you can complain free of charge to Spain's <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">aviation safety agency (AESA)</a>.</li></ol>
<h2>Norse Atlantic: claim by 4 January 2027</h2>
<p>The Norwegian airline Norse Atlantic Airways AS is bankrupt and all its flights are cancelled. If you had a ticket, the deadline to submit your claim in the bankruptcy is <strong>4 January 2027</strong>, according to the <a href="https://www.luftfartstilsynet.no/om-oss/nyheter/nyheter-2026/berort-av-norse-sin-konkurs/" rel="noopener">Norwegian Civil Aviation Authority (Luftfartstilsynet)</a> and the <a href="https://www.konsumentverket.se/fragor-och-svar/3282388/norse-atlantic-airways-har-gatt-i-konkurs-vad-har-jag-ratt-till/" rel="noopener">Swedish Consumer Agency (Konsumentverket)</a>.</p>
<ul><li><strong>If you paid by card</strong>, ask your bank for a refund right away. The Norwegian authority recommends notifying the card issuer as soon as possible.</li>
<li><strong>Submit your claim to the bankruptcy trustee</strong> by email, at norse@rosom.no, by 4 January at the latest. Attach your booking and proof of payment.</li>
<li><strong>If it was a package</strong> (flight plus hotel), contact the tour organiser.</li>
<li><strong>Payment isn't guaranteed</strong>: the Norwegian authority warns it can't promise you'll get your money back. That's why it makes sense to try your card first, without missing the deadline.</li></ul>
<h2>Fly2Galicia: no flights and no start date (as of 17 December 2026)</h2>
<p>On 1 December Fly2Galicia cancelled all its flights from Santiago de Compostela up to the 20th, hours before the first one. On 17 December it ruled out starting on the 20th because it has no aircraft and, according to the EFE news agency, has given no new date. It was selling eight routes: Alicante, Granada, Zaragoza, Brussels, Milan Malpensa, Munich, Prague and Venice.</p>
<ul><li><strong>If your flight is cancelled</strong>, you can choose between a refund and rerouting. Ask in writing now: the company says it will explain the steps and deadlines, but has not published them.</li>
<li><strong>If you fly later on</strong>, ask for written confirmation of whether your flight will operate and with which airline. Don't count on the trip, and don't give up your ticket until the refund is confirmed.</li>
<li><strong>Compensation</strong>: you may be owed it if you were told less than 14 days ahead. Getting paid may be harder: Regulation 261/2004 is aimed at the airline operating the flight, and Fly2Galicia sells the tickets but is not an airline, as the press reported from Spain's aviation safety agency (AESA) in August. Claim from the company that sold you the ticket and, if you know it, from the planned airline too.</li>
<li><strong>Where to complain if there's no reply</strong>: the <a href="https://consumo.xunta.gal/" rel="noopener">Galician government's consumer service</a> or your own region's, and <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">AESA</a>. If you paid by card, ask your bank too.</li></ul>
<h2>Example</h2>
<p>Hypothetical case: you're booked Madrid–Lima next week and the airline announces it is stopping flights. You can choose a refund or to be taken to Lima as soon as possible, you're owed care while you wait and, because you were told less than 14 days ahead and the flight is over 3,500 km, you can claim €600 per passenger. If the airline offers no alternative and you buy another ticket yourself, keep the receipt: you can normally claim its cost.</p>""",
   "faq": [
    ("Will I get my money back if my airline stops flying?", "You're entitled to a refund within 7 days or an alternative flight under Regulation 261/2004. If the airline doesn't pay, claim in writing, ask your bank about a chargeback if you paid by card and, if insolvency proceedings are opened, submit your claim to the insolvency administrator."),
    ("Am I also owed compensation?", "If you're told less than 14 days ahead and there are no extraordinary circumstances, you may be owed €250, €400 or €600 per passenger depending on distance. Getting paid depends on the airline's situation."),
    ("What if I booked through an agency?", "Claim from the agency too. If it was a package (flight plus hotel, for example), the tour organiser is responsible for the trip being provided."),
    ("What about my Fly2Galicia flight?", "As of 17 December 2026 Fly2Galicia is not flying: it cancelled all its flights from Santiago de Compostela up to 20 December, has ruled out starting that day for lack of aircraft and has given no new date. If your flight is cancelled, you can choose between a refund and rerouting. Ask the company in writing, keep everything and, if there is no reply, go to your regional consumer service and to AESA."),
    ("What about my Norse Atlantic flights?", "On 27 November 2026 Norse Atlantic announced that its Norwegian operating subsidiary, Norse Atlantic Airways AS, was filing for bankruptcy with the Agder District Court: all its flights are cancelled and ticket sales have stopped. You have until 4 January 2027 to send your claim to the bankruptcy trustee (norse@rosom.no), according to the Norwegian Civil Aviation Authority; if you paid by card, ask your bank for a chargeback first and check your travel insurance. It is a Norwegian airline, and Norway applies Regulation 261/2004 under the EEA Agreement: if your flight departs the EU, Norway or the UK (where the equivalent UK rules apply), or arrives in the EU or Norway on Norse, you can choose between a refund within 7 days or an alternative flight and, if you were told less than 14 days ahead, you may be owed compensation. Claim in writing and keep everything."),
   ],
  },
 },
 {"paths": {"es": "/vuelo-cancelado-conflicto-cierre-espacio-aereo/", "en": "/en/flight-cancelled-conflict-airspace-closure/"},
  "es": {
   "title": "Vuelo cancelado por un conflicto o cierre del espacio aéreo",
   "desc": "Tu vuelo se cancela por un conflicto, ataques o cierre del espacio aéreo, como en Cuba o el Golfo: reembolso, otro vuelo, asistencia y cuándo hay compensación.",
   "h1": "Vuelo cancelado por un conflicto o un cierre del espacio aéreo: qué te corresponde",
   "lead": "El 2 de enero de 2027, tras los ataques de Estados Unidos e Israel contra Irán y la respuesta iraní en la región, Israel suspendió todos los vuelos civiles, Irak e Irán cerraron su espacio aéreo y Emiratos Árabes Unidos cerró parte del suyo de forma temporal; el aeropuerto de Dubái informó de vuelos retrasados o cancelados, y Emirates suspendió la facturación de los vuelos con salida de Dubái y canceló decenas de vuelos, según la propia aerolínea y la prensa del Golfo (Gulf News, The National, 2 de enero). Si vuelas a Dubái, Doha, Abu Dabi, Tel Aviv u otro destino de la región, o haces escala allí, consulta el estado de tu vuelo antes de ir al aeropuerto. El 28 de diciembre de 2026, tras el ataque de Estados Unidos en La Habana, la Agencia Europea de Seguridad Aérea (EASA) recomendó a las aerolíneas no volar en el espacio aéreo de Cuba (región de información de vuelo de La Habana) hasta el 4 de enero de 2027, y se han cancelado vuelos entre Europa y Cuba, entre ellos todos los de Air Europa entre Madrid y La Habana del 28 de diciembre al 4 de enero, incluido, según comunicó la aerolínea el 30 de diciembre (AFP). En noviembre de 2026, los ataques en Arabia Saudí y en el Golfo llevaron a varias aerolíneas, también europeas, a suspender rutas a la región durante semanas. Si tu vuelo se cancela por un conflicto armado, por riesgos de seguridad o porque se cierra el espacio aéreo, la aerolínea normalmente no te debe compensación, pero sí el reembolso o un vuelo alternativo y, mientras esperas, asistencia.",
   "body": f"""<h2>Qué te corresponde</h2>
<ul><li><strong>Reembolso u otro vuelo</strong>: si tu vuelo sale de la UE, o llega a la UE con una aerolínea europea, tienes derecho a elegir entre el reembolso del billete en 7 días o un transporte alternativo hasta tu destino lo antes posible, en condiciones de transporte comparables (arts. 5 y 8 del <a href="{R261["es"]}" rel="noopener">Reglamento (CE) 261/2004</a>). Este derecho no depende de la causa de la cancelación.</li>
<li><strong>Asistencia</strong>: si te quedas esperando un vuelo alternativo, la aerolínea te debe comida, bebida y, si hace falta, hotel y traslados (art. 9). Tampoco depende de la causa.</li>
<li><strong>Compensación (250, 400 o 600 €)</strong>: normalmente <strong>no</strong>. El reglamento cita la inestabilidad política y los riesgos de seguridad entre las circunstancias extraordinarias (considerando 14), y la aerolínea queda exenta si demuestra que la cancelación se debe a ellas y que no podía evitarla con medidas razonables (art. 5.3).</li></ul>
<h2>Cuándo sí puede corresponderte compensación</h2>
<ul><li>Si la aerolínea cancela tu vuelo por motivos comerciales (pocas reservas, cambio de programación) aunque el espacio aéreo esté abierto, y te avisa con menos de 14 días de antelación (art. 5.1.c).</li>
<li>Si tu vuelo no pasaba por la zona afectada y la aerolínea lo cancela para recolocar aviones o tripulaciones: debe demostrar que la causa extraordinaria afectó a ese vuelo concreto.</li></ul>
<h2>Si estás fuera de la UE</h2>
<p>El reglamento no protege un vuelo que sale de fuera de la UE con una aerolínea no europea (por ejemplo, una aerolínea del Golfo que vuela hacia España). En ese caso, mira las condiciones de tu billete y las normas del país de salida, y pide a la aerolínea el reembolso o el cambio de vuelo por escrito.</p>
<h2>Qué hacer, paso a paso</h2>
<ol><li><strong>Guarda todo</strong>: reserva, el aviso de cancelación (con su fecha) y los tickets de lo que pagues (hotel, comida, otro billete).</li>
<li><strong>Elige por escrito</strong> entre reembolso y vuelo alternativo. Si la aerolínea no te ofrece alternativa y compras otro billete, reclama después lo que pagaste.</li>
<li><strong>Si te avisaron con menos de 14 días</strong> y crees que la causa no fue el conflicto, <a href="/">calcula gratis cuánto te corresponde</a> y genera la carta.</li>
<li><strong>Si compraste un paquete</strong> (vuelo más hotel), reclama también al organizador del viaje.</li>
<li><strong>Si en un mes no te responden</strong> o no estás de acuerdo, puedes reclamar gratis ante la <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">Agencia Estatal de Seguridad Aérea (AESA)</a>.</li></ol>
<h2>Ejemplo</h2>
<p>Caso hipotético: tienes un vuelo de una aerolínea europea de Fráncfort a Riad y la aerolínea lo cancela por los ataques en la zona. Tienes derecho a elegir entre el reembolso en 7 días o que te lleven a tu destino lo antes posible, y a asistencia mientras esperas. La compensación, en principio, no te corresponde, porque la cancelación se debe a un riesgo de seguridad que la aerolínea no controla.</p>
<p>Consulta también qué son las <a href="/circunstancias-extraordinarias-vuelo/">circunstancias extraordinarias</a> y <a href="/vuelo-cancelado-que-hacer/">qué hacer si te cancelan un vuelo</a>.</p>""",
   "faq": [
    ("¿Me devuelven el dinero si cancelan mi vuelo por una guerra o un cierre del espacio aéreo?", "Sí. Si el vuelo está protegido por el Reglamento 261/2004, tienes derecho a elegir entre el reembolso en 7 días o un vuelo alternativo, sea cual sea la causa de la cancelación."),
    ("¿Tengo derecho a compensación?", "Normalmente no: la inestabilidad política y los riesgos de seguridad son circunstancias extraordinarias. Puede corresponderte si la aerolínea cancela por motivos comerciales y te avisa con menos de 14 días."),
    ("¿Qué pasa si me cancelan un vuelo entre España y Cuba?", "Si sale de España, o sale de Cuba con una aerolínea europea como Air Europa, te protege el Reglamento 261/2004: tienes derecho a elegir entre el reembolso en 7 días o un vuelo alternativo, y a asistencia mientras esperas. La compensación normalmente no te corresponde, porque el cierre por riesgos de seguridad es una circunstancia extraordinaria."),
    ("¿Y si la aerolínea desvía el vuelo y llega tarde?", "Un desvío por un espacio aéreo cerrado también suele ser una circunstancia extraordinaria, así que no da derecho a compensación por retraso, aunque sí a asistencia mientras esperas."),
   ],
  },
  "en": {
   "title": "Flight cancelled due to conflict or airspace closure",
   "desc": "Your flight is cancelled due to conflict, attacks or airspace closure, as in Cuba or the Gulf: refund, rerouting, care and when compensation applies.",
   "h1": "Flight cancelled due to conflict or an airspace closure: what you're owed",
   "lead": "On 2 January 2027, after the US and Israeli strikes on Iran and Iran's response across the region, Israel suspended all civil flights, Iraq and Iran closed their airspace and the United Arab Emirates temporarily closed part of its own; Dubai airport reported delayed or cancelled flights, and Emirates suspended check-in for flights departing Dubai and cancelled dozens of flights, according to the airline and Gulf media (Gulf News, The National, 2 January). If you're flying to Dubai, Doha, Abu Dhabi, Tel Aviv or elsewhere in the region, or connecting there, check your flight status before going to the airport. On 28 December 2026, after the US strike in Havana, the European Union Aviation Safety Agency (EASA) recommended that airlines not fly in Cuban airspace (the Havana flight information region) until 4 January 2027, and flights between Europe and Cuba have been cancelled, including all of Air Europa's Madrid–Havana flights from 28 December to 4 January inclusive, as the airline announced on 30 December (AFP). In November 2026, attacks in Saudi Arabia and the Gulf led several airlines, European ones included, to suspend routes to the region for weeks. If your flight is cancelled because of armed conflict, security risks or a closed airspace, the airline usually doesn't owe you compensation, but it does owe you a refund or an alternative flight and, while you wait, care.",
   "body": f"""<h2>What you're owed</h2>
<ul><li><strong>Refund or another flight</strong>: if your flight departs the EU, or arrives in the EU on a European airline, you can choose between a refund within 7 days or rerouting to your destination as soon as possible, under comparable transport conditions (Arts. 5 and 8 of <a href="{R261["en"]}" rel="noopener">Regulation (EC) 261/2004</a>). This right doesn't depend on why the flight was cancelled.</li>
<li><strong>Care</strong>: if you're left waiting for an alternative flight, the airline owes you meals, drinks and, if needed, a hotel and transfers (Art. 9). This doesn't depend on the cause either.</li>
<li><strong>Compensation (€250, €400 or €600)</strong>: usually <strong>not</strong>. The regulation lists political instability and security risks among extraordinary circumstances (recital 14), and the airline is exempt if it proves the cancellation was caused by them and couldn't have been avoided with reasonable measures (Art. 5(3)).</li></ul>
<h2>When you may still be owed compensation</h2>
<ul><li>If the airline cancels your flight for commercial reasons (low bookings, schedule changes) even though the airspace is open, and tells you less than 14 days in advance (Art. 5(1)(c)).</li>
<li>If your flight didn't cross the affected area and the airline cancels it to reposition aircraft or crews: it has to prove that the extraordinary circumstance affected that specific flight.</li></ul>
<h2>If you're outside the EU</h2>
<p>The regulation doesn't cover a flight departing from outside the EU on a non-European airline (for example, a Gulf airline flying to Spain). In that case, check your ticket conditions and the rules of the departure country, and ask the airline in writing for a refund or rebooking.</p>
<h2>What to do, step by step</h2>
<ol><li><strong>Keep everything</strong>: booking, the cancellation notice (with its date) and receipts for anything you pay for (hotel, meals, a new ticket).</li>
<li><strong>Choose in writing</strong> between a refund and an alternative flight. If the airline offers no alternative and you buy another ticket, claim back what you paid afterwards.</li>
<li><strong>If you were told less than 14 days ahead</strong> and you think the conflict wasn't the cause, <a href="/en/">check for free what you're owed</a> and generate the letter.</li>
<li><strong>If you booked a package</strong> (flight plus hotel), claim from the tour organiser too.</li>
<li><strong>If there's no reply within a month</strong> or you disagree, you can complain free of charge to Spain's <a href="https://www.seguridadaerea.gob.es/index.php/es/ambitos/derechos-de-los-pasajeros/inicia-tu-reclamacion-con-aesa" rel="noopener">aviation safety agency (AESA)</a> or the national enforcement body of the country you departed from.</li></ol>
<h2>Example</h2>
<p>Hypothetical case: you're booked on a European airline from Frankfurt to Riyadh and the airline cancels it because of the attacks in the area. You can choose a refund within 7 days or to be taken to your destination as soon as possible, and you're owed care while you wait. Compensation is in principle not owed, because the cancellation is due to a security risk outside the airline's control.</p>
<p>See also what counts as <a href="/en/extraordinary-circumstances-flight-delay/">extraordinary circumstances</a> and <a href="/en/flight-cancelled-what-to-do/">what to do if your flight is cancelled</a>.</p>""",
   "faq": [
    ("Will I get my money back if my flight is cancelled because of a war or an airspace closure?", "Yes. If the flight is covered by Regulation 261/2004, you can choose between a refund within 7 days or an alternative flight, whatever the cause of the cancellation."),
    ("Am I owed compensation?", "Usually not: political instability and security risks are extraordinary circumstances. You may be owed it if the airline cancels for commercial reasons and tells you less than 14 days ahead."),
    ("What happens if my flight between Spain and Cuba is cancelled?", "If it departs from Spain, or departs from Cuba on a European airline such as Air Europa, Regulation 261/2004 covers you: you can choose between a refund within 7 days or an alternative flight, and you're owed care while you wait. Compensation is usually not owed, because a closure due to security risks is an extraordinary circumstance."),
    ("What if the airline diverts the flight and I arrive late?", "A diversion around closed airspace is usually an extraordinary circumstance too, so it doesn't give a right to delay compensation, though you're still owed care while you wait."),
   ],
  },
 },
 {"paths": {"es": "/vuelo-cancelado-mal-tiempo-nieve-niebla/", "en": "/en/flight-cancelled-bad-weather-snow-fog/"},
  "es": {
   "title": "Vuelo cancelado por mal tiempo (nieve, niebla, tormenta): tus derechos",
   "desc": "Vuelo cancelado o retrasado por nieve, niebla o tormenta: qué te debe la aerolínea aunque no haya compensación (hotel, comida, reembolso) y cuándo sí la hay.",
   "h1": "Vuelo cancelado o retrasado por mal tiempo: qué te corresponde",
   "lead": "En invierno, la niebla, la nieve y el hielo obligan a cancelar o retrasar vuelos en aeropuertos de toda Europa. El mal tiempo suele librar a la aerolínea de pagar la compensación, pero no de cuidarte ni de llevarte a tu destino o devolverte el dinero.",
   "body": f"""<h2>Lo que te deben siempre, haga el tiempo que haga</h2>
<ul><li><strong>Reembolso u otro vuelo</strong>: si te cancelan el vuelo, puedes elegir entre la devolución del billete en 7 días o un vuelo alternativo lo antes posible o en la fecha que prefieras (art. 8 del <a href="{R261["es"]}" rel="noopener">Reglamento (CE) 261/2004</a>).</li>
<li><strong>Asistencia mientras esperas</strong>: comida y bebida suficientes según la espera, hotel si tienes que pasar la noche, el traslado entre el aeropuerto y el hotel y dos llamadas o correos (art. 9). Si el retraso es de 2, 3 o 4 horas o más (según la distancia del vuelo), también te corresponde la asistencia aunque no te cancelen (art. 6).</li>
<li>La asistencia no tiene un límite de días ni de importe: el Tribunal de Justicia de la UE lo confirmó con el cierre del espacio aéreo por la nube de ceniza volcánica de 2010 (<a href="{CURIA_ASH}" rel="noopener">asunto C-12/11</a>).</li></ul>
<h2>¿Y la compensación de 250 a 600 €?</h2>
<p>Normalmente no: unas condiciones meteorológicas incompatibles con la realización del vuelo son una <a href="/circunstancias-extraordinarias-vuelo/">circunstancia extraordinaria</a> (considerando 14 y art. 5.3 del reglamento). Pero no basta con que haga mal tiempo: la aerolínea tiene que demostrar que fue el tiempo lo que impidió <strong>tu</strong> vuelo y que tomó todas las medidas razonables para evitarlo. Puede que te corresponda la compensación si:</p>
<ul><li>otros vuelos salieron con normalidad del mismo aeropuerto a esa hora y el tuyo no;</li>
<li>el tiempo ya había mejorado y el retraso se debe a falta de tripulación o de aviones de la propia aerolínea;</li>
<li>la aerolínea no te da ningún motivo concreto o el que da no coincide con lo que pasó.</li></ul>
<h2>Si no te ayudan en el aeropuerto</h2>
<p>Si la aerolínea no te da comida u hotel, puedes pagarlo tú dentro de lo razonable y reclamarle después el importe. Guarda todos los tickets y facturas.</p>
<h2>Qué hacer</h2>
<ol><li>Guarda la tarjeta de embarque, el aviso de cancelación o retraso y los tickets de lo que pagues.</li>
<li>Pide por escrito el motivo exacto de la cancelación o del retraso.</li>
<li>Elige reembolso u otro vuelo; si te ofrecen un bono, no tienes obligación de aceptarlo.</li>
<li><a href="/">Calcula gratis si te corresponde compensación</a> y genera la carta para reclamar tú mismo; también puedes ver <a href="/vuelo-cancelado-que-hacer/">qué hacer si te cancelan el vuelo</a>.</li></ol>""",
   "faq": [
    ("¿Me compensan si me cancelan el vuelo por nieve o niebla?", "Normalmente no, porque el mal tiempo que impide volar con seguridad es una circunstancia extraordinaria. Pero tienes derecho igualmente al reembolso o a otro vuelo y a la asistencia (comida, hotel) mientras esperas."),
    ("¿Tiene que pagarme el hotel la aerolínea si el vuelo se cancela por una tormenta?", "Sí. Si el vuelo entra en el reglamento 261/2004 y tienes que pasar la noche, la aerolínea te debe el hotel y el traslado, aunque la causa sea el tiempo."),
    ("¿Y si otros vuelos salieron y el mío no?", "Pide por escrito el motivo. Si el tiempo permitía volar y la cancelación se debe a la organización de la aerolínea, puede corresponderte la compensación de 250 a 600 €."),
    ("¿A qué vuelos se aplican estos derechos?", "A los que salen de un aeropuerto de la UE con cualquier aerolínea y a los que llegan a la UE con una aerolínea europea (art. 3 del reglamento)."),
   ],
  },
  "en": {
   "title": "Flight cancelled due to bad weather (snow, fog, storms): your rights",
   "desc": "Flight cancelled or delayed by snow, fog or storms: what the airline owes you even without compensation (hotel, meals, refund) and when compensation is due.",
   "h1": "Flight cancelled or delayed by bad weather: what you're owed",
   "lead": "In winter, fog, snow and ice force cancellations and delays at airports across Europe. Bad weather usually lets the airline off paying compensation, but not off looking after you and getting you to your destination or refunding you.",
   "body": f"""<h2>What you're always owed, whatever the weather</h2>
<ul><li><strong>Refund or another flight</strong>: if your flight is cancelled, you can choose a refund within 7 days or an alternative flight as soon as possible or on a date that suits you (Art. 8 of <a href="{R261["en"]}" rel="noopener">Regulation (EC) 261/2004</a>).</li>
<li><strong>Care while you wait</strong>: meals and refreshments in proportion to the wait, a hotel if you have to stay overnight, transport between the airport and the hotel, and two phone calls or emails (Art. 9). If the delay is 2, 3 or 4 hours or more (depending on the flight distance), you're owed care even if the flight isn't cancelled (Art. 6).</li>
<li>Care has no limit in days or amount: the EU Court of Justice confirmed this after the 2010 volcanic ash airspace closures (<a href="{CURIA_ASH}" rel="noopener">case C-12/11</a>).</li></ul>
<h2>What about €250–600 compensation?</h2>
<p>Normally not: weather conditions incompatible with operating the flight are <a href="/en/extraordinary-circumstances-flight-delay/">extraordinary circumstances</a> (recital 14 and Art. 5(3) of the Regulation). But bad weather alone isn't enough: the airline must show the weather is what stopped <strong>your</strong> flight and that it took all reasonable measures to avoid it. You may be owed compensation if:</p>
<ul><li>other flights left the same airport normally at that time and yours didn't;</li>
<li>the weather had already improved and the delay is down to the airline's own lack of crew or aircraft;</li>
<li>the airline gives no specific reason, or the reason doesn't match what happened.</li></ul>
<h2>If nobody helps you at the airport</h2>
<p>If the airline doesn't provide meals or a hotel, you can pay for reasonable costs yourself and claim them back afterwards. Keep every receipt.</p>
<h2>What to do</h2>
<ol><li>Keep your boarding pass, the cancellation or delay notice and receipts for anything you pay for.</li>
<li>Ask the airline in writing for the exact reason for the cancellation or delay.</li>
<li>Choose a refund or another flight; you don't have to accept a voucher.</li>
<li><a href="/en/">Check for free whether you're owed compensation</a> and generate a letter to claim yourself, or read <a href="/en/flight-cancelled-what-to-do/">what to do if your flight is cancelled</a>.</li></ol>""",
   "faq": [
    ("Am I compensated if my flight is cancelled because of snow or fog?", "Normally not, because weather that makes flying unsafe is an extraordinary circumstance. But you're still entitled to a refund or another flight and to care (meals, hotel) while you wait."),
    ("Does the airline have to pay for my hotel if a storm cancels my flight?", "Yes. If your flight is covered by Regulation 261/2004 and you have to stay overnight, the airline owes you a hotel and transport to it, even when the cause is the weather."),
    ("What if other flights left and mine didn't?", "Ask for the reason in writing. If the weather allowed flying and the cancellation is down to the airline's own operations, you may be owed €250–600 compensation."),
    ("Which flights do these rights cover?", "Flights departing an EU airport on any airline, and flights arriving in the EU on a European airline (Art. 3 of the Regulation)."),
   ],
  },
 },
]
