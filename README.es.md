# Lente del cliente

Una skill de Claude para quien tiene su propia consulta (coach, terapeuta, fisioterapeuta, dietista). Sienta a **ocho clientes inventados pero reconocibles** de tu consulta en una sala de espera, construidos con lo que dicen tus clientes de verdad, y les deja reaccionar a un precio, una idea, un nombre, tu web o un correo. Ligera y rápida, para contrastar ideas. Guardas el panel como archivo de texto en tu proyecto de Claude, para tenerlo listo en cada conversación siguiente.

Es una primera ronda rápida, no una investigación. Cada pregunta termina con una prueba pequeña para hacer esta semana con personas reales.

## Instalar

1. Descarga `clientbril.zip` de la [última versión](https://github.com/praktijkwerkbank/clientbril/releases/latest), en Assets.
2. En Claude, ve a Ajustes, Capacidades (Settings, Capabilities) y activa la ejecución de código ("Code execution and file creation" o "Create and edit files"), para que la skill pueda dibujar la sala de espera.
3. En la barra lateral, abre Plugins, haz clic en Add y luego en Upload plugin, y elige el zip. ¿Tu barra lateral todavía muestra Customize? Entonces súbelo en Customize, Skills.
4. En un proyecto de tu consulta, escribe: "Crea mi panel de clientes".
5. Pon el archivo de texto que recibes (`mi-panel-de-clientes.md`) en el conocimiento del proyecto. Después de cada pregunta nueva, sustitúyelo por la versión nueva.

## Qué obtienes

- Ocho clientes que de verdad son distintos, dos de ellos en una silla del no: defienden la razón más fuerte para no comprar. La ficha describe a la persona, no tu oferta, así que el panel sirve para cada pregunta siguiente.
- Una primera conversación corta de cuatro preguntas. ¿Todavía sin clientes? Reconoces frases típicas y Claude lee tu web y reseñas públicas.
- Tres modos: una pregunta al panel, una mesa redonda y practicar la primera llamada.
- Una página por pregunta, como mucho un A4: tres frases, las objeciones de más peso, quién dice qué y un bloque de prueba (una apuesta, una pregunta para tres clientes reales, la prueba más pequeña y una regla para parar con fecha).
- Sin falsa precisión: la sensación de precio en palabras, y un aviso cuando el panel es sospechosamente positivo.
- Una sala de espera visual (`clientenpanel.html`) con un índice de tus preguntas y un archivo de texto para el conocimiento de tu proyecto.

## Privacidad

Nunca pegues nombres ni nada que permita reconocer a un cliente real. La skill te lo recuerda.

Hecho por Jens Kemna, Praktijkwerkbank (praktijkwerkbank.nl). Textos CC BY 4.0, código MIT (ver LICENSE). Tal cual: ver BOUWPAKKET.md.
