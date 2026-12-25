# De dónde salen las fotos

Todas las fotos de portada son de **Unsplash** y se usan según la [Licencia de Unsplash](https://unsplash.com/license). Esa licencia:

- **Permite** usarlas gratis, también con fines comerciales, sin pedir permiso y sin tener que citar a quien las sacó. También permite modificarlas.
- **No cubre:**
  - el derecho de imagen de las personas que aparecen;
  - las marcas o logos que se ven;
  - juntar fotos de Unsplash para armar un servicio parecido o que compita con Unsplash.

Por eso, antes de usar una foto, revisá que no muestre personas reconocibles ni marcas.

Cada foto se identifica por su archivo original en el servidor de imágenes de Unsplash: `https://images.unsplash.com/photo-<código>`.

**Comprobado el 13 de diciembre de 2026.** Se bajó cada original y se comparó con su archivo: las 46 coinciden (43 en `fotos/` y 3 retiradas).

## Las que van en la app (17)

`scripts/build.js` copia solo estas: las de las áreas del catálogo (programación, idiomas y negocios), los paisajes y las portadas del catálogo. Están revisadas a tamaño grande: no tienen caras reconocibles ni marcas a la vista (dos se retocaron para borrar marcas).

| Archivo | Qué muestra | Original | Notas |
|---|---|---|---|
| ahorro | Una planta que crece entre monedas | [photo-1579621970563-ebec7560ff3e](https://images.unsplash.com/photo-1579621970563-ebec7560ff3e) | Portada de «Finanzas personales» |
| bolsa | Un gráfico de velas de la bolsa | [photo-1611974789855-9c2a0a7236a3](https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3) | |
| bosque | Un camino entre árboles altos | [photo-1441974231531-c6227db76b6e](https://images.unsplash.com/photo-1441974231531-c6227db76b6e) | |
| codigo | Código de colores en un monitor | [photo-1461749280684-dccba630e2f6](https://images.unsplash.com/photo-1461749280684-dccba630e2f6) | |
| contable | Formularios, una calculadora y una lapicera | [photo-1554224155-6726b3ff858f](https://images.unsplash.com/photo-1554224155-6726b3ff858f) | Solo se ven manos. Los formularios son del fisco de Estados Unidos, que son de dominio público. |
| cumbres | Cordilleras en capas al atardecer | [photo-1500964757637-c85e8a162699](https://images.unsplash.com/photo-1500964757637-c85e8a162699) | Hay una silueta diminuta sobre la cresta, que no se reconoce. |
| laptop | Una notebook con código sobre un escritorio blanco | [photo-1517694712202-14dd9538aa97](https://images.unsplash.com/photo-1517694712202-14dd9538aa97) | **Retocada:** sobre la pantalla había una etiqueta con la marca de una empresa y se borró. El original quedó en `contenido/fotos-originales/`. |
| londres | Londres y el río Támesis vistos desde arriba | [photo-1513635269975-59663e0ac1ad](https://images.unsplash.com/photo-1513635269975-59663e0ac1ad) | Portada de «Inglés para viajar» |
| montanas | Montañas nevadas sobre un bosque de pinos | [photo-1464822759023-fed622ff2c3b](https://images.unsplash.com/photo-1464822759023-fed622ff2c3b) | |
| paris | La torre Eiffel junto al Sena al atardecer | [photo-1502602898657-3e91760cbb34](https://images.unsplash.com/photo-1502602898657-3e91760cbb34) | La torre está apagada. La iluminación nocturna de la torre tiene derechos propios, así que no la cambies por una foto de noche con las luces encendidas. |
| puente | Un puente de metal en el bosque | [photo-1447752875215-b2761acb3c5d](https://images.unsplash.com/photo-1447752875215-b2761acb3c5d) | |
| python | Código de Python en una pantalla | [photo-1515879218367-8466d910aaa4](https://images.unsplash.com/photo-1515879218367-8466d910aaa4) | Portada de «Python desde cero» |
| rio | Río de Janeiro y el Pan de Azúcar | [photo-1483729558449-99ef09a8c325](https://images.unsplash.com/photo-1483729558449-99ef09a8c325) | |
| sendero | Dos personas caminan por un sendero de montaña | [photo-1551632811-561732d1e306](https://images.unsplash.com/photo-1551632811-561732d1e306), [página en Unsplash](https://unsplash.com/photos/a-person-walking-on-a-trail-in-the-mountains-UCd78vfC8vU) | Las personas están de espaldas y no se reconocen. **Retocada:** una mochila tenía el logo y el nombre del modelo de su marca, y se borraron. El original quedó en `contenido/fotos-originales/`. |
| tablero | Una notebook con un tablero de métricas | [photo-1460925895917-afdab827c52f](https://images.unsplash.com/photo-1460925895917-afdab827c52f) | En la pantalla hay una plantilla de código abierto con un avatar diminuto, que no se reconoce. |
| valle | Un valle verde con un camino entre la niebla | [photo-1470071459604-3b5ec3a7fe05](https://images.unsplash.com/photo-1470071459604-3b5ec3a7fe05) | |
| web | Código HTML en una pantalla | [photo-1542831371-29b0f74f9713](https://images.unsplash.com/photo-1542831371-29b0f74f9713) | |

## Las que están en la carpeta pero no van en la app (26)

Son de áreas que todavía no están en el catálogo. Antes de sumar una, revisala a tamaño completo y anotá acá lo que viste.

| Archivo | Área | Original | Estado |
|---|---|---|---|
| pizarron | mate | [photo-1635070041078-e363dbe005cb](https://images.unsplash.com/photo-1635070041078-e363dbe005cb) | A simple vista, sin personas ni marcas |
| algebra | mate | [photo-1509228468518-180dd4864904](https://images.unsplash.com/photo-1509228468518-180dd4864904) | A simple vista, sin personas ni marcas |
| calculo | mate | [photo-1453733190371-0a9bedd82893](https://images.unsplash.com/photo-1453733190371-0a9bedd82893) | A simple vista, sin personas ni marcas |
| cuentas | mate | [photo-1518133910546-b6c2fb7d79e3](https://images.unsplash.com/photo-1518133910546-b6c2fb7d79e3) | A simple vista, sin personas ni marcas |
| laboratorio | ciencias | [photo-1532094349884-543bc11b234d](https://images.unsplash.com/photo-1532094349884-543bc11b234d) | A simple vista, sin personas ni marcas |
| celulas | ciencias | [photo-1576086213369-97a306d36557](https://images.unsplash.com/photo-1576086213369-97a306d36557) | A simple vista, sin personas ni marcas |
| plasma | ciencias | [photo-1507413245164-6160d8298b31](https://images.unsplash.com/photo-1507413245164-6160d8298b31) | A simple vista, sin personas ni marcas |
| nebulosa | ciencias | [photo-1462331940025-496dfbfc7564](https://images.unsplash.com/photo-1462331940025-496dfbfc7564) | A simple vista, sin personas ni marcas |
| tierra | ciencias | [photo-1446776811953-b23d57bd21aa](https://images.unsplash.com/photo-1446776811953-b23d57bd21aa) | A simple vista, sin personas ni marcas |
| cartas | historia | [photo-1447069387593-a5de0862481e](https://images.unsplash.com/photo-1447069387593-a5de0862481e) | A simple vista, sin personas ni marcas |
| coliseo | historia | [photo-1552832230-c0197dd311b5](https://images.unsplash.com/photo-1552832230-c0197dd311b5) | A simple vista, sin personas ni marcas |
| archivo | historia | [photo-1461360370896-922624d12aa1](https://images.unsplash.com/photo-1461360370896-922624d12aa1) | **Revisar:** muestra retratos antiguos de personas |
| corazon | salud | [photo-1530026405186-ed1f139313f8](https://images.unsplash.com/photo-1530026405186-ed1f139313f8) | A simple vista, sin personas ni marcas |
| nutricion | salud | [photo-1490645935967-10de6ba17061](https://images.unsplash.com/photo-1490645935967-10de6ba17061) | A simple vista, sin personas ni marcas |
| cerebro | salud | [photo-1559757148-5c350d0d3c56](https://images.unsplash.com/photo-1559757148-5c350d0d3c56) | A simple vista, sin personas ni marcas |
| estetoscopio | salud | [photo-1505751172876-fa1923c5c528](https://images.unsplash.com/photo-1505751172876-fa1923c5c528) | A simple vista, sin personas ni marcas |
| pinceles | arte | [photo-1513364776144-60967b0f800f](https://images.unsplash.com/photo-1513364776144-60967b0f800f) | A simple vista, sin personas ni marcas |
| partitura | arte | [photo-1507838153414-b4b713384a76](https://images.unsplash.com/photo-1507838153414-b4b713384a76) | A simple vista, sin personas ni marcas |
| guitarras | arte | [photo-1511379938547-c1f69419868d](https://images.unsplash.com/photo-1511379938547-c1f69419868d) | **Revisar:** se ven la marca de un teclado y una guitarra eléctrica con una forma de cuerpo que es marca registrada |
| piano | arte | [photo-1520523839897-bd0b52f945a0](https://images.unsplash.com/photo-1520523839897-bd0b52f945a0) | **Revisar:** se lee parte del nombre del fabricante |
| camara | arte | [photo-1452587925148-ce544e77e70d](https://images.unsplash.com/photo-1452587925148-ce544e77e70d) | **Revisar:** la cámara dice «ZENIT-E» y las fotos impresas tienen otra marca |
| colores | arte | [photo-1460661419201-fd4cecdf8a8b](https://images.unsplash.com/photo-1460661419201-fd4cecdf8a8b) | A simple vista, sin personas ni marcas |
| biblioteca | humanidades | [photo-1481627834876-b7833e8f5570](https://images.unsplash.com/photo-1481627834876-b7833e8f5570) | A simple vista, sin personas ni marcas |
| justicia | humanidades | [photo-1589829545856-d10d557cf95f](https://images.unsplash.com/photo-1589829545856-d10d557cf95f) | A simple vista, sin personas ni marcas |
| filosofia | humanidades | [photo-1505664194779-8beaceb93744](https://images.unsplash.com/photo-1505664194779-8beaceb93744) | A simple vista, sin personas ni marcas |
| paginas | humanidades | [photo-1457369804613-52c61a468e7d](https://images.unsplash.com/photo-1457369804613-52c61a468e7d) | A simple vista, sin personas ni marcas |

## Retiradas (3)

Están en `contenido/fotos-retiradas/`, con el motivo en su `LEEME.md`.

| Archivo | Original | Motivo |
|---|---|---|
| equipo | [photo-1556761175-5973dc0f32e7](https://images.unsplash.com/photo-1556761175-5973dc0f32e7) | Personas reconocibles |
| ejercicio | [photo-1571019613454-1cb2f99b2d8b](https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b) | Una persona reconocible |
| viaje | [photo-1488646953014-85cb44e25828](https://images.unsplash.com/photo-1488646953014-85cb44e25828) | Marcas y logos |

## Para sumar una foto nueva

1. Bajala de Unsplash y guardá el enlace del original.
2. Mirala a tamaño completo. Si se ve una cara reconocible, no la uses. Si se ve una marca o un logo, borralo o elegí otra foto.
3. Guardala en `fotos/` (1600 px de ancho) y en `fotos/m/` (640 px), en formato WebP.
4. Sumala a la lista `PHOTOS` de `core.js` y anotala en esta tabla.
