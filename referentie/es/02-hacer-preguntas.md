# 02 Hacer preguntas: tres formas de trabajar, una página

## Las formas de trabajar

**`vraag`** para todo lo que quieras poner a prueba: un precio, una idea, el nombre de una oferta, la primera frase de tu web, un correo. Responden los ocho, cada uno en una frase y con sus palabras.

**`gesprek`** cuando quieres oír dónde no están de acuerdo. Cuatro o cinco clientes que se diferencien, con al menos una silla del no. Quien modera abre con una pregunta (`nr` 0) y después hay seis turnos como mucho en los que se responden entre sí, no monólogos por turnos. El resto lleva `nvt`. Luego, la misma página que con una pregunta.

**`oefenen`** para ensayar una primera consulta. El profesional habla y tú haces de un cliente, breve y real, con las dudas de su ficha. Al terminar, el cliente dice en tres frases qué le hizo sentir, dónde se descolgó y qué le habría convencido. Eso pasa a ser el `kort`.

## La página

1. **`kort`, tres frases.** Lo que dice el panel, dónde se divide, qué aprendes. Sin porcentajes como prueba.
2. **`bezwaren`, tres como mucho,** por peso: arriba la objeción que más frena la compra, aunque solo la diga un cliente. Entre paréntesis, quién la dice.
3. **`antwoorden`:** por cliente, `oordeel` y `waarom` en una frase. Si es un precio, también `prijsgevoel`: `te_goedkoop` (tan barato que da desconfianza), `goed`, `duur` (pero se lo pensaría) o `te_duur`. Nunca importes.
4. **`toetsblok`,** ver abajo.
5. **`anders`** (opcional): lo que el cliente también podría elegir, con al menos una vía gratis (un libro, el médico de cabecera, no hacer nada). Solo das un precio si tiene una fuente.
6. **`controle`** si cinco o más de los ocho dicen que sí o nadie dice que no. Mira con honestidad: ¿quién dice que sí demasiado fácil, y vale ese sí?

En el chat das solo las tres frases y la apuesta, y remites a la página. Si el profesional quiere saber más ("¿por qué se va Paco?"), contesta corto, con la voz de ese cliente.

## El bloque de prueba

El panel da una dirección. El bloque de prueba lo vuelve real, esta semana, en pequeño.

- **`weddenschap`:** "Al menos X de Y hacen Z en 7 días." Con números reales de la consulta si los hay.
- **`vraag`:** una pregunta para tres clientes de verdad sobre algo que ya pasó: "Cuéntame la última vez que...". No "¿tú harías...?", porque un cumplido o un "sí, a lo mejor" no es información.
- **`minitest`:** la prueba más pequeña que cueste tiempo o dinero: un botón de pago para una oferta que aún no existe, una tarde fija, una paga y señal, decir el precio nuevo en las tres próximas consultas.
- **`stopregel`:** "Si el [fecha] ... no ..., dejo o cambio ...". Con fecha, escrita de antemano.

## Ejemplo (consulta de fisioterapia en Valencia, pregunta de precio)

```json
{
 "werkvorm": "vraag", "datum": "2026-11-22", "prijs": 240, "valuta": "€",
 "vraag": "El programa Espalda Fuerte: 8 semanas, 6 sesiones y una app de ejercicios, por 240 euros. ¿Qué haces?",
 "kort": ["Tres de los ocho dicen que sí, sobre todo quien ya ha recaído varias veces y está harto.",
          "Se divide por el seguro: quien cree que Sanitas o Adeslas le cubren sesiones ve 240 euros como un gasto que no necesita.",
          "Lo que aprendes: no frena el precio, frena no saber cuántas sesiones le quedan en la póliza."],
 "antwoorden": [{"nr": 2, "oordeel": "nee", "prijsgevoel": "te_duur", "waarom": "Si el seguro me cubre sesiones sueltas y esto no, me quedo con las sueltas."},
                {"nr": 4, "oordeel": "ja", "prijsgevoel": "goed", "waarom": "Un plan con fecha de fin me vale más que otra tanda de sesiones sueltas."}],
 "bezwaren": ["Si el seguro ya me cubre unas cuantas sesiones, ¿no? (Maribel, Javier)", "Una app, cuando lo que quiero es alguien que me mire (Encarna)", "Dos meses atado antes de saber si me sirve (Rubén)"],
 "toetsblok": {"weddenschap": "Al menos 2 de los próximos 10 pacientes nuevos con dolor de espalda eligen el programa si se lo propongo en la primera consulta.",
               "vraag": "Cuéntame la última vez que te volvió el dolor de espalda: ¿qué hiciste y cuánto te costó?",
               "minitest": "Proponer el programa con su precio en las próximas diez primeras consultas y apuntar tal cual lo que me responden.",
               "stopregel": "Si el 20 de diciembre menos de 2 de los 10 han elegido el programa, lo convierto en una continuación después de tres sesiones sueltas."}
}
```
