// From the text of the subtitle to the words that the voice reads: figures and units as one says them in a workshop, "deux dixièmes" and not
// "zéro virgule deux millimètre". The figure on the screen stays exact. "newtonne": the voice must say the last n
const U = ['zéro', 'un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix', 'onze', 'douze', 'treize', 'quatorze', 'quinze', 'seize'], D = ['', '', 'vingt', 'trente', 'quarante', 'cinquante', 'soixante'];
const u100 = n => { if (n < 17) return U[n]; if (n < 20) return 'dix-' + U[n - 10]; if (n < 70) { const d = n / 10 | 0, r = n % 10; return D[d] + (r === 0 ? '' : r === 1 ? ' et un' : '-' + U[r]); } if (n < 80) return n === 71 ? 'soixante et onze' : 'soixante-' + u100(n - 60); return 'quatre-vingt' + (n === 80 ? 's' : '-' + u100(n - 80)); };
const u1000 = n => { const c = n / 100 | 0, r = n % 100; return [c > 1 ? U[c] + ' cent' + (r ? '' : 's') : c ? 'cent' : '', r || !c ? u100(r) : ''].filter(Boolean).join(' '); };
export const words = n => { const m = n / 1000 | 0, r = n % 1000; return [m > 1 ? u1000(m).replace(/cents$/, 'cent').replace(/vingts$/, 'vingt') + ' mille' : m ? 'mille' : '', r || !m ? u1000(r) : ''].filter(Boolean).join(' '); };
const fem = s => s.replace(/\bun$/, 'une'), split = s => s.replace(/\s/g, '').split(','), one = s => parseFloat(s.replace(/\s/g, '').replace(',', '.')) < 2;
const num = s => { const [a, b] = split(s); return b ? words(+a) + ' virgule ' + 'zéro '.repeat(b.match(/^0*/)[0].length) + words(+b) : words(+a); };
// below 1 mm: tenths and hundredths
const small = b => b.length === 1 ? [+b, 'dixième'] : [+b, 'centième'], tenths = (s, of) => { const [, b] = split(s), [n, w] = small(b); return `${words(n)} ${w}${n > 1 ? 's' : ''}${of}`; };
const with_ = (s, u, f) => { const [a, b] = split(s), A = (f ? fem : x => x)(words(+a)), us = +a < 2 ? u : u.replace(/^(\S+)/, w => w.replace(/s?$/, 's')); if (!b) return `${A} ${us}`; if (b === '5') return `${A} ${us} et ${f ? 'demie' : 'demi'}`; return null; };
const NUM = '(\\d{1,3}(?:\\s\\d{3})+(?:,\\d+)?|\\d+(?:,\\d+)?)', END = '(?![\\wÀ-ÿ/·])';
export function speak(t) {
  let s = t.replace(/[\u202f\u00a0]/g, ' ');
  const R = (re, f) => { s = s.replace(new RegExp(re, 'g'), f); };
  s = s.replace(/par N·m/g, 'par newtonne-mètre').replace(/\b3D\b/g, 'trois dé').replace(/ISO 2768-m/g, 'ISO vingt-sept soixante-huit, classe moyenne').replace(/\b6061\b/g, 'soixante soixante et un').replace(/\bPTFE\b/g, 'téflon').replace(/\bHEMY\b/g, 'Hémi').replace(/\bM(\d+)\b/g, (_, a) => 'aime ' + words(+a));
  R(`0,(\\d+) à 0,(\\d+) mm${END}`, (_, a, b) => `${a.length === b.length ? words(+a) : tenths('0,' + a, '')} à ${tenths('0,' + b, ' de millimètre')}`);
  R(`0,06 à 0,12`, () => 'six à douze centièmes');
  R(`0,5 mm${END}`, () => 'un demi-millimètre'); R(`(0,\\d+) mm${END}`, (_, a) => tenths(a, ' de millimètre')); R(`0,5 m${END}`, () => 'cinquante centimètres'); R(`(0,\\d+) tour${END}`, (_, a) => tenths(a, ' de tour')); R(`demandent 0,1${END}`, () => 'demandent un dixième');
  R(`1,05 kg${END}`, () => 'mille cinquante grammes'); R(`(\\d+),(\\d) (kg|mm)${END}`, (_, a, b, u) => b === '5' ? with_(`${a},5`, u === 'kg' ? 'kilo' : 'millimètre') : `${words(+a)} ${u === 'kg' ? 'kilo' : 'millimètre'}${+a > 1 ? 's' : ''} ${words(+b)}`);
  R(`${NUM} (tours?|fois)${END}`, (m, n, u) => split(n)[1] === '5' ? with_(n, u === 'fois' ? 'fois' : 'tour', u === 'fois').replace('foiss', 'fois') : m); R(`(\\d+),5 à (\\d+) fois`, (_, a, b) => `${words(+a)} fois et demie à ${words(+b)} fois`);
  R(`(\\d+),5 secondes d’arc`, (_, a) => `${words(+a)} secondes et demie d’arc`);
  for (const [k, u] of [['N·m/rad', 'newtonne-mètre par radian'], ['N·m', 'newtonne-mètre'], ['MPa', 'mégapascal'], ['kg', 'kilo'], ['km/h', 'kilomètre à l’heure'], ['mm', 'millimètre'], ['cm', 'centimètre'], ['N', 'newtonne'], ['m', 'mètre'], ['€', 'euro'], ['°', 'degré']])
    R(NUM + ' ?' + k.replace(/[/€·]/g, '\\$&') + END, (_, n) => with_(n, u) ?? `${num(n)} ${one(n) ? u : u.replace(/^(\S+)/, '$1s')}`);
  R(NUM + ' ?%', (_, n) => num(n) + ' pour cent');
  R(NUM + '(?=\\s+(?:fois|minutes?|pièces?|vis|rondelles?|tiges?|dents?|faces?|pointes?|secondes?|liaisons?|butées?|relectures?|personnes?|paires?|raisons?|conditions?|joues?|latitudes?|tentatives?))', (_, n) => fem(num(n))); R(NUM, (_, n) => num(n));
  s = s.replace(/\b([Dd])e (un|une) (?=millimètre|dixième|centième|minute|tour|degré)/g, '$1’$2 ').replace(/\b(d’|de )?un à (\S+ minutes)/g, '$1une à $2');
  s = s.replace(/\bque un\b/g, 'qu’un').replace(/\bde une à\b/g, 'd’une à');
  return s.replace(/\s+/g, ' ').trim();
}
