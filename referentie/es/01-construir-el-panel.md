# 01 Construir el panel: la entrevista y las ocho fichas

## La entrevista: cuatro preguntas, una por mensaje

Lee tú primero la web (portada, oferta y precios, sobre mí, `/sitemap.xml`) y deja que el profesional solo confirme lo que encontraste.

1. **¿Qué haces y para quién?** Con palabras normales, no con el eslogan de la web.
2. **¿Qué ofreces y cuánto cuesta?** También lo que es gratis.
3. **Cinco frases literales de clientes.** De una consulta, un correo, una reseña. Sin nada reconocible.
4. **¿Quién se va o no llega nunca?** ¿Con el precio, en la primera llamada, tras una sesión?

Guarda las respuestas en `intake`, para no volver a preguntarlas.

**Si alguien pega algo reconocible**, díselo con amabilidad, no lo repitas y usa solo la parte anónima.

### ¿Todavía sin clientes o sin frases?

No inventes un panel de la nada. Sigue este orden:
- **Reconocer:** escribe diez frases que los clientes de esta profesión y este país suelen decir (ver `03`). El profesional elige las que reconoce. Esas cuentan como `herkend`.
- **Lenguaje público:** con la búsqueda web de Claude, cuatro búsquedas como mucho: reseñas de colegas y un foro donde la gente pida esta ayuda. Quédate con el tono, nunca con nombres, y reescríbelo. Esas cuentan como `markt`.
- **Lo demás es una suposición.** Dilo. Si no hay frases propias ni de mercado, pon `"op_aannames": true`.

## Las ocho fichas

**La ficha habla de la persona, nunca de tu oferta.** Ni nombres de productos, ni tus precios, ni reacciones a una idea: eso va en una pregunta. Así el panel sirve para todas las preguntas siguientes.

| Campo | Qué va dentro |
|---|---|
| `kop` | Su problema con su propio tono, puede sacar una sonrisa |
| `situatie` | Trabajo, dónde vive, qué ha pasado, en dos frases |
| `waarom_nu` | Lo que le hace buscar justo esta semana |
| `geprobeerd` | Lo que ya hizo, también lo gratis y no hacer nada |
| `zegt` | Una o dos frases. La primera sale de una frase real de cliente, algo reescrita |
| `geld` | Cómo piensa en el dinero, con sus palabras, sin tus precios |
| `haakt_af` | Lo que en general le echa para atrás: jerga, textos largos, una promesa |
| `vindt_je` | Dónde busca ayuda: médico de cabecera, Instagram, una amiga |
| `nachtelijk_googelen` | Lo que busca en Google a las dos de la mañana |
| `dimensies` | Cuatro números de 0 a 100, ver abajo |

**El reparto de ocho:** unos cuatro clientes núcleo, dos indecisos, un caso límite (alguien para quien no eres el sitio adecuado, para practicar decir que no y derivar) y, si encaja, un derivador o una pareja que decide con ellos.

**Dos sillas del no.** Pon `"nee_stoel": true` en dos clientes. Defienden la razón más fuerte para no comprar en esta consulta: el escéptico, quien quiere algo distinto de lo que ofreces, quien ya compró algo una vez y nunca lo usó. No son una caricatura: tienen una razón de verdad.

**Cuatro dimensiones,** repartidas lo más distintas posible:
- `geld`: 0 = va muy justo de dinero, 100 = si ayuda, el precio da igual
- `fase`: 0 = acaba de pasar, tiene que parar ya, 100 = viene de hace años
- `hulp`: 0 = nunca ha pedido ayuda, 100 = ya lo ha probado casi todo
- `scepsis`: 0 = se cree rápido lo que le prometen, 100 = quiere pruebas

Si una escala encaja mal con esta consulta, reformúlala arriba en el panel (`dimensies` con `links` y `rechts`).

## Comprueba antes de enseñar nada

1. **Cada ficha sale de una frase real.** Cada frase real, dos veces como mucho y cada vez dicha de otra manera.
2. **Ninguna ficha en el mismo sitio que otra.** El script avisa si hay poca diferencia.
3. **Nada de caricaturas.** Todo el mundo tiene una razón para decir que sí y otra para decir que no.
4. **Sin vulnerabilidad apilada.** No una sola persona pobre, enferma, sola y mayor. La edad no es una debilidad.
5. **Cuidado que encaje.** El caso límite muestra dónde está tu límite. Las señales de alarma van hoy mismo al médico, y la empresa solo entra a través del servicio de prevención o el médico del trabajo.
6. **Nada reconocible** de la entrevista en una ficha.
7. **¿Quién falta?** Enseña los ocho `kop` en una lista y pregunta: ¿quién viene a menudo y no está aquí? Cambia una ficha como mucho, una sola vez. Si el panel ya ha respondido preguntas, la ficha antigua pasa a `archief` y el cliente nuevo recibe un número nuevo. Si no, las respuestas antiguas quedan a nombre del nuevo.

## Humor

Solo en `kop` y en `nachtelijk_googelen`. Reírse de la situación, nunca de la persona, el dolor, el cuerpo, la cultura o el dinero. Los casos límite y los derivadores nunca son el chiste. Si dudas, quítalo.
