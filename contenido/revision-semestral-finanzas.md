# Revisión semestral de Finanzas personales

El curso es solo para la Argentina y usa reglas que cambian con leyes, resoluciones y organismos nuevos. Cada seis meses (en enero y en julio) revisá esta lista contra las fuentes oficiales. **Próxima revisión: julio de 2027.**

Los montos de los ejercicios (sueldos, precios, cuotas) son ejemplos para hacer cuentas, no datos oficiales: no hace falta actualizarlos, salvo que queden muy lejos de la realidad y confundan. Lo que sí hay que revisar son las **reglas**.

## Cómo se corrige

1. Cambiá el texto en el archivo que indica la tabla (`contenido/fi*.py`). Si cambia una regla, buscá también los ejercicios del mismo tema: suelen repetirla.
2. Corré `python3 contenido/construir.py --borrador` y después `python3 contenido/construir.py`.
3. Revisá el archivo `contenido/revision-finanzas-*.md` del nivel y publicá una versión nueva.
4. Anotá la fecha al final de esta página.

## Lo que hay que revisar

| Tema | Qué dice el curso | Dónde | Dónde verificar |
|---|---|---|---|
| El organismo de impuestos | Se llama **ARCA**, «la ex AFIP». | `fi2_u2.py` (monotributo, facturar, ganancias) | arca.gob.ar |
| Monotributo | La cuota junta el impuesto integrado, el aporte jubilatorio y la obra social. La categoría depende de lo facturado en 12 meses. Se factura con la **factura C** electrónica. | `fi2_u2.py` | arca.gob.ar, sección Monotributo (las categorías se actualizan cada semestre) |
| Aportes del sueldo | **11 %** jubilación, **3 %** PAMI, **3 %** obra social. | `fi2_u2.py`, `fi2_u4.py`, `fi4_u2.py` | argentina.gob.ar (Ley 24.241 y leyes de obras sociales); revisar si hay una reforma laboral |
| Aguinaldo | Se paga en dos cuotas: a fin de junio y antes del 18 de diciembre. | `fi2_u2.py` | argentina.gob.ar, «Sueldo anual complementario» |
| Ganancias | Las deducciones (alquiler, prepaga, hijos) se informan en **SiRADIG**. | `fi2_u2.py` | arca.gob.ar, SiRADIG |
| Tarjeta de crédito | **30 días** desde que recibís el resumen para cuestionar un consumo; mientras lo revisan no te lo cobran. | `fi2_u1.py` | Ley 25.065 de tarjetas de crédito (artículo 26) |
| Central de Deudores | Situaciones por días de atraso: 1 hasta 31, 2 de 31 a 90, 3 de 90 a 180, 4 de 180 a un año, 5 más de un año. | `fi2_u3.py` | bcra.gob.ar, Central de Deudores y normas de clasificación de deudores |
| Garantía de los depósitos | Cubre cajas de ahorro y plazos fijos en bancos, no billeteras virtuales ni fondos comunes. El monto lo fija el Banco Central y está en SEDESA (el curso no da el monto, a propósito). | `fi3_u1.py` | sedesa.com.ar y bcra.gob.ar |
| Plazo fijo UVA | El capital se ajusta por la UVA, que sigue a la inflación, y además gana una tasa. | `fi3_u1.py` | bcra.gob.ar (plazo mínimo y opción de precancelar, si se agregan al curso) |
| Inflación | El INDEC publica el IPC todos los meses. | `fi1_u4.py` | indec.gob.ar |
| Fondos comunes y ALyC | Los controla la **CNV**; la lista de agentes registrados y las alertas están en **cnv.gov.ar**. | `fi3_u3.py`, `fi3_u4.py` | cnv.gov.ar (y argentina.gob.ar/cnv) |
| Tipos de cambio | Hubo épocas con varios tipos de cambio: oficial, MEP (legal, con bonos) y blue (informal). | `fi3_u4.py` | bcra.gob.ar; revisar que el texto siga siendo cierto si cambian las reglas para comprar dólares |
| Jubilación | Es de reparto y la administra la ANSES. La ordinaria pide **30 años de aportes** y **65 años** los varones y **60** las mujeres. Sin los aportes, a los 65 se puede pedir la **PUAM**, que paga el **80 %** de la jubilación mínima. El trabajo en negro no suma. | `fi4_u2.py` | anses.gob.ar; revisar si hay una reforma previsional o cambios en la PUAM o en las moratorias |
| Garantía de productos | **6 meses** para los nuevos y **3** para los usados. | `fi2_u4.py` | Ley 24.240 de Defensa del Consumidor (artículo 11) |
| Obra social y prepaga | En relación de dependencia la obra social se paga con el 3 % del sueldo; el monotributo incluye una. | `fi2_u4.py` | argentina.gob.ar, Superintendencia de Servicios de Salud |

## También conviene mirar

- Los mensajes de quienes usan la app que llegan con el asunto «Un error en una lección» y son de Finanzas.
- Las noticias del semestre: una ley nueva de impuestos, un cambio en el Banco Central o un organismo que cambia de nombre.
- Que los ejemplos de montos no queden ridículos. Por ejemplo, si un sueldo de ejemplo es mucho menor que el salario mínimo vigente, conviene subirlo.

## Historial

- 2 de enero de 2027: se armó esta lista. Se corrigió la dirección de la CNV en `fi3_u4.py` (decía cnv.gob.ar; es cnv.gov.ar).
