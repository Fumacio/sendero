'use strict';
/* Pruebas de planilla.js: cómo lee y calcula las fórmulas, y cómo corrige los ejercicios de escribir una fórmula. */
const { describe, test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

globalThis.window = globalThis.window || {};
vm.runInThisContext(fs.readFileSync(path.join(__dirname, '..', '..', 'planilla.js'), 'utf8'), { filename: 'planilla.js' });
const XL = globalThis.window.XL;

const GRID = [['Producto', 'Precio', 'Cant.', '', 'IVA'], ['Pan', 1200, 2, '', 0.21], ['Leche', 950, 3], ['Queso', 4500, 1], ['Total']];
const st = extra => ({ type: 'formula', grid: GRID, cell: 'B5', solution: '=SUMA(B2:B4)', ...extra });
const val = (f, s = st()) => { const v = XL.value(s, f); return XL.isErr(v) ? v.e : XL.isArr(v) ? v.v : v; };
const near = (a, b) => assert.ok(Math.abs(a - b) < 1e-9, `${a} no es ${b}`);

describe('leer y calcular', () => {
  test('cuentas, con la prioridad de Excel', () => {
    assert.equal(val('=1+2*3'), 7);
    assert.equal(val('=(1+2)*3'), 9);
    assert.equal(val('=-2^2'), 4);
    assert.equal(val('=2^3^2'), 64);
    assert.equal(val('=50%'), 0.5);
    assert.equal(val('=B2*C2+B3*C3'), 5250);
    near(val('=B2*1,21'), 1452);
    near(val('=B2*1.21'), 1452);
    assert.equal(val('="Total: "&SUMA(B2:B4)'), 'Total: 6650');
    assert.equal(val('=2,5&""'), '2,5');
  });
  test('los nombres de las funciones en castellano o en inglés, con mayúsculas o sin', () => {
    for (const f of ['=SUMA(B2:B4)', '=suma(b2:b4)', '=Sum(B2:B4)', '=SUMA(B2;B3;B4)', '=SUMA(B2,B3,B4)', '=SUMA(B:B)']) assert.equal(val(f), 6650, f);
    assert.equal(val('=AÑO(FECHA(2027;3;15))'), 2027);
    assert.equal(val('=ano(1)'), '#¿NOMBRE?');
  });
  test('funciones de uso diario', () => {
    near(val('=PROMEDIO(B2:B4)'), 6650 / 3);
    assert.equal(val('=MAX(B2:B4)-MIN(B2:B4)'), 3550);
    assert.equal(val('=CONTAR(A1:C4)'), 6);
    assert.equal(val('=CONTARA(A1:A5)'), 5);
    assert.equal(val('=SI(B2>1000;"caro";"barato")'), 'caro');
    assert.deepEqual(val('=SI(B2:B4>1000;"caro";"barato")'), [['caro'], ['barato'], ['caro']]);
    assert.equal(val('=Y(B2>1000;C2>1)'), true);
    assert.equal(val('=O(B3>1000;C3>5)'), false);
    assert.equal(val('=CONTAR.SI(B2:B4;">1000")'), 2);
    assert.equal(val('=SUMAR.SI(A2:A4;"L*";B2:B4)'), 950);
    assert.equal(val('=CONTAR.SI.CONJUNTO(B2:B4;">900";C2:C4;">1")'), 2);
    assert.equal(val('=SUMAR.SI.CONJUNTO(B2:B4;C2:C4;"<3")'), 5700);
    assert.equal(val('=SUMAPRODUCTO(B2:B4;C2:C4)'), 9750);
  });
  test('redondear como Excel', () => {
    assert.equal(val('=REDONDEAR(2,675;2)'), 2.68);
    assert.equal(val('=REDONDEAR(-2,5;0)'), -3);
    assert.equal(val('=REDONDEAR(1234,5;-2)'), 1200);
    assert.equal(val('=REDONDEAR.MAS(0,1+0,2;1)'), 0.3);
    assert.equal(val('=REDONDEAR.MENOS(8,99;0)'), 8);
    assert.equal(val('=ENTERO(-1,5)'), -2);
  });
  test('buscar', () => {
    assert.equal(val('=BUSCARV("leche";A2:C4;2;FALSO)'), 950);
    assert.equal(val('=BUSCARV("Yerba";A2:C4;2;FALSO)'), '#N/D');
    assert.equal(val('=BUSCARX("Queso";A2:A4;B2:B4)'), 4500);
    assert.equal(val('=BUSCARX("Yerba";A2:A4;B2:B4;"no hay")'), 'no hay');
    assert.equal(val('=INDICE(B2:B4;COINCIDIR("Queso";A2:A4;0))'), 4500);
    const tabla = { grid: [['Desde', 'Descuento'], [0, 0], [10000, 0.05], [50000, 0.1]] };
    assert.equal(val('=BUSCARV(30000;A2:B4;2)', tabla), 0.05);
    assert.equal(val('=BUSCARV(30000;A2:B4;2;VERDADERO)', tabla), 0.05);
    assert.equal(val('=BUSCARX(30000;A2:A4;B2:B4;;-1)', tabla), 0.05);
  });
  test('textos y fechas', () => {
    assert.equal(val('=NOMPROPIO("juan pérez")'), 'Juan Pérez');
    assert.equal(val('=ESPACIOS("  hola   mundo ")'), 'hola mundo');
    assert.equal(val('=IZQUIERDA("Córdoba";3)&DERECHA("Córdoba";2)'), 'Córba');
    assert.equal(val('=EXTRAE("ana@mail.com";ENCONTRAR("@";"ana@mail.com")+1;20)'), 'mail.com');
    assert.equal(val('=TEXTO(1234,5;"#.##0,00")'), '1.234,50');
    assert.equal(val('=TEXTO(FECHA(2027;3;15);"dd/mm/aaaa")'), '15/03/2027');
    assert.equal(val('=FECHA(2027;1;31)'), 46418);
    assert.equal(val('=FIN.MES(FECHA(2027;1;15);1)'), 46446);
    assert.equal(val('=DIAS.LAB(FECHA(2027;1;4);FECHA(2027;1;15))'), 10);
    assert.equal(val('=SIFECHA(FECHA(1990;5;20);FECHA(2027;1;1);"Y")'), 36);
    assert.equal(val('=HOY()', { grid: [[1]], hoy: '2027-03-15' }), 46461);
  });
  test('cuotas y ahorro', () => {
    near(val('=PAGO(5%;12;-100000)'), 11282.541002081532);
    near(val('=VF(1%;12;-10000)'), 126825.03013196976);
  });
  test('matrices dinámicas', () => {
    assert.deepEqual(val('=ORDENAR(A2:B4;2;-1)'), [['Queso', 4500], ['Pan', 1200], ['Leche', 950]]);
    assert.deepEqual(val('=FILTRAR(A2:A4;B2:B4>1000)'), [['Pan'], ['Queso']]);
    assert.deepEqual(val('=UNICOS(A1:A3)', { grid: [['a'], ['b'], ['A']] }), [['a'], ['b']]);
  });
  test('errores con su explicación', () => {
    const e = XL.value(st(), '=1/0');
    assert.equal(e.e, '#¡DIV/0!');
    assert.match(e.why, /cero/);
    assert.match(XL.value(st(), '=SI(B2>5;Aprobado;"no")').why, /entre comillas/);
    assert.match(XL.value(st(), '=FOO(1)').why, /no existe la función FOO/);
    assert.match(XL.value(st(), '=SI(1)').why, /de 2 a 3 argumentos/);
  });
  test('fórmulas que no se pueden leer', () => {
    const bad = { 'SUMA(B2)': /empiezan con el signo =/, '=SUMA(B2:B4': /cerrar el paréntesis de SUMA/, '=SUMA(B2 B3)': /punto y coma/, '="hola': /comillas/, '=B2+': /sin terminar/, '=(B2+1': /paréntesis/, "='hola'": /comillas dobles/, '=B2)': /Sobra un paréntesis/ };
    for (const [f, re] of Object.entries(bad)) assert.throws(() => XL.parse(f), re, f);
  });
  test('comillas del teléfono y signo menos tipográfico', () => {
    assert.equal(val('=SI(B2>1000;“caro”;“barato”)'), 'caro');
    assert.equal(val('=B2−200'), 1000);
  });
});

describe('corregir un ejercicio', () => {
  test('la misma cuenta escrita de otra forma está bien', () => {
    for (const f of ['=SUMA(B2:B4)', '=suma(b2:b4)', '=B2+B3+B4', '=SUMA(B2;B3;B4)', ' =SUMA( B2:B4 ) ']) assert.equal(XL.check(st(), f).ok, true, f);
  });
  test('el número escrito a mano no vale', () => {
    const r = XL.check(st(), '=6650');
    assert.equal(r.ok, false); assert.equal(r.kind, 'noref');
  });
  test('un rango incompleto dice cuánto da y cuánto tenía que dar', () => {
    const r = XL.check(st(), '=SUMA(B2:B3)');
    assert.equal(r.kind, 'value'); assert.match(r.msg, /da 2\.150 y tenía que dar 6\.650/);
  });
  test('un error de sintaxis explica qué arreglar', () => {
    assert.equal(XL.check(st(), 'SUMA(B2:B4)').kind, 'syntax');
    assert.match(XL.check(st(), '=SUMA(B2:B4').msg, /paréntesis/);
  });
  test('la que da bien solo con estos datos, no', () => {
    const s = st({ cell: 'C6', solution: '=SUMA(B2:B4)*(1+E2)', grid: [...GRID, ['Con IVA']] });
    assert.equal(XL.check(s, '=SUMA(B2:B4)*(1+E2)').ok, true);
    const r = XL.check(s, '=SUMA(B2:B4)*1,21');
    assert.equal(r.ok, false); assert.equal(r.kind, 'fragile');
    /* dos celdas con el mismo número no se pueden cambiar una por otra */
    const t = { type: 'formula', grid: [['A', 'B'], [5, 5], [2, 7]], cell: 'C2', solution: '=A2+B2' };
    assert.equal(XL.check(t, '=A2*2').kind, 'fragile');
  });
  test('copiada hacia abajo: sin $ la tasa se corre y falla en la segunda fila', () => {
    const s = { type: 'formula', grid: [['Precio', 'Con IVA', '', 'IVA'], [100, null, null, 0.21], [200], [300]], cell: 'B2', fill: 'B2:B4', solution: '=A2*(1+$D$2)' };
    assert.equal(XL.check(s, '=A2*(1+$D$2)').ok, true);
    assert.equal(XL.check(s, '=A2*(1+D$2)').ok, true);
    const r = XL.check(s, '=A2*(1+D2)');
    assert.equal(r.ok, false); assert.match(r.msg, /^En B3 tu fórmula da 200 y tenía que dar 242/);
  });
  test('un saldo acumulado usa la celda de arriba', () => {
    const s = { type: 'formula', grid: [['Movimiento', 'Saldo'], [1000, '=A2'], [-300], [500]], cell: 'B3', fill: 'B3:B4', solution: '=B2+A3' };
    assert.equal(XL.check(s, '=A3+B2').ok, true);
    assert.equal(XL.check(s, '=SUMA($A$2:A3)').ok, true);
    assert.equal(XL.check(s, '=B3+A3').kind, 'value');
    /* si el saldo inicial fuera un número escrito, sumar desde A2 daría bien solo por casualidad */
    assert.equal(XL.check({ ...s, grid: [['Movimiento', 'Saldo'], [1000, 1000], [-300], [500]] }, '=SUMA($A$2:A3)').kind, 'fragile');
  });
  test('elegir las filas a mano en vez de usar la condición no vale', () => {
    const s = { type: 'formula', grid: [['Rubro', 'Monto'], ['Comida', 100], ['Luz', 50], ['Comida', 30]], cell: 'C2', solution: '=SUMAR.SI(A2:A4;"Comida";B2:B4)' };
    assert.equal(XL.check(s, '=SUMAR.SI(A2:A4;"comida";B2:B4)').ok, true);
    assert.equal(XL.check(s, '=SUMAR.SI.CONJUNTO(B2:B4;A2:A4;"Comida")').ok, true);
    assert.match(XL.check(s, '=B2+B4').msg, /cambian de lugar/);
    /* the largest and the smallest chosen by hand, instead of MAX and MIN */
    const r = { grid: [['Opción', 'Precio'], ['A', 45000], ['B', 39000], ['C', 52000], ['D', 41000], ['Diferencia']], cell: 'B6', solution: '=MAX(B2:B5)-MIN(B2:B5)' };
    assert.equal(XL.check(r, '=MAX(B2:B5)-MIN(B2:B5)').ok, true);
    assert.equal(XL.check(r, '=B4-B3').kind, 'fragile');
    assert.match(XL.check(r, '=B4-B3').msg, /valor más alto/);
    /* a lookup table in order stays in order, so another right way to find the step still passes */
    const tb = { grid: [['Monto', 'Descuento', '', 'Desde', 'Descuento'], [12000, null, null, 0, 0], [52000, null, null, 10000, 0.05], [7500, null, null, 50000, 0.1]],
      cell: 'B2', fill: 'B2:B4', solution: '=BUSCARV(A2;$D$2:$E$4;2;VERDADERO)' };
    assert.equal(XL.check(tb, '=BUSCARV(A2;$D$2:$E$4;2;VERDADERO)').ok, true);
    assert.equal(XL.check(tb, '=SI(A2>=$D$4;$E$4;SI(A2>=$D$3;$E$3;$E$2))').ok, true);
    assert.equal(XL.check(tb, '=SI(A2>=50000;0,1;SI(A2>=10000;0,05;0))').kind, 'fragile');
    /* una celda de los datos como criterio también depende de en qué fila quedó cada cosa */
    assert.equal(XL.check(s, '=SUMAR.SI(A2:A4;A2;B2:B4)').kind, 'fragile');
    /* y si el criterio está en una celda, escribirlo a mano no sigue a los datos */
    const t = { ...s, grid: [['Rubro', 'Monto', '', 'Buscar'], ['Comida', 100, null, 'Comida'], ['Luz', 50], ['Comida', 30]], solution: '=SUMAR.SI(A2:A4;D2;B2:B4)' };
    assert.equal(XL.check(t, '=SUMAR.SI(A2:A4;"Comida";B2:B4)').kind, 'fragile');
  });
  test('lo que pide la consigna: usar una función', () => {
    const s = st({ must: [{ re: 'SUMA\\(', msg: 'Usá la función SUMA.' }] });
    assert.equal(XL.check(s, '=SUMA(B2:B4)').ok, true);
    assert.deepEqual(XL.check(s, '=B2+B3+B4'), { ok: false, kind: 'must', msg: 'Usá la función SUMA.' });
  });
  test('con nombres definidos', () => {
    const s = { type: 'formula', grid: [['Venta'], [100], [250]], names: { ventas: 'A2:A3' }, cell: 'B2', solution: '=SUMA(A2:A3)' };
    assert.equal(XL.check(s, '=SUMA(ventas)').ok, true);
  });
  test('la vista previa muestra el resultado y el error', () => {
    assert.deepEqual(XL.preview(st(), '=SUMA(B2:B4)').vals, [6650]);
    assert.match(XL.preview(st(), '=B2/0').msg, /^Da #¡DIV\/0!: se divide por cero/);
    assert.match(XL.preview(st(), '=SUMA(').msg, /paréntesis|sin terminar/);
  });
});

describe('la tabla en pantalla', () => {
  test('los números con punto de miles, el formato de cada columna y las fechas', () => {
    assert.equal(XL.show(1234.5), '1.234,5');
    assert.equal(XL.show(1234.5, '$'), '$ 1.234,50');
    assert.equal(XL.show(1200, '$'), '$ 1.200');
    assert.equal(XL.show(0.215, '%'), '21,5 %');
    assert.equal(XL.show(46461, 'fecha'), '15/03/2027');
    assert.equal(XL.show(true), 'VERDADERO');
  });
  test('el resultado aparece en su celda y lo escrito no se interpreta como HTML', () => {
    const h = XL.html({ type: 'formula', grid: [['<b>x</b>', 2]], cell: 'C1' }, { vals: [4], cells: true });
    assert.ok(h.includes('&lt;b&gt;x&lt;/b&gt;'));
    assert.ok(/class="n x"><button class="xc" data-act="xcell" data-a="C1"[^>]*>4</.test(h));
  });
  test('un resultado de varias celdas se desparrama, y si choca con datos da error', () => {
    const s = { type: 'formula', grid: [['a', 3], ['b', 1], ['c', 2]], cell: 'D1' };
    assert.ok(XL.html(s, { vals: [XL.value(s, '=ORDENAR(A1:B3;2)')] }).includes('class="t sp"'));
    const full = { type: 'formula', grid: [['a', 3, null, null], ['b', 1, null, 'dato']], cell: 'D1' };
    assert.ok(XL.html(full, { vals: [XL.value(full, '=A1:A2')] }).includes('#¡DESBORDAMIENTO!'));
  });
});
