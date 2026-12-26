// The film: the words of script.js with the drawings of ch0.js to ch9.js. build.sh writes a shorter list for the test of one chapter
import { SCRIPT } from '../script.js';
import c0 from './ch0.js'; import c1 from './ch1.js'; import c2 from './ch2.js'; import c3 from './ch3.js'; import c4 from './ch4.js'; import c5 from './ch5.js'; import c6 from './ch6.js'; import c6b from './ch6b.js'; import c7 from './ch7.js'; import c8 from './ch8.js'; import c9 from './ch9.js';
const D = Object.assign({}, c0, c1, c2, c3, c4, c5, c6, c6b, c7, c8, c9);
export default SCRIPT.map(s => { if (!D[s.id]) throw new Error('no drawing for scene ' + s.id); return { ...s, draw: D[s.id] }; });
