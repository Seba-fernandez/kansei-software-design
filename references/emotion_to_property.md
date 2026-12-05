# Emoción → propiedad de diseño

Referencia de la skill `kansei-software-design` para los pasos 4 y 5.

> **Todo este archivo es [Heurística].** La Ingeniería Kansei no prescribe valores de padding, tipografía ni duración: la relación entre emoción y propiedad **se obtiene midiendo personas** en la fase de síntesis [Schütte et al., 2004]. Estas tablas son puntos de partida razonables para formular la hipótesis del paso 5. Lo que cuenta es la validación del paso 7.

## Cómo usar las tablas

1. Para cada palabra Kansei del paso 2, buscar en qué dirección empuja cada propiedad.
2. Elegir un valor concreto dentro del rango sugerido.
3. Anotar la razón y la confianza en la tabla de síntesis.
4. Si dos palabras empujan una misma propiedad en direcciones opuestas, resolverlo separando contextos (por ejemplo, respuesta al gesto contra entrada de contenido) o priorizando la palabra con objetivo más extremo, y dejarlo escrito.

---

## 1. Espacio negativo y espaciado

El espacio negativo es un elemento activo que separa, jerarquiza y da ritmo; no es superficie sobrante. (El concepto japonés *ma*, el intervalo con intención, es su origen. No hace falta nombrarlo en el diseño.)

| Dirección | Efecto percibido típico | Valores de partida |
| :--- | :--- | :--- |
| Más espacio alrededor del elemento principal | Calma, foco, exclusividad, valor alto | Contenedor principal 40–64 px (`clamp(32px, 5vw, 64px)`); separación entre secciones ≥ 2× la separación interna |
| Espacio medio | Neutral, funcional | 16–24 px |
| Poco espacio, alta densidad | Energía, abundancia, eficiencia | 8–12 px |

**Densidad e información.** La densidad alta no es necesariamente un error: en el diseño web comercial japonés (portales y tiendas de gran escala) mucha información ordenada transmite transparencia y confianza a usuarios que comparan antes de decidir; el polo opuesto, de mucho espacio, se asocia a lo premium y artesanal. Elegir según el dominio, no por gusto.

**Regla:** el espacio alrededor del elemento principal es mayor que el que separa a los elementos secundarios entre sí. Usar una grilla base (4 u 8 px) y múltiplos.

---

## 2. Tipografía

| Familia | Efecto percibido típico | Ejemplos (latín) |
| :--- | :--- | :--- |
| Serif de alto contraste | Editorial, tradición, lujo, calma, narrativa | Fraunces, Newsreader, Cormorant, Playfair Display |
| Serif de bajo contraste | Seriedad, solidez, lectura larga | Source Serif, Literata |
| Sans geométrica | Moderno, técnico, limpio, a veces frío | Outfit, Manrope, Satoshi |
| Sans humanista | Cercano, amable, legible | Source Sans, Nunito Sans, IBM Plex Sans |
| Sans grotesca | Neutral, firme, funcional | Archivo, Instrument Sans |
| Monoespaciada | Precisión, técnica, datos | JetBrains Mono, IBM Plex Mono |

- **Cifras tabulares** (`font-variant-numeric: tabular-nums`) para valores que cambian: refuerzan *preciso*.
- **Tamaño y peso:** contraste de escala grande entre título y cuerpo (≥ 2,5×) → dramático, editorial; escala corta → sobrio, funcional.
- **Interletrado:** amplio en mayúsculas pequeñas (`0.08–0.14em`) → refinado, calmo; cerrado en títulos grandes (`-0.02em`) → firme, contemporáneo.
- Para texto en japonés usar `japanese_typography.md`.

---

## 3. Color

| Propiedad | Dirección → efecto percibido típico | Valores de partida |
| :--- | :--- | :--- |
| Saturación | Alta → energía, juventud, urgencia · Baja → sobriedad, madurez, calma | Acentos sobrios: croma OKLCH 0,05–0,12 · Enérgicos: > 0,15 |
| Temperatura | Cálida → cercanía · Fría → precisión, distancia, tecnología | Neutros ligeramente teñidos (no gris puro) hacia la temperatura buscada |
| Luminosidad | Fondos oscuros → intimidad, foco, nocturno · Claros → apertura, claridad | Oscuros: L 0,12–0,20 en capas · Claros: L 0,96–0,99 (blanco roto) |
| Contraste | Alto → claridad, firmeza · Bajo → suavidad, atmósfera | Texto principal ≥ 4,5:1 siempre (accesibilidad) |
| Cantidad de acento | Poca superficie → sobriedad, valor · Mucha → energía | Perfil sobrio: acento en < 5 % de la superficie, sólo indicadores y estado activo |

- Profundidad tonal: 3 o 4 capas de fondo con diferencias pequeñas de luminosidad dan riqueza sin ornamento.
- Evitar por defecto los degradados violeta/azul (regla 4 de la skill).

---

## 4. Forma

| Dirección | Efecto percibido típico | Valores de partida |
| :--- | :--- | :--- |
| Ángulos rectos, radios 0–2 px | Preciso, técnico, serio, rígido | `border-radius: 0–2px` |
| Radios medios | Equilibrado, contemporáneo | 6–10 px |
| Radios grandes, formas curvas | Amable, orgánico, lúdico | 16 px o más; formas no rectangulares |
| Bordes finos | Precisión, ligereza | 1 px al 8–12 % de opacidad |

---

## 5. Profundidad y textura

| Recurso | Efecto percibido típico |
| :--- | :--- |
| Plano, sin sombras | Digital, neutro; con poco cuidado: pobre |
| Sombras amplias y suaves | Material, flotante, premium |
| Grano o ruido sutil (2–4 % de opacidad) | Analógico, táctil, cálido |
| Desenfoque de fondo (`backdrop-filter`) | Capas, profundidad, atmósfera |
| Viñeta o luz focal | Íntimo, teatral, misterioso |

La sobriedad elimina **ornamento temático**, no la profundidad ni la textura.

---

## 6. Movimiento

| Dirección | Efecto percibido típico | Valores de partida |
| :--- | :--- | :--- |
| Corto y lineal | Instantáneo, preciso, eficiente | < 100 ms, `linear` o `ease-out` |
| Medio con desaceleración | Natural, funcional | 180–250 ms, `ease-out` |
| Largo con desaceleración marcada | Calma, elegancia, gravedad | 350–600 ms, `cubic-bezier(0.16, 1, 0.3, 1)` |
| Con rebote o resorte | Vivo, lúdico, enérgico | Resorte (rigidez media, poca amortiguación) u *overshoot* `cubic-bezier(0.34, 1.56, 0.64, 1)` |
| Movimiento continuo lento | Vivo, orgánico, "respira" | Ciclos de 4–8 s, amplitud ≤ 3 % |

- Separar **respuesta al gesto** (siempre rápida, < 100 ms: refuerza control) de **entrada de contenido** (puede ser lenta).
- Animar `transform` y `opacity`, no `all`.
- Respetar `prefers-reduced-motion`.

---

## 7. Revelación de la complejidad

Mostrar primero lo esencial y revelar las opciones avanzadas cuando se necesitan (*progressive disclosure*, término estándar en UX). (El concepto japonés *yūgen*, profundidad sugerida más que mostrada, se relaciona; no hace falta nombrarlo.)

| Dirección | Efecto percibido típico |
| :--- | :--- |
| Todo visible | Transparencia, control, a veces abrumador |
| Revelación progresiva | Calma, misterio, profundidad, facilidad |

Técnicas: paneles que se despliegan, controles secundarios con opacidad reducida (0,4–0,6) que suben a 1 en hover o foco, detalles bajo demanda.

---

## 8. Texto de interfaz e interacción

| Palabra Kansei (simbólica) | Señales estructurales |
| :--- | :--- |
| Confiable | Datos y precios visibles, lenguaje claro, consistencia de patrones, sin latencia percibida, estados de error explícitos |
| Premium | Pocos elementos muy terminados, tipografía cuidada, ritmo lento, acento escaso, ningún elemento barato (íconos genéricos, sombras duras) |
| Cercano / cálido | Segunda persona, tono conversacional, neutros cálidos, formas suaves |
| Futurista | Tipografía geométrica o monoespaciada, contraste alto, movimiento preciso, uso de luz |
| Misterioso | Revelación progresiva, luz baja con profundidad tonal, información sugerida antes que explícita |
| Alegre | Saturación alta, formas redondeadas, movimiento con rebote, ilustración |

Las palabras simbólicas tienen la menor precisión cuando las evalúa una IA [Åkerskog et al., 2026]: siempre validarlas con personas de la cultura destino.
