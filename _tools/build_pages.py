# -*- coding: utf-8 -*-
"""Builds the service and industry pages of agenciablu.com from one template.

Run from the repo root:  python _tools/build_pages.py
Folders starting with "_" are not published by GitHub Pages (Jekyll skips them).
Edit the PAGES list below, re-run, commit the generated index.html files.
"""
import html, json, os, urllib.parse

SITE = "https://agenciablu.com"
WA = "593980319074"
WA_TEXT = "+593 98 031 9074"

def wa(topic):
    msg = "Hola, vengo de agenciablu.com y quiero saber más sobre " + topic + "."
    return "https://wa.me/" + WA + "?text=" + urllib.parse.quote(msg)

STEPS_DEFAULT = [
    ("Conversación inicial", "Treinta minutos, sin costo. Entendemos tu operación y te decimos con honestidad si te conviene."),
    ("Diagnóstico", "Mapeamos el proceso, medimos cuánto tiempo toma hoy y definimos qué se automatiza primero."),
    ("Implementación", "Configuramos las herramientas y la infraestructura, todo en cuentas a nombre de tu empresa."),
    ("Capacitación y acompañamiento", "Entrenamos a cada rol con guías en español, 30 días de seguimiento y soporte mensual."),
]

PAGES = [
  dict(
    path="servicios/automatizacion", kind="servicio", nav="Consultoría",
    topic="consultoría de IA y automatización",
    title="Consultoría de IA y automatización de procesos en Guayaquil | Agencia Blu",
    desc="Mapeamos los procesos de tu empresa, automatizamos el trabajo repetitivo con inteligencia artificial y capacitamos a tu equipo. Consultoría de IA en Guayaquil, Ecuador.",
    eyebrow="Consultoría · Guayaquil",
    h1="Consultoría de IA y automatización de procesos",
    lede="Encontramos las tareas que le quitan horas a tu equipo —responder los mismos mensajes, armar cotizaciones, pasar datos de un sistema a otro— y las automatizamos con inteligencia artificial. Desde Guayaquil, para empresas de todo Ecuador.",
    solves_h="Lo que suele estar costando horas",
    solves=[
      ("Mensajes que se repiten", "Preguntas de precios, horarios y disponibilidad que hoy contesta una persona, una por una."),
      ("Datos copiados a mano", "Información que pasa de WhatsApp a Excel y de Excel al sistema contable, con errores en cada paso."),
      ("Cotizaciones lentas", "Propuestas que tardan días en salir y que nadie sigue después de enviarlas."),
      ("Seguimiento de memoria", "Clientes que se enfrían porque nadie tenía el recordatorio."),
    ],
    steps=[
      ("Diagnóstico", "Mapeamos tus procesos, medimos cuánto tiempo toman hoy y te mostramos dónde la IA ahorra más horas. Recibes una hoja de ruta con prioridades, costos y responsables."),
      ("Implementación", "Configuramos las herramientas, las automatizaciones y la infraestructura. Todo en cuentas a tu nombre."),
      ("Capacitación", "Entrenamos a cada rol a usar la IA en su trabajo real, con guías en español y 30 días de seguimiento."),
      ("Acompañamiento", "Soporte mensual, ajustes y nuevas automatizaciones a medida que tu operación crece."),
    ],
    who="Empresas de Guayaquil y del resto de Ecuador con un equipo que dedica horas a trabajo administrativo: estudios jurídicos, clínicas, distribuidoras, inmobiliarias, talleres y comercios.",
    faq=[
      ("¿Cuánto cuesta empezar?", "La primera conversación, de 30 minutos, no tiene costo. El diagnóstico completo dura de una a dos semanas y tiene un costo que te indicamos antes de empezar."),
      ("¿Van a reemplazar a mi personal?", "No. La IA quita trabajo repetitivo, no puestos. Tu equipo se queda y aprende a usarla; lo decimos desde el primer día, a todo el personal."),
      ("¿Con qué herramientas trabajan?", "Con las que mejor encajen en tu operación. Trabajamos con distintos modelos de IA —Claude, ChatGPT, DeepSeek y otros— y con las herramientas que tu equipo ya usa."),
      ("¿A nombre de quién quedan las cuentas?", "A nombre de tu empresa. Si un día dejas de trabajar con nosotros, te llevas tu sistema completo y documentado."),
      ("¿Trabajan solo en Guayaquil?", "Nuestra base es Guayaquil y visitamos en persona a las empresas de la ciudad. El resto de Ecuador, Estados Unidos y el Golfo los atendemos en línea."),
    ],
  ),
  dict(
    path="servicios/asistente-whatsapp", kind="servicio", nav="Asistente de WhatsApp",
    topic="el asistente de WhatsApp con IA",
    title="Asistente de WhatsApp con IA para empresas en Guayaquil | Agencia Blu",
    desc="Un asistente con inteligencia artificial que responde tu WhatsApp Business a toda hora, agenda citas y pasa a tu equipo las conversaciones que necesitan a una persona. Guayaquil, Ecuador.",
    eyebrow="Asistente con IA · Guayaquil",
    h1="Asistente de WhatsApp con inteligencia artificial",
    lede="Responde a las once de la noche, agenda citas, contesta las preguntas de siempre y le pasa a una persona de tu equipo lo que de verdad la necesita. Funciona sobre la API oficial de WhatsApp Business.",
    solves_h="Qué hace por tu negocio",
    solves=[
      ("Responde a cualquier hora", "Precios, horarios, ubicación, requisitos: contesta con la información de tu negocio, no con frases genéricas."),
      ("Agenda en la conversación", "Ofrece horarios disponibles, confirma el día anterior y libera el espacio si alguien cancela."),
      ("Pasa a una persona", "Si el cliente pide hablar con alguien o la pregunta se sale de lo previsto, la conversación llega a tu equipo con todo el contexto."),
      ("Registra cada contacto", "Nombre, número y lo que pidió entran a tu CRM, para que ningún interesado se pierda."),
    ],
    steps=[
      ("Reunimos tus respuestas", "Preguntas frecuentes, precios, horarios y políticas, escritas junto con tu equipo."),
      ("Conectamos tu número", "Activamos tu WhatsApp Business en la API oficial de Meta, a nombre de tu empresa."),
      ("Probamos con casos reales", "Antes de salir lo probamos con las preguntas que tus clientes sí hacen."),
      ("Lo ajustamos cada mes", "Revisamos conversaciones y mejoramos las respuestas que se quedaron cortas."),
    ],
    who="Negocios que reciben muchas consultas por WhatsApp y no alcanzan a responderlas todas a tiempo: clínicas, estudios jurídicos, restaurantes, talleres, inmobiliarias y tiendas.",
    faq=[
      ("¿Mi equipo puede seguir respondiendo?", "Sí. Tu equipo responde desde una bandeja compartida y el asistente se aparta cuando una persona toma la conversación."),
      ("¿Qué pasa si no sabe la respuesta?", "Está configurado para no improvisar: avisa que una persona del equipo continuará y les pasa la conversación."),
      ("¿Qué modelo de IA usa?", "El que mejor encaje en tu caso y tu presupuesto: Claude, ChatGPT, DeepSeek u otros. Tú decides."),
      ("¿Tengo que cambiar de número?", "No necesariamente. Podemos usar tu número actual o uno nuevo, dedicado al asistente."),
    ],
  ),
  dict(
    path="servicios/crm", kind="servicio", nav="CRM",
    topic="el CRM",
    title="CRM para empresas en Guayaquil, conectado a WhatsApp | Agencia Blu",
    desc="Un CRM hecho sobre la forma en que tu empresa ya vende: contactos de WhatsApp, Instagram y tu web en un solo lugar, cotizaciones y seguimiento automático. Guayaquil, Ecuador.",
    eyebrow="CRM · Guayaquil",
    h1="CRM para empresas, conectado a tu WhatsApp",
    lede="Cada cliente y cada conversación, en un solo lugar. Los contactos entran solos desde WhatsApp, Instagram y tu web, y ves quién está por cerrar y quién se enfría sin pedir un reporte.",
    solves_h="Qué cambia en tu día",
    solves=[
      ("Contactos que llegan solos", "Cada mensaje de WhatsApp, Instagram o del formulario de tu web crea o actualiza el contacto."),
      ("Un pipeline que se entiende", "Etapas con los nombres que tu equipo ya usa, en español, no los de un software extranjero."),
      ("Cotizaciones con seguimiento", "Sabes cuándo abrieron tu cotización, y el sistema recuerda hacer el seguimiento por WhatsApp."),
      ("Desde el celular", "Tu equipo de campo registra visitas y llamadas desde el teléfono, con foto y ubicación."),
    ],
    steps=[
      ("Mapeamos cómo vendes hoy", "De dónde llegan tus clientes, quién los atiende y dónde se pierden."),
      ("Armamos el CRM sobre ese proceso", "Tus etapas, tus campos y tus reportes, sin funciones que nadie va a usar."),
      ("Importamos tus contactos", "Desde Excel, tu correo o donde los tengas hoy, sin duplicados."),
      ("Capacitamos a cada rol", "Ventas, gerencia y administración, cada uno con lo que necesita ver."),
    ],
    who="Empresas con un equipo de ventas que hoy lleva sus clientes en Excel, en cuadernos o en la memoria del vendedor.",
    faq=[
      ("¿Es un CRM genérico como HubSpot o Salesforce?", "No. Lo configuramos sobre la forma en que tu empresa ya trabaja, en español, con tus etapas y tus campos. Si ya usas otro CRM, en el diagnóstico vemos si conviene conectarlo o reemplazarlo."),
      ("¿Pueden importar mis contactos de Excel?", "Sí. Los importamos por ti y limpiamos los duplicados."),
      ("¿De quién es la información?", "De tu empresa. Puedes exportar tus datos cuando quieras."),
    ],
  ),
  dict(
    path="servicios/portal-de-clientes", kind="servicio", nav="Portal de clientes",
    topic="el portal de clientes",
    title="Portal de clientes para empresas en Guayaquil | Agencia Blu",
    desc="Un portal donde tus clientes ven el estado de su pedido, trámite o proyecto, descargan documentos y te escriben sin llamar para preguntar. Hecho en Guayaquil, Ecuador.",
    eyebrow="Portales · Guayaquil",
    h1="Portal de clientes: que dejen de preguntar «¿cómo va lo mío?»",
    lede="Tus clientes entran con su correo y ven el estado de su pedido, trámite o proyecto, sus documentos y sus cotizaciones. Tu equipo deja de contestar la misma pregunta todo el día.",
    solves_h="Qué ve tu cliente",
    solves=[
      ("El estado, al día", "Cada cambio que tu equipo registra aparece en el portal del cliente."),
      ("Sus documentos", "Contratos, cotizaciones y entregables en un solo lugar, sin buscarlos en el correo."),
      ("Solo lo suyo", "Cada cliente ve únicamente su información; el acceso se controla en la base de datos, no solo en la pantalla."),
      ("Tu marca", "Tu logo y tus colores, para que el portal se sienta parte de tu empresa."),
    ],
    extra=("Once tipos de portal listos", "Cliente, cotizaciones, citas, soporte, proyectos, inmobiliaria, proveedores, empleados, reservas, educación y CRM. Partimos del más cercano a tu negocio y lo adaptamos."),
    steps=[
      ("Elegimos el tipo de portal", "El que más se parece a la forma en que atiendes a tus clientes."),
      ("Lo adaptamos a tu proceso", "Etapas, documentos y avisos con los nombres de tu empresa."),
      ("Cargamos a tus clientes", "Cada uno recibe su invitación para crear su contraseña."),
      ("Capacitamos a tu equipo", "Para que actualizar el portal sea parte del trabajo diario, no una tarea extra."),
    ],
    who="Empresas cuyos clientes esperan algo que toma tiempo: trámites, pedidos, proyectos, importaciones, citas o reservas.",
    faq=[
      ("¿Mis clientes tienen que instalar algo?", "No. Entran desde el navegador del celular o de la computadora, con su correo y su contraseña."),
      ("¿Se conecta con el CRM?", "Sí. El portal y el CRM comparten la misma información: lo que tu equipo actualiza, el cliente lo ve."),
    ],
  ),
  dict(
    path="servicios/sitios-web", kind="servicio", nav="Sitios web",
    topic="el diseño de mi sitio web",
    title="Diseño de páginas web en Guayaquil | Agencia Blu",
    desc="Sitios web rápidos y sobrios para empresas en Guayaquil, en español e inglés, preparados para Google y conectados a tu CRM desde el primer formulario.",
    eyebrow="Sitios web · Guayaquil",
    h1="Diseño de páginas web en Guayaquil",
    lede="Una web que se ve como lo que cobras. Rápida, sobria, en varios idiomas y conectada a tu CRM desde el primer formulario.",
    solves_h="Cómo la hacemos",
    solves=[
      ("Primero el celular", "La mayoría de tus clientes te va a ver desde el teléfono. La diseñamos primero para esa pantalla."),
      ("Preparada para Google", "Títulos, descripciones, datos estructurados y mapa del sitio desde el primer día."),
      ("Cada formulario, al CRM", "Ningún contacto se queda olvidado en una bandeja de correo."),
      ("En español e inglés", "Para clientes de Ecuador, Estados Unidos y el Golfo."),
    ],
    steps=STEPS_DEFAULT,
    who="Empresas cuya web actual no las representa, no carga bien en el celular o no les trae ni un solo contacto.",
    faq=[
      ("¿Mi web va a aparecer en Google?", "La preparamos para que Google la entienda —títulos, descripciones, datos estructurados y mapa del sitio— y te ayudamos a crear tu perfil de empresa en Google. El posicionamiento toma tiempo y nadie puede garantizar el primer lugar."),
      ("¿Se conecta con WhatsApp?", "Sí: con un botón directo a tu WhatsApp y, si tienes asistente, este responde desde el primer mensaje."),
    ],
  ),
  dict(
    path="servicios/talleres-de-ia", kind="servicio", nav="Talleres de IA",
    topic="los talleres de IA",
    title="Talleres de inteligencia artificial para empresas en Guayaquil | Agencia Blu",
    desc="Capacitación práctica en IA para equipos: correo, WhatsApp, hojas de cálculo y documentos, por rol, con guías en español y 30 días de seguimiento. Guayaquil, Ecuador.",
    eyebrow="Talleres · Guayaquil",
    h1="Talleres de inteligencia artificial para tu equipo",
    lede="Tu equipo usando IA el lunes, no en teoría. Con las herramientas que ya tiene abiertas: correo, WhatsApp, hojas de cálculo.",
    solves_h="Cómo son los talleres",
    solves=[
      ("Por rol, no en general", "Ventas, administración, atención al cliente y gerencia aprenden lo que usan en su trabajo."),
      ("Con casos de tu empresa", "Practicamos con tus procesos, no con ejemplos sacados de internet."),
      ("Guías en español", "Cada participante se queda con una guía escrita para repetir lo aprendido."),
      ("Uso responsable", "Qué información no se comparte con una IA y cómo revisar lo que produce."),
    ],
    steps=[
      ("Hablamos con gerencia", "Qué tareas quieren acelerar y qué herramientas ya tiene la empresa."),
      ("Preparamos el taller", "Ejercicios con los documentos y procesos reales de cada rol."),
      ("Taller práctico", "Cada persona sale habiendo resuelto una tarea propia con IA."),
      ("30 días de seguimiento", "Resolvemos dudas mientras el equipo empieza a usarla de verdad."),
    ],
    who="Equipos que ya escucharon hablar de la IA pero no la usan en su trabajo diario, o la usan sin reglas claras.",
    faq=[
      ("¿Es presencial?", "En Guayaquil, sí, en tus oficinas. Para equipos fuera de la ciudad, en línea."),
      ("¿Qué herramientas enseñan?", "ChatGPT, Claude, Gemini y otras, según lo que tu empresa ya tenga o le convenga."),
    ],
  ),
  dict(
    path="industrias/abogados", kind="industria", nav="Estudios jurídicos",
    topic="soluciones para estudios jurídicos",
    title="Automatización e IA para estudios jurídicos en Guayaquil | Agencia Blu",
    desc="Asistente de WhatsApp que filtra y agenda consultas, CRM de casos con recordatorios de plazos y portal donde tus clientes ven el estado de su trámite. Para abogados en Guayaquil.",
    eyebrow="Para estudios jurídicos · Guayaquil",
    h1="Tecnología para estudios jurídicos en Guayaquil",
    lede="Tu tiempo se cobra por hora. Que no se vaya en contestar «¿cuánto cobra por una consulta?» ni en llamar a cada cliente para contarle cómo va su caso.",
    solves_h="Lo que hacemos para tu estudio",
    solves=[
      ("Consultas filtradas y agendadas", "El asistente de WhatsApp informa horarios, áreas de práctica y el costo de la consulta inicial, recoge los datos básicos y agenda la cita. No da asesoría legal: eso es tuyo."),
      ("Cada caso con su seguimiento", "Un CRM con tus clientes, tus casos y sus etapas, y recordatorios de audiencias y plazos para el equipo."),
      ("Clientes que ven su trámite", "Un portal donde cada cliente consulta en qué va su proceso y descarga sus documentos, sin llamar al estudio."),
      ("Borradores más rápidos", "Capacitamos a tu equipo para preparar borradores y resúmenes con IA, siempre revisados por un abogado."),
    ],
    extra=("Confidencialidad", "Todo queda en cuentas a nombre del estudio. Cada persona ve solo lo que le corresponde, y definimos con ustedes qué información nunca pasa por una IA."),
    steps=STEPS_DEFAULT,
    who="Estudios jurídicos y abogados independientes de Guayaquil que reciben consultas por WhatsApp y llevan sus casos entre carpetas, correos y hojas de cálculo.",
    related=["servicios/asistente-whatsapp", "servicios/crm", "servicios/portal-de-clientes", "servicios/talleres-de-ia"],
    faq=[
      ("¿El asistente puede responder preguntas legales?", "No. Está configurado para informar sobre el estudio, filtrar y agendar. Cualquier pregunta sobre un caso pasa a un abogado."),
      ("¿Mis clientes pueden ver sus documentos?", "Sí, en el portal. Cada cliente ve solo lo suyo."),
      ("¿Sirve para un abogado independiente?", "Sí. Empezamos por lo que más tiempo te quita, aunque sea solo el WhatsApp."),
    ],
  ),
  dict(
    path="industrias/clinicas", kind="industria", nav="Clínicas y consultorios",
    topic="soluciones para clínicas",
    title="Citas por WhatsApp y CRM para clínicas y consultorios en Guayaquil | Agencia Blu",
    desc="Agenda de citas por WhatsApp a toda hora, confirmaciones automáticas, lista de espera para cancelaciones y seguimiento de pacientes. Para clínicas y consultorios en Guayaquil.",
    eyebrow="Para clínicas y consultorios · Guayaquil",
    h1="Citas por WhatsApp para clínicas y consultorios",
    lede="Tus pacientes escriben a cualquier hora. Que encuentren un horario disponible en la misma conversación, y que tu recepción deje de vivir pegada al teléfono.",
    solves_h="Lo que hacemos para tu clínica",
    solves=[
      ("Citas a toda hora", "El asistente ofrece los horarios disponibles de cada especialista y agenda en la misma conversación."),
      ("Menos citas perdidas", "Confirma por WhatsApp el día anterior y ofrece cada cancelación a la lista de espera."),
      ("Recepción con menos carga", "Ubicación, horarios, formas de pago y las indicaciones que define tu clínica se responden solas."),
      ("Pacientes que vuelven", "Recordatorios de controles y citas de seguimiento, según lo que indique tu equipo."),
    ],
    extra=("Lo que no hace", "No da diagnósticos ni consejos médicos, y no reemplaza tu sistema de historias clínicas. Las urgencias y las preguntas de salud pasan de inmediato a una persona de tu equipo."),
    steps=STEPS_DEFAULT,
    who="Clínicas, consultorios y centros médicos de Guayaquil cuya recepción pasa el día respondiendo WhatsApp y llamadas para agendar.",
    related=["servicios/asistente-whatsapp", "servicios/crm", "servicios/portal-de-clientes", "servicios/talleres-de-ia"],
    faq=[
      ("¿Funciona con varios especialistas?", "Sí. Cada uno con su agenda y sus horarios."),
      ("¿Qué pasa con una urgencia?", "El asistente no la atiende: indica al paciente que llame a emergencias o pasa la conversación a tu equipo, según el protocolo que definan."),
      ("¿Qué datos de los pacientes se guardan?", "Solo los necesarios para agendar, en cuentas a nombre de la clínica y con acceso por rol."),
    ],
  ),
]

BY_PATH = {p["path"]: p for p in PAGES}
SERVICES = [p for p in PAGES if p["kind"] == "servicio"]
INDUSTRIES = [p for p in PAGES if p["kind"] == "industria"]

FAVICON_SVG = ("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20viewBox%3D%220%200%20100%20100%22%3E"
  "%3Crect%20width%3D%22100%22%20height%3D%22100%22%20rx%3D%2226%22%20fill%3D%22%23C3DDF7%22/%3E"
  "%3Crect%20x%3D%2216%22%20y%3D%2220%22%20width%3D%2280%22%20height%3D%2276%22%20rx%3D%2221%22%20fill%3D%22%235AABEC%22/%3E"
  "%3Crect%20x%3D%2232%22%20y%3D%2242%22%20width%3D%2260%22%20height%3D%2252%22%20rx%3D%2216%22%20fill%3D%22%233366F0%22/%3E"
  "%3Crect%20x%3D%2248%22%20y%3D%2263%22%20width%3D%2238%22%20height%3D%2233%22%20rx%3D%2210%22%20fill%3D%22%2313285E%22/%3E%3C/svg%3E")

CSS = r"""
:root{--ink:#0E0E0E;--paper:#EFEDE6;--paper-2:#E4E1D7;--fg:#151412;--muted:#5B5850;--line:#D5D1C5;--accent:#3366F0;--navy:#13285E;--sky:#5AABEC;--ice:#C3DDF7;--white:#F6F4EE;
--display:'Libre Caslon Text','Iowan Old Style',Georgia,serif;--body:'Libre Franklin','Helvetica Neue',Arial,sans-serif;--gutter:clamp(20px,5vw,64px)}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--fg);font:400 17px/1.65 var(--body);-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
.lbl{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--muted);font-weight:500}
.wrap{max-width:1180px;margin:0 auto;padding:0 var(--gutter)}
/* nav */
.nav{position:sticky;top:0;z-index:20;background:rgba(239,237,230,.96);backdrop-filter:blur(6px);border-bottom:1px solid rgba(21,20,18,.07)}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;gap:20px;height:64px}
.logo{display:inline-flex;align-items:center;gap:10px;line-height:1}
.logo svg{width:26px;height:26px;flex:none}
.logo .blu{font-size:23px;font-weight:600;letter-spacing:-.035em}
.nav nav{display:flex;align-items:center;gap:26px;font-size:14px}
.nav nav a.t{color:var(--muted);transition:color .2s}
.nav nav a.t:hover{color:var(--fg)}
.nav .cta{border:1px solid var(--fg);padding:9px 16px;font-size:12.5px;letter-spacing:.08em;transition:background .2s,color .2s}
.nav .cta:hover{background:var(--fg);color:var(--white)}
@media (max-width:720px){.nav nav a.t{display:none}}
/* hero */
.crumbs{display:flex;flex-wrap:wrap;gap:8px;padding-top:clamp(36px,6vw,72px)}
.crumbs a{color:var(--muted)}
.crumbs a:hover{color:var(--fg)}
.crumbs span[aria-hidden]{color:#A9A598}
.hero{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:clamp(32px,6vw,96px);align-items:end;padding:clamp(40px,7vw,96px) 0 clamp(56px,8vw,112px);border-bottom:1px solid var(--line)}
.hero .eyebrow{display:flex;align-items:center;gap:12px;margin:0 0 22px}
.hero .eyebrow i{width:9px;height:9px;border-radius:2.5px;background:var(--accent);display:block}
h1{font-family:var(--display);font-weight:400;font-size:clamp(40px,5.6vw,80px);line-height:1.02;letter-spacing:-.012em;margin:0;text-wrap:balance}
.lede{font-size:clamp(18px,1.6vw,21px);line-height:1.6;color:#36342E;margin:0 0 30px;max-width:44ch}
.btns{display:flex;flex-wrap:wrap;gap:12px}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:50px;padding:0 24px;background:var(--fg);color:var(--white);font-size:13px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;transition:background .2s}
.btn:hover{background:var(--accent)}
.btn.ghost{background:transparent;color:var(--fg);box-shadow:inset 0 0 0 1px var(--fg)}
.btn.ghost:hover{background:var(--fg);color:var(--white)}
@media (max-width:860px){.hero{grid-template-columns:1fr;align-items:start}}
/* sections */
.sec{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,2fr);gap:clamp(24px,5vw,80px);padding:clamp(56px,8vw,104px) 0;border-bottom:1px solid var(--line)}
.sec>header h2{font-family:var(--display);font-weight:400;font-size:clamp(28px,3vw,40px);line-height:1.1;margin:0;text-wrap:balance}
@media (max-width:860px){.sec{grid-template-columns:1fr}}
.grid{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--line)}
.grid>div{padding:28px 28px 32px 0;border-bottom:1px solid var(--line)}
.grid>div:nth-child(2n){padding-left:28px;border-left:1px solid var(--line)}
.grid h3{font-family:var(--display);font-weight:400;font-size:24px;line-height:1.2;margin:0 0 10px}
.grid p{margin:0;color:#36342E;font-size:16px}
.grid .n{font-size:12px;letter-spacing:.14em;color:var(--accent);font-weight:500;display:block;margin-bottom:18px}
@media (max-width:640px){.grid{grid-template-columns:1fr}.grid>div:nth-child(2n){padding-left:0;border-left:0}}
.note{margin-top:36px;padding:26px 28px;background:var(--paper-2);border-left:3px solid var(--navy)}
.note h3{margin:0 0 6px;font-family:var(--display);font-weight:400;font-size:21px}
.note p{margin:0;color:#36342E;font-size:16px}
.steps{list-style:none;margin:0;padding:0;counter-reset:s;border-top:1px solid var(--line)}
.steps li{display:grid;grid-template-columns:64px minmax(0,1fr);gap:18px;padding:26px 0;border-bottom:1px solid var(--line);counter-increment:s}
.steps li::before{content:counter(s);font-family:var(--display);font-size:34px;line-height:1;color:var(--navy)}
.steps h3{margin:2px 0 6px;font-size:16px;font-weight:600;letter-spacing:.01em}
.steps p{margin:0;color:#36342E;font-size:16px;max-width:60ch}
.who .big{font-family:var(--display);font-size:clamp(22px,2.3vw,30px);line-height:1.35;margin:0;max-width:30ch;text-wrap:pretty}
.who .chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
.who .chips a{font-size:14px;padding:8px 14px;border:1px solid var(--line);transition:border-color .2s,background .2s}
.who .chips a:hover{border-color:var(--fg);background:var(--white)}
/* faq */
.faq{border-top:1px solid var(--line)}
.faq details{border-bottom:1px solid var(--line)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:24px;align-items:baseline;padding:22px 0;font-family:var(--display);font-size:21px;line-height:1.3}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-family:var(--body);font-weight:300;font-size:26px;line-height:1;color:var(--muted);transition:transform .25s}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq details p{margin:0 0 24px;color:#36342E;max-width:62ch}
/* band */
.band{position:relative;overflow:hidden;background:var(--navy);color:var(--white);margin:clamp(56px,8vw,104px) 0 0}
.band .in{position:relative;z-index:1;padding:clamp(56px,8vw,112px) 0;max-width:640px}
.band h2{font-family:var(--display);font-weight:400;font-size:clamp(34px,4.4vw,60px);line-height:1.05;margin:16px 0 18px}
.band h2 em{color:var(--ice)}
.band p{color:#CBD3E6;margin:0 0 30px;max-width:46ch}
.band .lbl{color:#A9C8F2}
.band .btn{background:var(--white);color:var(--fg)}
.band .btn:hover{background:var(--ice)}
.band .btn.ghost{background:transparent;color:var(--white);box-shadow:inset 0 0 0 1px rgba(246,244,238,.6)}
.band .btn.ghost:hover{background:var(--white);color:var(--fg)}
.band .tel{display:block;margin-top:22px;font-size:14px;color:#A9C8F2;letter-spacing:.04em}
.band svg.sq{position:absolute;right:-6%;bottom:-18%;width:min(62vw,720px);height:auto;pointer-events:none}
@media (max-width:860px){.band svg.sq{opacity:.35;right:-30%}}
/* index */
.idx{padding-top:clamp(56px,8vw,104px)}
.idx .cols{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:clamp(24px,5vw,80px);margin-top:20px}
.idx a.row{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:18px 0;border-top:1px solid var(--line);font-family:var(--display);font-size:clamp(22px,2.4vw,32px);line-height:1.1;transition:color .2s,padding .3s}
.idx a.row:hover{color:var(--accent);padding-left:.3em}
.idx a.row span{font-family:var(--body);font-size:14px;color:var(--muted)}
.idx a.row[aria-current]{color:var(--muted);pointer-events:none}
@media (max-width:860px){.idx .cols{grid-template-columns:1fr}}
footer.f{margin-top:clamp(56px,8vw,104px);border-top:1px solid var(--line);padding:28px 0 48px;font-size:13px;color:var(--muted)}
footer.f .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px 28px}
footer.f a{text-decoration:underline;text-underline-offset:4px}
footer.f .links{display:flex;flex-wrap:wrap;gap:12px 22px}
"""

MARK = '<svg viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" rx="26" fill="#C3DDF7"/><rect x="16" y="20" width="80" height="76" rx="21" fill="#5AABEC"/><rect x="32" y="42" width="60" height="52" rx="16" fill="#3366F0"/><rect x="48" y="63" width="38" height="33" rx="10" fill="#13285E"/></svg>'
SQUARES = '<svg class="sq" viewBox="0 0 900 900" aria-hidden="true"><rect x="0" y="0" width="900" height="900" rx="190" fill="#C3DDF7" opacity=".12"/><rect x="130" y="170" width="760" height="720" rx="160" fill="#5AABEC" opacity=".22"/><rect x="260" y="350" width="640" height="540" rx="130" fill="#3366F0" opacity=".55"/><rect x="380" y="530" width="270" height="320" rx="70" fill="#0E1A3B"/></svg>'

e = html.escape

def jsonld(p):
    url = f"{SITE}/{p['path']}/"
    crumb_mid = ("Servicios", f"{SITE}/#servicios") if p["kind"] == "servicio" else ("Industrias", f"{SITE}/#servicios")
    graph = [
      {"@type": "Service", "@id": url + "#service", "name": p["h1"], "serviceType": p["nav"],
       "description": p["desc"], "url": url,
       "provider": {"@id": f"{SITE}/#org"},
       "areaServed": [{"@type": "City", "name": "Guayaquil"}, {"@type": "Country", "name": "Ecuador"}],
       "audience": {"@type": "BusinessAudience", "audienceType": p["nav"]} if p["kind"] == "industria" else None},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": crumb_mid[0], "item": crumb_mid[1]},
        {"@type": "ListItem", "position": 3, "name": p["nav"], "item": url}]},
      {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
      {"@type": "ProfessionalService", "@id": f"{SITE}/#org", "name": "Agencia Blu", "url": SITE + "/"},
    ]
    for g in graph:
        for k in [k for k, v in g.items() if v is None]:
            del g[k]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)

def render(p):
    url = f"{SITE}/{p['path']}/"
    mid = '<a href="/#servicios">Servicios</a>' if p["kind"] == "servicio" else '<a href="/#servicios">Industrias</a>'
    solves = "".join(f'<div><span class="n">{i+1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(p["solves"]))
    extra = ""
    if p.get("extra"):
        extra = f'<div class="note"><h3>{e(p["extra"][0])}</h3><p>{e(p["extra"][1])}</p></div>'
    steps = "".join(f"<li><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>" for t, d in p["steps"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"])
    if p["kind"] == "servicio":
        chips = "".join(f'<a href="/{i["path"]}/">{e(i["nav"])} →</a>' for i in INDUSTRIES)
        chips_lbl = "Por industria"
    else:
        chips = "".join(f'<a href="/{r}/">{e(BY_PATH[r]["nav"])} →</a>' for r in p.get("related", []))
        chips_lbl = "Lo que usamos"
    def row(x):
        cur = ' aria-current="page"' if x is p else ""
        return f'<a class="row" href="/{x["path"]}/"{cur}>{e(x["nav"])}<span>→</span></a>'
    svc_rows = "".join(row(x) for x in SERVICES)
    ind_rows = "".join(row(x) for x in INDUSTRIES)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="es_EC">
<meta property="og:site_name" content="Agencia Blu">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/og.jpg">
<meta name="theme-color" content="#EFEDE6">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/icons/favicon-192.png">
<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png">
<link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="icon" type="image/svg+xml" href="{FAVICON_SVG}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&amp;family=Libre+Franklin:wght@300;400;500;600&amp;display=swap" rel="stylesheet">
<script type="application/ld+json">{jsonld(p)}</script>
<style>{CSS}</style>
</head>
<body>
<header class="nav"><div class="wrap">
  <a class="logo" href="/" aria-label="Agencia Blu, inicio">{MARK}<span class="blu">Blu</span></a>
  <nav aria-label="Principal"><a class="t" href="/#servicios">Servicios</a><a class="t" href="/#metodo">Método</a><a class="cta" href="/#formulario">Agenda un diagnóstico</a></nav>
</div></header>

<main class="wrap">
  <p class="crumbs lbl"><a href="/">Inicio</a><span aria-hidden="true">/</span>{mid}<span aria-hidden="true">/</span><span>{e(p['nav'])}</span></p>
  <section class="hero">
    <div>
      <p class="eyebrow lbl"><i aria-hidden="true"></i>{e(p['eyebrow'])}</p>
      <h1>{e(p['h1'])}</h1>
    </div>
    <div>
      <p class="lede">{e(p['lede'])}</p>
      <div class="btns"><a class="btn" href="{e(wa(p['topic']))}" rel="noopener">Escríbenos por WhatsApp</a><a class="btn ghost" href="/#formulario">Diagnóstico sin costo</a></div>
    </div>
  </section>

  <section class="sec">
    <header><h2>{e(p['solves_h'])}</h2></header>
    <div><div class="grid">{solves}</div>{extra}</div>
  </section>

  <section class="sec">
    <header><h2>Cómo funciona</h2></header>
    <ol class="steps">{steps}</ol>
  </section>

  <section class="sec who">
    <header><h2>Para quién es</h2></header>
    <div><p class="big">{e(p['who'])}</p><p class="lbl" style="margin:36px 0 0">{chips_lbl}</p><div class="chips">{chips}</div></div>
  </section>

  <section class="sec">
    <header><h2>Preguntas frecuentes</h2></header>
    <div class="faq">{faq}</div>
  </section>
</main>

<section class="band" aria-label="Contacto">
  {SQUARES}
  <div class="wrap"><div class="in">
    <p class="lbl">Primer paso</p>
    <h2>Empieza con un <em>diagnóstico.</em></h2>
    <p>La primera conversación no tiene costo. Entendemos tu operación y te decimos con honestidad si te conviene.</p>
    <div class="btns"><a class="btn" href="{e(wa(p['topic']))}" rel="noopener">Escríbenos por WhatsApp</a><a class="btn ghost" href="/#formulario">Llenar el formulario</a></div>
    <a class="tel" href="https://wa.me/{WA}" rel="noopener">WhatsApp {WA_TEXT} · admin@agenciablu.com · Guayaquil, Ecuador</a>
  </div></div>
</section>

<section class="idx wrap" aria-label="Más de Agencia Blu">
  <div class="cols">
    <div><p class="lbl">Servicios</p>{svc_rows}</div>
    <div><p class="lbl">Por industria</p>{ind_rows}</div>
  </div>
</section>

<footer class="f"><div class="wrap">
  <span>© 2026 · AGENCIA BLUIA S.A.S. · Guayaquil, Ecuador</span>
  <span class="links"><a href="/">Inicio</a><a href="https://wa.me/{WA}" rel="noopener">WhatsApp {WA_TEXT}</a><a href="mailto:admin@agenciablu.com">admin@agenciablu.com</a><a href="https://www.instagram.com/agenciabluia/" rel="noopener">Instagram</a><a href="/privacidad.html">Privacidad</a></span>
</div></footer>
</body>
</html>
"""

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for p in PAGES:
        out = os.path.join(root, p["path"], "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(render(p))
        print("wrote", p["path"] + "/index.html")
