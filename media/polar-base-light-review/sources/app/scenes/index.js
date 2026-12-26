// The film: the words of script.js with the drawings of film.js
import { SCRIPT } from '../script.js';
import D from './film.js';
export default SCRIPT.map(s => { if (!D[s.id]) throw new Error('no drawing for scene ' + s.id); return { ...s, draw: D[s.id] }; });
