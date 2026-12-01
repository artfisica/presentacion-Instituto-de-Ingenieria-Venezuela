"""Editorial content. Edit this file, then run python3 build.py."""

LINKS = {
 'chep2018':'https://indico.cern.ch/event/587955/contributions/2938491/',
 'chep2018-slides':'https://indico.cern.ch/event/587955/contributions/2938491/attachments/1635910/2689773/CHEP_2018_Arturo_Sanchez_ATLAS_Open_Data.pdf',
 'chep2021':'https://cds.cern.ch/record/2772504/files/epjconf_chep2021_01008.pdf',
 'chep2021-doi':'https://doi.org/10.1051/epjconf/202125101008',

 'atlas':'https://opendata.atlas.cern/',
 'theses':'https://atlas.cern/updates/blog/HEP-education-worldwide-with-atlas-open-data',
 'iskya':'https://cds.cern.ch/record/2291838/',
 'maria':'https://cds.cern.ch/record/2293251/',
 'oscar':'https://zenodo.org/records/18372123',
 'oscar-code':'https://github.com/AltuOs/HZZ4l/releases/tag/v2.0.0',
 'cevale':'https://cds.cern.ch/record/2241903/',
 'laconga':'https://laconga.redclara.net/',
 'coafina':'https://laconga.redclara.net/hackathon/',
 'coafina-code':'https://github.com/laa-hecap/CoAfina-resources',
 'health':'https://www.alanrevista.org/ediciones/2026/1/art-6',
 'cc':'https://creativecommons.org/2021/08/24/meet-the-cc-summit-presenter-arturo-sanchez-pineda/',
 'silafae':'https://github.com/laa-hecap/workshop-silafae-2024',
 'csc':'https://github.com/artfisica/csc2026',
 'csc-event':'https://indico.cern.ch/event/1551289/',
 'beam':'https://github.com/los-topos-cosmicos/beam4school-proposal',
 'callejero':'https://github.com/los-topos-cosmicos/callejero-yacanto',
 'callejero-site':'https://los-topos-cosmicos.github.io/callejero-yacanto/',
 'lago':'https://github.com/laa-hecap/LAGO-merida-infra',
 'lago-project':'https://lagoproject.net/',
 'map':'https://artfisica.github.io/reality-map/es/',
 'map-en':'https://artfisica.github.io/reality-map/',
 'map-code':'https://github.com/artfisica/reality-map',
 'whitepaper':'https://zenodo.org/records/13324266',
 'actions':'https://docs.github.com/en/billing/concepts/product-billing/github-actions',
 'codespaces':'https://docs.github.com/en/billing/concepts/product-billing/github-codespaces',
 'education':'https://education.github.com/pack/',
 'nobel':'https://www.nobelprize.org/prizes/physics/2013/press-release/',
 'guinness':'https://www.guinnessworldrecords.com/world-records/421538-most-contributors-to-a-research-paper',
 'profile':'https://atlas.cern/authors/arturo-sanchez-pineda',
 'cv':'https://twiki.org/p/pub/Main/ArturoSanchez/Arturo_Sanchez_Curriculum_June_2016.pdf',
 'linkedin':'https://www.linkedin.com/in/arturo-sanchez-pineda/',
 'orcid':'https://orcid.org/0000-0001-8241-7835',
 'repo':'https://github.com/artfisica/presentacion-Instituto-de-Ingenieria-Venezuela'
}

# Fecha y hora confirmadas por la organización el 19 de octubre de 2026.
# Venezuela (America/Caracas) usa UTC−4 todo el año: 9:00 VET = 13:00 UTC = 15:00 en Suiza.
# build.py genera con estos datos la cápsula de la portada, el pie de página, las
# versiones extensas y los archivos .ics. La conexión es por las Salas Virtuales
# FORMATEC del Instituto de Ingeniería (enlace confirmado el 19 de octubre de 2026);
# la sala concreta sigue pendiente: cuando la organización la indique, escribe su
# nombre en 'room' y su enlace directo en 'room_link', y vuelve a ejecutar
# python3 web/build.py. No inventes ni la sala ni su enlace.
EVENT = {
 'start':'2026-10-21T09:00:00-04:00',
 'minutes':60,   # duración estimada para el calendario; ajústala si la organización indica otra
 'link':'https://fii.gob.ve/formatec/',   # página de conexión: Salas Virtuales FORMATEC (cinco salas)
 'room':None,        # p. ej. 'Sala 4: Comunica'; None mientras la organización no la indique
 'room_link':None,   # p. ej. 'https://join.aula.la/rooms/...'; None mientras no esté confirmado
 'held':True,        # la charla ya se dio: la portada muestra los materiales en lugar del calendario y la conexión
 'recording':None,   # URL de la grabación, si el Instituto la publica; None mientras no exista
 'uid':'charla-instituto-ingenieria-2026-10-21@artfisica.github.io',
 'stamp':'20261019T000000Z',   # DTSTAMP fijo para que el .ics no cambie entre builds idénticos
}

ES = {
 'lang':'es', 'filename':'index.html', 'other':'en.html', 'otherlabel':'Read in English',
 'title':'De los datos abiertos al conocimiento compartido',
 'description':'Charla en línea de Arturo Sánchez Pineda para el Instituto de Ingeniería, Venezuela: {date}, {time}. Computación, automatización e inteligencia artificial para investigar y aprender.',
 'nav':['La charla','Proyectos','Recursos','Sobre Arturo'],
 'event':'Instituto de Ingeniería · Venezuela · Charla en línea',
 'held_label':'Charla realizada','materials':'Materiales y ejercicios','recording':'Ver la grabación',
 'school_nav':'Escuela','school_title':'La escuela: cuatro sesiones, un proyecto tuyo.',
 'school_text':'La charla continúa como un programa de formación: Git, GitHub, Codespaces, Python y asistentes de IA, aplicados desde el primer día a tu propio proyecto, con una dosis de seguridad en cada sesión.',
 'school_cta':'Ver el programa de la escuela',
 'link_note':'Enlace de conexión: por confirmar con la organización',
 'join':'Conectarse: Salas Virtuales FORMATEC',
 'room_note':'sala por confirmar',
 'calendar':'Añadir al calendario',
 'ics':'charla.ics',
 'ics_summary':'De los datos abiertos al conocimiento compartido — charla de Arturo Sánchez Pineda (Instituto de Ingeniería, Venezuela)',
 'ics_description':'Computación, automatización e inteligencia artificial para investigar y aprender. Charla en línea de Arturo Sánchez Pineda para el Instituto de Ingeniería, Venezuela. {time} ({offset}).',
 'ics_location':'En línea',
 'hero':'Más cerca<br>de la <em>ciencia.</em>',
 'subtitle':'De los datos abiertos al conocimiento compartido: computación, automatización e inteligencia artificial para investigar y aprender.',
 'role':'Físico · Infraestructura · Educación abierta',
 'cta':'Explorar los proyectos', 'read':'Leer la propuesta',
 'photo_label':'Conocimiento que cruza fronteras',
 'photo_alt':'Arturo imparte una actividad educativa con ATLAS Open Data en un aula en Venezuela.',
 'photo_caption':'Actividad educativa en Venezuela. Fotografía: ATLAS Collaboration / CERN.',
 'intro_label':'01 / La charla', 'intro_title':'La infraestructura,<br>al alcance de las personas.',
 'intro_note':'Una conversación sobre capacidades reales para estudiantes, docentes e investigadores en Venezuela y América Latina.',
 'intro':[
 '¿Cómo acercar las capacidades de un laboratorio internacional a un estudiante, un docente o un grupo de investigación en Venezuela? ¿Cómo aprovechar los datos, el software, la infraestructura y los modelos de inteligencia artificial disponibles para desarrollar una tesis, analizar información, preparar documentos o resolver un problema de nuestra comunidad?',
 'Esta presentación reúne experiencias de física de partículas, infraestructura científica, educación y trabajo comunitario para mostrar cómo convertir recursos disponibles en capacidades concretas. El propósito es <strong>acercar la infraestructura a las personas</strong>, reducir las dificultades técnicas para comenzar y permitir que estudiantes e investigadores concentren su esfuerzo en formular preguntas, interpretar resultados y producir conocimiento.',
 'La propuesta parte de una experiencia acumulada entre ATLAS y CERN, universidades latinoamericanas y europeas, comunidades de conocimiento abierto y la industria de inteligencia artificial. A través de proyectos desarrollados y propuestas en curso, se mostrará cómo combinar análisis de datos, programación, documentación y colaboración dentro de un proceso que otras personas puedan comprender, repetir y adaptar.'
 ],
 'quote':'Que una herramienta esté disponible es el comienzo. Poder usarla, comprenderla y compartir sus resultados es lo que crea capacidad.',
 'projects_label':'02 / Experiencias concretas', 'projects_title':'De una tesis<br>a una comunidad.',
 'projects_intro':'Datos de partículas, simulaciones, salud, mapas y formación. Cada proyecto abre una puerta a los materiales, el código o la experiencia que lo hizo posible.',
 'details':'Qué aporta este proyecto',
 'projects':[
 {'id':'atlas','category':'Física · Tesis · Datos abiertos','title':'ATLAS Open Data','image':'atlas-venezuela.webp','alt':'Formación con ATLAS Open Data en Venezuela.','credit':'ATLAS Collaboration / CERN.',
 'text':'Datos experimentales, software, documentación y acompañamiento para realizar investigación y formación universitaria desde Venezuela. Las tesis de Iskya, María y Oscar conectan estas herramientas con proyectos en la UCV y la ULA.',
 'detail':'Iskya García desarrolló su maestría en la UCV, bajo la supervisión de Arturo, estudiando candidatos a materia oscura con datos abiertos de ATLAS y simulaciones. María Di Domenico realizó su licenciatura en la UCV reconstruyendo masas de los bosones W, Z y Higgs con ROOT, Jupyter y SWAN. Sus resultados también se convirtieron en recursos educativos reutilizables. <strong>Oscar Alejandro Altuve Pabon (ULA)</strong> defendió su tesis de licenciatura el 1 de febrero de 2022, bajo la supervisión de Arturo Sánchez y Alberto Patiño. Estudió la optimización del análisis de Higgs en el canal H → ZZ* → 4ℓ a 13 TeV con ATLAS Open Data, ROOT/C++ y Jupyter. El trabajo se desarrolló en una máquina virtual para ejecutar los análisis localmente con menor dependencia de internet. El material está preservado en Zenodo y enlaza su código.',
 'links':[('Explorar los datos','atlas'),('Iskya y María en ATLAS','theses'),('Tesis de Iskya','iskya'),('Tesis de María','maria'),('Tesis de Oscar (ULA)','oscar'),('Código de Oscar','oscar-code')]},
 {'id': 'chep', 'category': 'CHEP 2018 · CHEP 2021 · Infraestructura educativa', 'title': 'De una memoria USB a infraestructura compartida', 'tile': ['Datos + herramientas', 'USB · Máquinas virtuales · JupyterHub', 'ATLAS Open Data · CHEP 2018 / 2021'], 'tone': 'blue', 'text': 'Acercar la infraestructura al estudiante es una línea de trabajo de años: llevar entornos listos para usar y facilitar que una institución los adapte a sus recursos.', 'detail': 'En CHEP 2018, Arturo presentó ATLAS Open Data y Open Key: datos, software, notebooks y documentación transportables en una memoria USB, con máquinas virtuales para trabajar donde la conectividad es limitada. Las diapositivas muestran su aplicación a formación y tesis en Venezuela. En 2021, Arturo Sánchez Pineda y Giovanni Guerrieri publicaron una propuesta de despliegue multiusuario con JupyterHub e infraestructura como código. Documenta una primera prueba con Terraform y OpenStack en CERN; los demás escenarios se presentan como propuestas. Para esta charla, el aprendizaje es práctico: entregar un entorno reproducible reduce el trabajo de instalación que cada estudiante debe repetir.', 'links': [('Contribución CHEP 2018', 'chep2018'), ('Diapositivas de 2018 (PDF)', 'chep2018-slides'), ('Artículo de 2021 (PDF)', 'chep2021'), ('DOI del artículo', 'chep2021-doi')]},
 {'id':'coafina','category':'Datos abiertos · Equipos · Mentoría','title':'Hackatón CoAfina','tile':['CoAfina','Aprender. Crear. Compartir.','América Latina · Colaboración abierta'],'tone':'blue',
 'text':'Estudiantes de distintos países y disciplinas se reúnen para resolver retos con datos abiertos, acompañados por mentores y una comunidad de aprendizaje.',
 'detail':'Coorganizado desde sus comienzos, CoAfina combina trabajo colaborativo, repositorios, documentación y presentación pública de resultados. Una actividad intensiva se convierte en proyectos reutilizables y relaciones que continúan después del evento. Creative Commons Venezuela, LA-CoNGA Physics, RedCLARA y CEDIA han formado parte de esta experiencia.',
 'links':[('Conocer CoAfina','coafina'),('Materiales en GitHub','coafina-code')]},
 {'id':'lago','category':'Infraestructura · Venezuela','title':'LAGO Mérida','image':'lago-mini.webp','class':'mini','alt':'Equipo Mac mini considerado en la propuesta de cómputo de LAGO Venezuela.','badge':'Propuesta de piloto','credit':'Equipo documentado en los materiales de la propuesta LAGO Venezuela.',
 'text':'Reutilizar equipos disponibles como recursos compartidos para estudiantes e investigadores: enviar un trabajo y recuperar resultados reproducibles.',
 'detail':'La propuesta plantea cómputo remoto con flujos automatizados que devuelven gráficos, informes y registros de ejecución. Es un servicio acotado para docencia y trabajos modestos, con responsabilidades claras sobre acceso, preservación y publicación de datos. El proyecto muestra cómo ampliar capacidades locales con recursos existentes.',
 'links':[('Ver la propuesta y el código','lago'),('Conocer LAGO','lago-project')]},
 {'id':'callejero','category':'Los Topos Cósmicos · Datos locales','title':'Callejero Villa Yacanto','image':'callejero.webp','class':'contain','alt':'Material del proyecto Callejero: trabajar desde el navegador con archivos, editor, tareas y control de cambios.','credit':'Material didáctico de Arturo Sánchez Pineda / Los Topos Cósmicos.',
 'text':'Un problema de la comunidad se convierte en una experiencia para revisar fuentes, registrar dudas y proponer cambios con trazabilidad.',
 'detail':'El flujo de trabajo utiliza GitHub y Codespaces para revisar un inventario de calles. Las contribuciones pasan por verificaciones automáticas y revisión humana. El estudiante aprende a explicar una decisión y a conservar la evidencia que la respalda; la validación técnica y la decisión municipal tienen responsabilidades distintas.',
 'links':[('Abrir el proyecto','callejero-site'),('Explorar el repositorio','callejero')]},
 {'id':'beam','category':'Los Topos Cósmicos · Simulación','title':'Beam4School','tile':['Una idea. Un experimento.','Propuesta → simulación → resultados','Los Topos Cósmicos'],'tone':'lime',
 'text':'Propuestas experimentales, simulaciones configurables y documentación reunidas en un proyecto que los estudiantes pueden explorar y mejorar.',
 'detail':'El objetivo es ofrecer un punto de entrada accesible a herramientas científicas exigentes. Los estudiantes relacionan los parámetros que eligen con los resultados obtenidos y documentan su razonamiento, mientras aprenden progresivamente la computación que sostiene el experimento.',
 'links':[('Explorar Beam4School','beam')]},
 {'id':'reality','category':'Fuentes · Análisis cívico · Publicación','title':'Mapa Civil / Reality Map','image':'reality-map.webp','alt':'Vista del proyecto Mapa Civil de la realidad geopolítica.','credit':'Visualización del proyecto Reality Map; geometría y lugares procedentes de su repositorio.',
 'text':'Un proyecto bilingüe para examinar cuestiones geopolíticas mediante estudios, fuentes y un registro de afirmaciones que el lector puede inspeccionar.',
 'detail':'El método distingue acontecimientos documentados, decisiones judiciales, hallazgos, posiciones oficiales, inferencias y pronósticos. La documentación versionada, las verificaciones y la publicación estática trasladan prácticas de reproducibilidad al análisis cívico. Las herramientas de IA pueden asistir; la clasificación y la revisión siguen en manos de personas.',
 'links':[('Leer los estudios','map'),('Ver el repositorio','map-code')]},
 {'id':'csc','category':'Escuelas · Software científico','title':'SILAFAE y CSC Chile','tile':['Correctitud.<br>Colaboración.<br>Rendimiento.','Ejercicios que siguen siendo útiles después del curso.','CERN School of Computing · SILAFAE'],'tone':'',
 'text':'Programación, control de versiones, pruebas, documentación, depuración y rendimiento conectados mediante ejercicios prácticos.',
 'detail':'El aprendizaje avanza desde obtener un resultado correcto hasta colaborar en su desarrollo y mejorar su ejecución. Los materiales de SILAFAE y de la CERN School of Computing en Chile pueden reutilizarse en otros cursos, tesis y proyectos científicos.',
 'links':[('Ejercicios CSC 2026','csc'),('Taller SILAFAE','silafae'),('La escuela en Chile','csc-event')]},
 {'id':'commons','category':'Creative Commons Venezuela · Salud','title':'Conocimiento abierto en acción','tile':['Salud<br>para todos','Evidencia científica → conocimiento accesible','Editatones · Wikipedia · Ciencia abierta'],'tone':'blue',
 'text':'Organizar comunidades para transformar evidencia científica en contenidos públicos y reutilizables, con reconocimiento de fuentes y autoría.',
 'detail':'Desde Creative Commons Venezuela se han impulsado alianzas, hackatones y editatones. Salud para todos, realizado con la OMS, Cornell y comunidades de conocimiento abierto, reunió expertos y voluntarios para trabajar en Wikipedia. La experiencia dio lugar a una publicación científica en 2026.',
 'links':[('Leer la publicación','health'),('Creative Commons y Arturo','cc')]},
 {'id':'education','category':'Cooperación · Formación regional','title':'CEVALE2VE y LA-CoNGA','tile':['Aprender<br>sin fronteras','Cursos, recursos y acompañamiento científico.','Venezuela ↔ América Latina ↔ Europa'],'tone':'lime',
 'text':'Cooperación entre investigadores, docentes e instituciones para acercar formación y recursos educativos a estudiantes latinoamericanos.',
 'detail':'Estas experiencias permiten examinar cómo sostener cursos, proyectos y vínculos académicos entre personas ubicadas en distintos países. El valor está en conectar infraestructura, materiales y acompañamiento humano para que el conocimiento pueda circular y mantenerse.',
 'links':[('El caso CEVALE2VE','cevale'),('LA-CoNGA Physics','laconga')]}
 ],
 'method_label':'03 / Un método que se puede adaptar','method_title':'Resolver una vez.<br>Compartir lo aprendido.',
 'method_intro':'Una tesis, un inventario municipal y un proyecto de salud comparten necesidades de datos, organización, cómputo, revisión y comunicación.',
 'steps':[
 ('Organizar','Git conserva la historia; las tareas, notas y fuentes explican las decisiones.'),
 ('Ejecutar','Jupyter y los entornos preparados conectan el razonamiento con el código y los datos.'),
 ('Comprobar','Las pruebas y la revisión humana permiten detectar errores y discutir los resultados.'),
 ('Compartir','Informes, documentos y materiales quedan conectados con la evidencia que los produjo.')],
 'method_body':[
 'La automatización permite ejecutar análisis, verificar cambios y generar informes de forma consistente. Las notas, los scripts, los datos y los documentos quedan conectados con las decisiones que llevaron a cada resultado.',
 'El principio que conecta estas experiencias es la <strong>generalización de soluciones</strong>: identificar necesidades comunes y desarrollar métodos que otros grupos puedan adaptar. Esta visión está recogida en las contribuciones a LAA-HECAP y LASF4RI, particularmente en la <a href="https://zenodo.org/records/13324266">propuesta de estrategias y servicios computacionales transversales para investigación y formación</a>.'
 ],
 'resources_label':'04 / Recursos e inteligencia artificial','resources_title':'Aprovechar lo disponible.<br>Conservar el criterio.',
 'resources_intro':'Conocer los recursos gratuitos y educativos, comprender sus condiciones y utilizarlos para fortalecer capacidades propias.',
 'resources_body':[
 'La presentación abordará cómo aprovechar plataformas como GitHub, parte de Microsoft, junto con herramientas abiertas e infraestructura académica. El interés es práctico y crítico: saber qué ofrecen, bajo qué condiciones y cómo mantener el trabajo documentado y trasladable a otros entornos.',
 'Los <strong>modelos de lenguaje</strong> pueden ayudar a explicar código, preparar borradores de scripts, proponer pruebas, mejorar documentación, adaptar materiales educativos y apoyar la lectura de textos. Su utilidad depende de formular bien las tareas, contrastar las fuentes y comprobar los resultados. El razonamiento, la autoría y la validación siguen siendo responsabilidad de las personas.'
 ],
 'resources':[
 ('Automatizar con Actions','La ejecución en runners estándar de GitHub es gratuita en repositorios públicos; el almacenamiento y otros servicios tienen límites propios.','Condiciones de GitHub Actions','actions'),
 ('Trabajar con Codespaces','Entornos preparados en el navegador, con cuotas incluidas para cuentas personales y condiciones según el plan.','Consultar las cuotas','codespaces'),
 ('Acceder a recursos educativos','Beneficios para estudiantes que cumplan los requisitos del programa. Conviene verificar las ofertas y su disponibilidad.','GitHub Student Developer Pack','education')],
 'closing':'La charla está dirigida a estudiantes, docentes, investigadores y personas que impulsan proyectos científicos, educativos o comunitarios. El objetivo es ofrecer ejemplos y métodos adaptables en Venezuela y la región: hacer que los recursos disponibles se conviertan en autonomía para aprender, investigar y producir conocimiento compartido.',
 'bio_label':'05 / Sobre el ponente','bio_title':'Una trayectoria entre<br>ciencia, infraestructura y educación.',
 'bio_summary':'Física de partículas, sistemas que hacen posible la investigación y comunidades que comparten lo aprendido.',
 'bio':[
 'Arturo Sánchez Pineda es físico venezolano, profesional de la ingeniería de infraestructura y educador. Su formación comenzó en la Universidad de Los Andes, en Mérida, donde cursó estudios de Física e Ingeniería y obtuvo su licenciatura en Física con distinción Magna Cum Laude. Continuó su formación investigadora en el LPNHE de la Université Paris-Diderot mediante el programa HELEN y obtuvo su doctorado en Física de Altas Energías en la Universidad de Nápoles Federico II en 2013. Su investigación doctoral se centró en la búsqueda del bosón de Higgs con ATLAS. <a href="https://twiki.org/p/pub/Main/ArturoSanchez/Arturo_Sanchez_Curriculum_June_2016.pdf">Trayectoria académica</a>.',
 'Su carrera científica incluye investigación y responsabilidades de computación en Nápoles e INFN, trabajo posdoctoral vinculado al ICTP, la Universidad de Udine e INFN, y desarrollo de infraestructura científica en LAPP dentro del proyecto europeo ESCAPE. Ha trabajado en análisis de datos de física de partículas, software científico, procesamiento distribuido y herramientas para facilitar el trabajo de otros investigadores.',
 'Formó parte de la colaboración ATLAS durante el descubrimiento del bosón de Higgs en 2012. El descubrimiento realizado por ATLAS y CMS confirmó experimentalmente el mecanismo teórico reconocido con el <strong>Premio Nobel de Física de 2013, otorgado a François Englert y Peter Higgs</strong>. El posterior artículo conjunto sobre la masa del Higgs, publicado en 2015 con 5.154 contribuyentes, fue reconocido por Guinness World Records por su número de participantes. <a href="https://www.nobelprize.org/prizes/physics/2013/press-release/">Nobel de Física</a> · <a href="https://www.guinnessworldrecords.com/world-records/421538-most-contributors-to-a-research-paper">Récord Guinness</a>.',
 'Fue administrador de sistemas de la infraestructura de selección y adquisición de datos de ATLAS en el CERN, dentro del pequeño equipo especializado responsable de sostener sistemas esenciales para el funcionamiento del experimento. Esta responsabilidad le permitió unir la perspectiva del investigador que necesita analizar datos con la del profesional que mantiene la infraestructura para hacerlo posible.',
 'Como cofundador y coordinador de ATLAS Open Data, contribuyó a acercar datos, software, documentación y formación a estudiantes y docentes fuera de la colaboración. Su trayectoria educativa incluye docencia universitaria, dirección y acompañamiento de trabajos de grado y maestría, formación de estudiantes y participación como profesor en escuelas internacionales, incluida la CERN School of Computing en Chile. <a href="https://atlas.cern/authors/arturo-sanchez-pineda">Perfil en ATLAS</a>.',
 'Es cofundador de CEVALE2VE y del capítulo Creative Commons Venezuela, del que es representante y desde el que impulsa iniciativas de educación y conocimiento abierto. Ha contribuido a LA-CoNGA Physics, coorganiza CoAfina y participa en esfuerzos regionales de LAA-HECAP y LASF4RI para fortalecer la formación y la infraestructura científica. Su trabajo combina coordinación de comunidades, mentoría, licencias abiertas, documentación y producción colaborativa de recursos. <a href="https://creativecommons.org/2021/08/24/meet-the-cc-summit-presenter-arturo-sanchez-pineda/">Perfil en Creative Commons</a>.',
 'Actualmente dirige Infraestructura y Operaciones de TI en INAIT, empresa suiza de inteligencia artificial, donde trabaja en computación en la nube, automatización, seguridad, continuidad operativa y gestión de recursos. Mantiene una actividad científica y educativa mediante publicaciones, proyectos, enseñanza y colaboración internacional. Su artículo de 2026 sobre Salud para todos, como primer autor junto con colaboradores de la OMS y Cornell y con afiliación a INAIT, ofrece un ejemplo concreto de esa continuidad entre industria, investigación y conocimiento abierto. <a href="https://www.alanrevista.org/ediciones/2026/1/art-6">Publicación</a>.',
 'El hilo conductor de su trayectoria es convertir experiencia técnica especializada en herramientas y oportunidades que otras personas puedan utilizar: acercar la infraestructura al estudiante y al investigador, automatizar tareas repetitivas y desarrollar soluciones reutilizables que mantengan el rigor científico y sean sencillas de adoptar.'
 ],
 'footer':'Una charla para acercar recursos y personas.', 'repo_label':'Código de esta página',
 'credits_title':'Imágenes, fuentes y créditos',
 'credits':'Las fotografías y materiales se muestran como documentación de los proyectos. Foto de formación: ATLAS Collaboration / CERN, tomada del artículo enlazado. Equipo LAGO y lámina del Callejero: materiales del proyecto aportados por Arturo. Mapa: geometría de Natural Earth y datos del repositorio Reality Map. Tipografías IBM Plex Sans y Newsreader bajo SIL Open Font License. Los nombres de instituciones y plataformas identifican colaboraciones y recursos; no implican patrocinio de esta charla.',
 'footer_note':'Material de consulta en español e inglés. Las condiciones de los servicios pueden cambiar; sus enlaces remiten a la documentación oficial.',
 'skip':'Saltar al contenido'
}

EN = {
 'lang':'en', 'filename':'en.html', 'other':'index.html', 'otherlabel':'Leer en español',
 'title':'From Open Data to Shared Knowledge',
 'description':'An online talk by Arturo Sánchez Pineda for Instituto de Ingeniería, Venezuela: {date}, {time}. Computing, automation and artificial intelligence for research and education.',
 'nav':['The talk','Projects','Resources','About Arturo'],
 'event':'Instituto de Ingeniería · Venezuela · Online talk',
 'held_label':'Talk held','materials':'Materials and exercises','recording':'Watch the recording',
 'school_nav':'School','school_title':'The school: four sessions, one project of yours.',
 'school_text':'The talk continues as a training programme: Git, GitHub, Codespaces, Python and AI assistants, applied from day one to your own project, with a dose of security in every session.',
 'school_cta':'See the school programme',
 'link_note':'Meeting link: to be confirmed with the organisers',
 'join':'Join: FORMATEC virtual rooms',
 'room_note':'room to be confirmed',
 'calendar':'Add to calendar',
 'ics':'talk.ics',
 'ics_summary':'From Open Data to Shared Knowledge — talk by Arturo Sánchez Pineda (Instituto de Ingeniería, Venezuela)',
 'ics_description':'Computing, automation and artificial intelligence for research and education. An online talk by Arturo Sánchez Pineda for Instituto de Ingeniería, Venezuela. {time} ({offset}).',
 'ics_location':'Online',
 'hero':'Bringing science<br><em>closer.</em>',
 'subtitle':'From open data to shared knowledge: computing, automation and artificial intelligence for research and education.',
 'role':'Physics · Infrastructure · Open education',
 'cta':'Explore the projects', 'read':'Read about the talk',
 'photo_label':'Knowledge across borders',
 'photo_alt':'Arturo teaching at an ATLAS Open Data educational event in Venezuela.',
 'photo_caption':'Educational activity in Venezuela. Photograph: ATLAS Collaboration / CERN.',
 'intro_label':'01 / The talk', 'intro_title':'Infrastructure<br>within people’s reach.',
 'intro_note':'A conversation about practical capabilities for students, educators and researchers in Venezuela and Latin America.',
 'intro':[
 'How can we bring the capabilities of an international laboratory closer to a student, educator or research group in Venezuela? How can available data, software, infrastructure and language models help us develop a thesis, analyse information, prepare documents or address a problem in our community?',
 'This presentation brings together experiences in particle physics, scientific infrastructure, education and community work to show how available resources can become practical capabilities. Its purpose is to <strong>bring infrastructure closer to people</strong>, reduce the technical barriers to getting started and help students and researchers focus on asking questions, interpreting results and producing knowledge.',
 'The approach draws on experience across ATLAS and CERN, Latin American and European universities, open-knowledge communities and the AI industry. Through completed projects and ongoing proposals, the talk shows how to combine data analysis, programming, documentation and collaboration into a process others can understand, reproduce and adapt.'
 ],
 'quote':'Making a tool available is a beginning. Being able to use it, understand it and share its results is what builds capacity.',
 'projects_label':'02 / Practical experiences', 'projects_title':'From a thesis<br>to a community.',
 'projects_intro':'Particle data, simulations, health, maps and education. Each project opens a door to the materials, code or experience that made it possible.',
 'details':'What this project contributes',
 'projects':[
 {'id':'atlas','category':'Physics · Theses · Open data','title':'ATLAS Open Data','image':'atlas-venezuela.webp','alt':'ATLAS Open Data education in Venezuela.','credit':'ATLAS Collaboration / CERN.',
 'text':'Experimental data, software, documentation and mentoring that enable university research and learning from Venezuela. Theses by Iskya, María and Oscar connect these tools with projects at UCV and ULA.',
 'detail':'Iskya García completed her master’s work at UCV under Arturo’s supervision, studying dark-matter candidates with ATLAS open data and simulations. María Di Domenico completed her undergraduate thesis at UCV by reconstructing W, Z and Higgs boson masses using ROOT, Jupyter and SWAN. Their work also became reusable educational material. <strong>Oscar Alejandro Altuve Pabon (ULA)</strong> defended his undergraduate thesis on 1 February 2022, supervised by Arturo Sánchez and Alberto Patiño. He studied optimisation of Higgs analysis in the H → ZZ* → 4ℓ channel at 13 TeV using ATLAS Open Data, ROOT/C++ and Jupyter. A virtual machine supported local analysis with reduced reliance on internet connectivity. The material is preserved in Zenodo, with a link to its code.',
 'links':[('Explore the data','atlas'),('Iskya and María on ATLAS','theses'),('Iskya’s thesis','iskya'),('María’s thesis','maria'),('Oscar’s thesis (ULA)','oscar'),('Oscar’s code','oscar-code')]},
 {'id': 'chep', 'category': 'CHEP 2018 · CHEP 2021 · Educational infrastructure', 'title': 'From a USB drive to shared infrastructure', 'tile': ['Data + tools', 'USB · Virtual machines · JupyterHub', 'ATLAS Open Data · CHEP 2018 / 2021'], 'tone': 'blue', 'text': 'Bringing infrastructure closer to students is a long-standing line of work: provide ready-to-use environments that institutions can adapt to their resources.', 'detail': 'At CHEP 2018, Arturo presented ATLAS Open Data and Open Key: data, software, notebooks and documentation carried on a USB drive, with virtual machines for places with limited connectivity. The slides show applications in training and theses in Venezuela. In 2021, Arturo Sánchez Pineda and Giovanni Guerrieri published a proposal for multi-user deployment with JupyterHub and infrastructure as code. It documents an initial Terraform and OpenStack proof of concept at CERN; other scenarios remain proposals. The practical lesson for this talk: delivering a reproducible environment reduces the setup work each student must repeat.', 'links': [('CHEP 2018 contribution', 'chep2018'), ('2018 slides (PDF)', 'chep2018-slides'), ('2021 paper (PDF)', 'chep2021'), ('Paper DOI', 'chep2021-doi')]},
 {'id':'coafina','category':'Open data · Teams · Mentoring','title':'CoAfina Hackathon','tile':['CoAfina','Learn. Create. Share.','Latin America · Open collaboration'],'tone':'blue',
 'text':'Students from different countries and disciplines work on open-data challenges with mentors and a wider learning community.',
 'detail':'Co-organised from its beginnings, CoAfina combines collaborative work, repositories, documentation and public demonstrations. An intensive event becomes reusable projects and relationships that continue afterwards. Creative Commons Venezuela, LA-CoNGA Physics, RedCLARA and CEDIA have contributed to this experience.',
 'links':[('Discover CoAfina','coafina'),('Materials on GitHub','coafina-code')]},
 {'id':'lago','category':'Infrastructure · Venezuela','title':'LAGO Mérida','image':'lago-mini.webp','class':'mini','alt':'A Mac mini considered in the LAGO Venezuela computing proposal.','badge':'Pilot proposal','credit':'Hardware documented in the LAGO Venezuela proposal materials.',
 'text':'Repurposing available computers as shared resources for students and researchers: submit a job and retrieve reproducible results.',
 'detail':'The proposal describes remote computing with automated workflows returning plots, reports and execution records. It is a bounded service for teaching and modest workloads, with clear responsibilities for access, preservation and data publication. It explores how existing equipment can expand local capabilities.',
 'links':[('Explore the proposal and code','lago'),('About LAGO','lago-project')]},
 {'id':'callejero','category':'Los Topos Cósmicos · Local data','title':'Villa Yacanto Street Inventory','image':'callejero.webp','class':'contain','alt':'Teaching material showing browser-based files, editing, tasks and version control for the street inventory.','credit':'Teaching material by Arturo Sánchez Pineda / Los Topos Cósmicos. Spanish original.',
 'text':'A community problem becomes an opportunity to examine sources, document uncertainty and propose traceable changes.',
 'detail':'The workflow uses GitHub and Codespaces to review a street inventory. Contributions receive automated checks and human review. Students learn to explain a decision and preserve its supporting evidence; technical validation and municipal decisions have distinct responsibilities.',
 'links':[('Open the project','callejero-site'),('Explore the repository','callejero')]},
 {'id':'beam','category':'Los Topos Cósmicos · Simulation','title':'Beam4School','tile':['An idea. An experiment.','Proposal → simulation → results','Los Topos Cósmicos'],'tone':'lime',
 'text':'Experimental proposals, configurable simulations and documentation in a shared project students can explore and improve.',
 'detail':'The aim is an approachable entry point to demanding scientific tools. Students connect their parameter choices to the results and document their reasoning, progressively learning the computing that supports the experiment.',
 'links':[('Explore Beam4School','beam')]},
 {'id':'reality','category':'Sources · Civic analysis · Publishing','title':'Reality Map / Mapa Civil','image':'reality-map.webp','alt':'A view of the Civilian Geopolitical Reality Map project.','credit':'Reality Map visualisation; geography and locations drawn from its repository.',
 'text':'A bilingual project examining geopolitical issues through studies, sources and a claim ledger that readers can inspect.',
 'detail':'The method distinguishes documented events, court decisions, findings, official positions, inferences and forecasts. Versioned documentation, checks and static publishing bring reproducibility practices into civic analysis. AI tools can assist; classification and review remain human responsibilities.',
 'links':[('Read the studies','map-en'),('Explore the repository','map-code')]},
 {'id':'csc','category':'Schools · Scientific software','title':'SILAFAE and CSC Chile','tile':['Correctness.<br>Collaboration.<br>Performance.','Exercises that remain useful after the course.','CERN School of Computing · SILAFAE'],'tone':'',
 'text':'Programming, version control, testing, documentation, debugging and performance connected through practical exercises.',
 'detail':'Learning progresses from obtaining a correct result to collaborating on its development and improving its execution. Materials from SILAFAE and the CERN School of Computing in Chile can be reused in other courses, theses and research projects.',
 'links':[('CSC 2026 exercises','csc'),('SILAFAE workshop','silafae'),('The school in Chile','csc-event')]},
 {'id':'commons','category':'Creative Commons Venezuela · Health','title':'Open knowledge in action','tile':['Health<br>for All','Scientific evidence → accessible knowledge','Editathons · Wikipedia · Open science'],'tone':'blue',
 'text':'Organising communities to turn scientific evidence into public, reusable knowledge, with sources and authorship acknowledged.',
 'detail':'Creative Commons Venezuela has supported partnerships, hackathons and editathons. Health for All, developed with WHO, Cornell and open-knowledge communities, brought experts and volunteers together to work on Wikipedia. The experience resulted in a scientific publication in 2026.',
 'links':[('Read the publication','health'),('Creative Commons and Arturo','cc')]},
 {'id':'education','category':'Cooperation · Regional education','title':'CEVALE2VE and LA-CoNGA','tile':['Learning<br>across borders','Courses, resources and scientific mentoring.','Venezuela ↔ Latin America ↔ Europe'],'tone':'lime',
 'text':'Cooperation among researchers, educators and institutions to bring training and educational resources to Latin American students.',
 'detail':'These experiences help examine how courses, projects and academic relationships can be sustained across countries. Their value lies in connecting infrastructure, materials and human support so knowledge can circulate and endure.',
 'links':[('The CEVALE2VE case','cevale'),('LA-CoNGA Physics','laconga')]}
 ],
 'method_label':'03 / A method others can adapt','method_title':'Solve a problem.<br>Share what you learn.',
 'method_intro':'A thesis, a municipal inventory and a health project share needs for data, organisation, computing, review and communication.',
 'steps':[
 ('Organise','Git preserves history; tasks, notes and sources explain the decisions.'),
 ('Run','Jupyter and prepared environments connect reasoning with code and data.'),
 ('Check','Tests and human review help detect errors and discuss results.'),
 ('Share','Reports, documents and teaching materials remain connected to their evidence.')],
 'method_body':[
 'Automation makes it possible to run analyses, check changes and produce reports consistently. Notes, scripts, data and documents remain connected to the decisions behind each result.',
 'The connecting principle is <strong>generalising solutions</strong>: identifying shared needs and developing methods other groups can adapt. This vision informs contributions to LAA-HECAP and LASF4RI, particularly the <a href="https://zenodo.org/records/13324266">proposal for transversal computing strategies and services for research and training</a>.'
 ],
 'resources_label':'04 / Resources and artificial intelligence','resources_title':'Use what is available.<br>Keep your judgement.',
 'resources_intro':'Understand free and educational resources, their conditions and how they can strengthen your own capabilities.',
 'resources_body':[
 'The talk examines platforms such as GitHub, part of Microsoft, alongside open tools and academic infrastructure. The approach is practical and critical: understand what they offer, under which conditions, and how to keep work documented and portable to other environments.',
 '<strong>Language models</strong> can help explain code, draft scripts, propose tests, improve documentation, adapt teaching materials and support reading. Their usefulness depends on defining tasks clearly, checking sources and validating results. Reasoning, authorship and validation remain people’s responsibilities.'
 ],
 'resources':[
 ('Automate with Actions','Standard GitHub-hosted runners are free for public repositories; storage and other services have their own limits.','GitHub Actions conditions','actions'),
 ('Work with Codespaces','Prepared browser-based environments, with included quotas for personal accounts and conditions depending on the plan.','Check the quotas','codespaces'),
 ('Explore educational resources','Benefits for students who meet programme requirements. Check the offers and their availability.','GitHub Student Developer Pack','education')],
 'closing':'The talk is for students, educators, researchers and people developing scientific, educational or community projects. It offers examples and methods adaptable in Venezuela and the region: turning available resources into the autonomy to learn, investigate and produce shared knowledge.',
 'bio_label':'05 / About the speaker','bio_title':'A career across science,<br>infrastructure and education.',
 'bio_summary':'Particle physics, systems that make research possible, and communities that share what they learn.',
 'bio':[
 'Arturo Sánchez Pineda is a Venezuelan physicist, infrastructure engineering professional and educator. His education began at Universidad de Los Andes in Mérida, where he pursued Physics and Engineering studies and graduated in Physics with Magna Cum Laude honours. He continued his research training at LPNHE, Université Paris-Diderot, through the HELEN programme, and earned his PhD in High Energy Physics at the University of Naples Federico II in 2013. His doctoral research focused on Higgs-boson searches with ATLAS. <a href="https://twiki.org/p/pub/Main/ArturoSanchez/Arturo_Sanchez_Curriculum_June_2016.pdf">Academic background</a>.',
 'His scientific career includes research and computing responsibilities in Naples and INFN, postdoctoral work associated with ICTP, the University of Udine and INFN, and scientific-infrastructure development at LAPP within the European ESCAPE project. He has worked on particle-physics data analysis, scientific software, distributed processing and tools that support other researchers.',
 'He was a member of the ATLAS Collaboration during the discovery of the Higgs boson in 2012. The discovery by ATLAS and CMS experimentally confirmed the theoretical mechanism recognised by the <strong>2013 Nobel Prize in Physics awarded to François Englert and Peter Higgs</strong>. The subsequent joint Higgs-mass paper, published in 2015 with 5,154 contributors, was recognised by Guinness World Records for its number of contributors. <a href="https://www.nobelprize.org/prizes/physics/2013/press-release/">Nobel Prize</a> · <a href="https://www.guinnessworldrecords.com/world-records/421538-most-contributors-to-a-research-paper">Guinness record</a>.',
 'He served as a system administrator for ATLAS’s Trigger and Data Acquisition infrastructure at CERN, within the small specialist team maintaining systems essential to the experiment. This responsibility connected the perspective of a researcher analysing data with that of the professional maintaining the infrastructure that makes the analysis possible.',
 'As co-founder and coordinator of ATLAS Open Data, he helped bring data, software, documentation and training to students and educators outside the collaboration. His educational work includes university teaching, thesis supervision and mentoring at undergraduate and master’s levels, student training and lecturing at international schools, including the CERN School of Computing in Chile. <a href="https://atlas.cern/authors/arturo-sanchez-pineda">ATLAS profile</a>.',
 'He is a co-founder of CEVALE2VE and Creative Commons Venezuela, representing the chapter and supporting education and open-knowledge initiatives. He has contributed to LA-CoNGA Physics, co-organises CoAfina and participates in LAA-HECAP and LASF4RI efforts to strengthen regional education and scientific infrastructure. His work combines community coordination, mentoring, open licensing, documentation and collaborative resource development. <a href="https://creativecommons.org/2021/08/24/meet-the-cc-summit-presenter-arturo-sanchez-pineda/">Creative Commons profile</a>.',
 'He currently leads Infrastructure and IT Operations at INAIT, a Swiss AI company, working on cloud computing, automation, security, operational continuity and resource management. He continues producing scientific and educational work through publications, projects, teaching and international collaboration. His first-authored 2026 paper on Health for All, with WHO and Cornell collaborators and an INAIT affiliation, provides a concrete example of this continuity between industry, research and open knowledge. <a href="https://www.alanrevista.org/ediciones/2026/1/art-6">Publication</a>.',
 'The connecting thread in his career is turning specialised technical experience into tools and opportunities others can use: bringing infrastructure closer to students and researchers, automating repetitive work, and developing reusable solutions that preserve scientific rigour and are straightforward to adopt.'
 ],
 'footer':'A talk connecting resources and people.', 'repo_label':'This website’s code',
 'credits_title':'Images, sources and credits',
 'credits':'Photographs and materials document the projects. Teaching photograph: ATLAS Collaboration / CERN, from the linked article. LAGO equipment and street-inventory slide: project materials supplied by Arturo. Map: Natural Earth geometry and Reality Map repository data. IBM Plex Sans and Newsreader fonts are distributed under the SIL Open Font License. Institution and platform names identify collaborations and resources; they do not imply sponsorship of this talk.',
 'footer_note':'Reference material in Spanish and English. Service conditions may change; resource links point to official documentation.',
 'skip':'Skip to content'
}


ES.update({
 'takeaway_title':'Te llevas un repositorio que funciona.',
 'takeaway_text':'Este mismo repositorio reúne tres ejercicios: analizar datos, crear un gráfico y generar un PDF automáticamente desde Markdown e imágenes. Puedes clonarlo, ejecutar los scripts y empezar tus propios prototipos. Con esa misma cuenta de GitHub empieza la escuela.',
 'takeaway_cta':'Abrir el repositorio y los ejercicios',
})
EN.update({
 'takeaway_title':'Take home a working repository.',
 'takeaway_text':'This same repository contains three exercises: analyse data, create a chart and automatically generate a PDF from Markdown and images. Clone it, run the scripts and begin prototyping your own projects. That same GitHub account is where the school begins.',
 'takeaway_cta':'Open the repository and exercises',
})


# Practical benefits are the focus of the talk, before the speaker biography.
ES['intro'] = [
 'Investigar y enseñar suele exigir mucho más que analizar datos: hay que preparar un entorno, escribir scripts, ordenar archivos, registrar decisiones y mantener actualizados gráficos, informes y materiales. Esta charla muestra cómo conectar esas tareas en un proceso sencillo que permita dedicar más tiempo a las preguntas y a la interpretación de los resultados.',
 'Los participantes aprenderán para qué sirven Git y GitHub al conservar versiones de código, datos y documentos; cómo usar scripts de Python para repetir un análisis; y cómo automatizar tareas con GitHub Actions. Un cambio en los datos puede producir un nuevo gráfico; un cambio en un texto Markdown o en una imagen puede generar un nuevo PDF. Cada resultado queda asociado a la versión de los archivos que lo produjo.',
 'El repositorio de esta misma presentación será también el material práctico que cada participante podrá clonar o copiar en su cuenta. Contiene carpetas sencillas para datos, ejemplos, imágenes y ejercicios, junto con tres actividades guiadas: <strong>analizar un CSV, crear un gráfico y generar un PDF desde Markdown e imágenes</strong>. Se puede empezar cambiando un valor, un título o una fotografía, y adaptar después el ejemplo a una tesis, una clase o un proyecto comunitario.',
 'Se discutirá también cómo utilizar cuadernos de análisis, notas y modelos de lenguaje para comprender código, preparar scripts y documentar el trabajo, comprobando sus resultados. El objetivo es aprender a aprovechar recursos disponibles con criterio, reconocer qué tareas se repiten entre proyectos y convertir una solución particular en un punto de partida que otras personas puedan reutilizar. La escuela continúa este recorrido en cuatro sesiones.'
]
EN['intro'] = [
 'Research and teaching involve much more than data analysis: setting up an environment, writing scripts, organising files, recording decisions and keeping charts, reports and learning materials up to date. This talk connects those tasks in a simple process so that more time can go into asking questions and interpreting results.',
 'Participants will explore how Git and GitHub preserve versions of code, data and documents, how Python scripts make an analysis repeatable, and how GitHub Actions automates routine work. Changing the data can produce a new chart; changing Markdown text or an image can generate a new PDF. Each result is associated with the version of the files that produced it.',
 'This presentation repository is also the practical material participants can clone or fork into their own account. Simple folders for data, examples, images and exercises support three guided activities: <strong>analyse a CSV, create a chart and generate a PDF from Markdown and images</strong>. Begin by changing a value, title or photograph, then adapt the example to a thesis, class or community project.',
 'The talk also considers notebooks, research notes and language models as tools for understanding code, preparing scripts and documenting work while checking the results. The aim is to use available resources thoughtfully, recognise recurring tasks across projects and turn a particular solution into a starting point others can reuse. The school continues this path in four sessions.'
]

ES['credits'] += ' Código original: MIT. Texto y materiales originales de Arturo: CC BY 4.0; se conservan las excepciones de terceros. <a href="https://github.com/artfisica/presentacion-Instituto-de-Ingenieria-Venezuela/blob/main/LICENSE">Licencias</a> · <a href="https://github.com/artfisica/presentacion-Instituto-de-Ingenieria-Venezuela/blob/main/CITATION.cff">Cómo citar</a>.'
EN['credits'] += ' Original code: MIT. Arturo’s original text and materials: CC BY 4.0; third-party exceptions are retained. <a href="https://github.com/artfisica/presentacion-Instituto-de-Ingenieria-Venezuela/blob/main/LICENSE">Licenses</a> · <a href="https://github.com/artfisica/presentacion-Instituto-de-Ingenieria-Venezuela/blob/main/CITATION.cff">Citation</a>.'
