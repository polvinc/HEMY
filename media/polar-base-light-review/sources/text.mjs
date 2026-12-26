// node text.mjs FILM.json OUT.md : the words of the film, with the time of each scene
import fs from 'fs'; import { SCRIPT } from './app/script.js';
const F = JSON.parse(fs.readFileSync(process.argv[2])), at = t => `${Math.floor(t / 60)}:${String(Math.floor(t % 60)).padStart(2, '0')}`, by = Object.fromEntries(F.list.map(s => [s.id, s]));
let o = `# Polar Base Light : relecture de conception, le texte du film

Le film explique la [Polar Base Light](../../upgrades/polar-base-light/README.md) à la personne qui doit vérifier cette conception. **Base calculée, jamais construite :** aucun chiffre n’est mesuré.

**Ce film montre la troisième version de la base.** La quatrième, celle des pages, a un autre pivot d’altitude, d’autres roues, deux tiges et aucune colle : les pages font foi.

| | |
|---|---|
| Durée | ${at(F.total)}, ${F.chapters.length} chapitres, ${F.list.length} scènes |
| Image | calculée à partir du modèle 3D de la base, 1280 x 720, 30 images/s |
| Voix | voix de synthèse (Kyutai TTS 1.6B, voix 5790 du corpus CML-TTS, CC-BY 4.0) : celle de personne du projet |
| Sous-titres | dans la vidéo, à activer dans le lecteur, et dans le fichier \`.srt\` |

Ce fichier est écrit par \`sources/text.mjs\`. Le texte se corrige dans \`sources/app/script.js\`.
`;
for (const ch of F.chapters) { const L = SCRIPT.filter(s => s.ch === ch.n && by[s.id]); if (!L.length) continue; o += `\n## ${ch.n}. ${ch.t}\n`; for (const s of L) o += `\n### ${at(by[s.id].t0)} ${s.title}\n\n${s.say.map(q => typeof q === 'string' ? q : q.t).join(' ')}\n\n*Image : ${s.vis}*\n`; }
fs.writeFileSync(process.argv[3], o); console.log(o.length, 'characters');
