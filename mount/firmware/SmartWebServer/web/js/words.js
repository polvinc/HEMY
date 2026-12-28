// English and French. Each text is written in both languages at the place where it is used: T("Park", "Garer")

const lang = (l => l === "en" || l === "fr" ? l : /^fr/i.test(navigator.language || "") ? "fr" : "en")(store.get("lang"));
const T = (en, fr) => lang === "fr" ? fr : en;
document.documentElement.lang = lang;

const comma = s => lang === "fr" ? String(s).replace(".", ",") : String(s);

// why the mount refused: the numbers of OnStepX (CommandErrors.h), and those of the link (MountLink.h)
function errorText(e) {
  return {
    [-1]: T("The mount did not answer. Check what it is doing before you try again.", "La monture n'a pas répondu. Regardez ce qu'elle fait avant de recommencer."),
    [-2]: T("The page lost the Wi-Fi module.", "La page a perdu le module Wi-Fi."),
    [-3]: T("Stopped.", "Arrêté."),
    [-4]: T("This command is not allowed from the page.", "Cette commande n'est pas permise depuis la page."),
    [-5]: T("Too many commands at once. Try again.", "Trop de commandes à la fois. Recommencez."),
    1: T("The mount refused.", "La monture a refusé."),
    2: T("This firmware does not know this command.", "Ce firmware ne connaît pas cette commande."),
    4: T("The value is out of range.", "La valeur est hors des limites permises."),
    5: T("The mount did not understand the value.", "La monture n'a pas compris la valeur."),
    6: T("The alignment failed. Start it again.", "L'alignement a échoué. Recommencez-le."),
    7: T("No alignment has been started.", "Aucun alignement n'est commencé."),
    8: T("Only possible when the mount is parked or at home.", "Possible seulement quand la monture est garée ou à sa position de départ."),
    9: T("The mount is already parked.", "La monture est déjà garée."),
    10: T("Parking failed.", "La mise au parking a échoué."),
    11: T("The mount is not parked.", "La monture n'est pas garée."),
    12: T("No park position is set yet.", "Aucune position de parking n'est enregistrée."),
    13: T("The goto failed.", "Le pointage a échoué."),
    14: T("The object list of the mount is full.", "La liste d'objets de la monture est pleine."),
    15: T("Too low: below the horizon limit.", "Trop bas : sous la limite d'horizon."),
    16: T("Too high: above the overhead limit.", "Trop haut : au-dessus de la limite du zénith."),
    17: T("The motors are off, or the time is not set. Set the time, then start tracking.", "Les moteurs sont coupés, ou l'heure n'est pas réglée. Réglez l'heure, puis lancez le suivi."),
    18: T("The mount is parked. Unpark it first.", "La monture est garée. Sortez-la du parking d'abord."),
    19: T("The mount is already going somewhere.", "La monture est déjà en route."),
    20: T("Outside the limits of the mount.", "Hors des limites de la monture."),
    21: /^1/.test(V["h?"]) ? T("The home sensors and the memory of the mount do not agree, or the last homing failed. Bring both axes near home with the direction buttons, hold the tube, then use Home (Reset).", "Les capteurs de départ et la mémoire de la monture ne sont pas d'accord, ou la dernière recherche a échoué. Ramenez les deux axes près du départ avec les touches, tenez le tube, puis utilisez « La monture est au départ ».")
      : T("Motor driver fault. Switch off, then check the cables.", "Défaut d'un pilote de moteur. Coupez l'alimentation, puis vérifiez les câbles."),
    22: T("The mount is moving. Wait until it stops.", "La monture bouge. Attendez qu'elle s'arrête."),
    23: T("The mount refused, without saying why.", "La monture a refusé, sans dire pourquoi.")
  }[e] || T(`The mount refused (error ${e}).`, `La monture a refusé (erreur ${e}).`);
}

// the alarm at the end of the status
const alarmText = a => ({
  1: T("Motor driver fault", "Défaut d'un pilote de moteur"),
  2: T("Below the horizon limit", "Sous la limite d'horizon"),
  3: T("Limit or home sensor", "Capteur de limite ou de départ"),
  4: T("Declination limit", "Limite en déclinaison"),
  5: T("Right ascension limit", "Limite en ascension droite"),
  6: T("Under the pole limit", "Limite sous le pôle"),
  7: T("Meridian limit", "Limite au méridien"),
  8: T("Sync refused", "Synchronisation refusée"),
  9: T("Parking failed", "Mise au parking ratée"),
  10: T("Goto failed", "Pointage raté"),
  11: T("Unknown fault", "Défaut inconnu"),
  12: T("Above the overhead limit", "Au-dessus de la limite du zénith"),
  13: T("Weather", "Météo"),
  14: T("Time and place not known", "Heure et lieu inconnus"),
  15: T("Settings memory fault", "Défaut de la mémoire des réglages")
}[a] || "");

const COMPASS = lang === "fr" ? ["N", "NE", "E", "SE", "S", "SO", "O", "NO"] : ["N", "NE", "E", "SE", "S", "SW", "W", "NW"];
const azText = az => round(mod(az, TURN)/DEG) % 360 + "° " + compass(az);
const compass = az => COMPASS[round(mod(az, TURN)/(PI/4)) % 8];

const CONSTELLATIONS = "And Andromeda,Ant Antlia,Aps Apus,Aqr Aquarius,Aql Aquila,Ara Ara,Ari Aries,Aur Auriga,Boo Boötes,Cae Caelum,Cam Camelopardalis,Cnc Cancer,CVn Canes Venatici,CMa Canis Major,CMi Canis Minor,Cap Capricornus,Car Carina,Cas Cassiopeia,Cen Centaurus,Cep Cepheus,Cet Cetus,Cha Chamaeleon,Cir Circinus,Col Columba,Com Coma Berenices,CrA Corona Australis,CrB Corona Borealis,Crv Corvus,Crt Crater,Cru Crux,Cyg Cygnus,Del Delphinus,Dor Dorado,Dra Draco,Equ Equuleus,Eri Eridanus,For Fornax,Gem Gemini,Gru Grus,Her Hercules,Hor Horologium,Hya Hydra,Hyi Hydrus,Ind Indus,Lac Lacerta,Leo Leo,LMi Leo Minor,Lep Lepus,Lib Libra,Lup Lupus,Lyn Lynx,Lyr Lyra,Men Mensa,Mic Microscopium,Mon Monoceros,Mus Musca,Nor Norma,Oct Octans,Oph Ophiuchus,Ori Orion,Pav Pavo,Peg Pegasus,Per Perseus,Phe Phoenix,Pic Pictor,Psc Pisces,PsA Piscis Austrinus,Pup Puppis,Pyx Pyxis,Ret Reticulum,Sge Sagitta,Sgr Sagittarius,Sco Scorpius,Scl Sculptor,Sct Scutum,Ser Serpens,Sex Sextans,Tau Taurus,Tel Telescopium,Tri Triangulum,TrA Triangulum Australe,Tuc Tucana,UMa Ursa Major,UMi Ursa Minor,Vel Vela,Vir Virgo,Vol Volans,Vul Vulpecula";
const constellation = Object.fromEntries(CONSTELLATIONS.split(",").map(s => [s.slice(0, 3), s.slice(4)]));

// French names of the best known objects, by NGC number (8000 + IC, 7900 + Messier)
const FRENCH = { 224: "Galaxie d'Andromède", 1976: "Grande nébuleuse d'Orion", 6720: "Nébuleuse de la Lyre", 6853: "Nébuleuse de l'Haltère", 7945: "Pléiades", 5194: "Galaxie des Chiens de chasse", 598: "Galaxie du Triangle",
  3031: "Galaxie de Bode", 3034: "Galaxie du Cigare", 5457: "Galaxie du Moulinet", 1952: "Nébuleuse du Crabe", 6523: "Nébuleuse de la Lagune", 6514: "Nébuleuse Trifide", 6611: "Nébuleuse de l'Aigle", 6618: "Nébuleuse Oméga",
  6205: "Grand amas d'Hercule", 2632: "Amas de la Crèche", 3587: "Nébuleuse du Hibou", 4594: "Galaxie du Sombrero", 4826: "Galaxie de l'Œil noir", 7000: "Nébuleuse de l'Amérique du Nord", 869: "Double amas de Persée", 884: "Double amas de Persée",
  7293: "Nébuleuse de l'Hélice", 2237: "Nébuleuse de la Rosace", 2392: "Nébuleuse de l'Esquimau", 7662: "Nébuleuse de la Boule de neige bleue", 6543: "Nébuleuse de l'Œil de chat", 7635: "Nébuleuse de la Bulle", 6960: "Petite dentelle du Cygne",
  6992: "Grande dentelle du Cygne", 6995: "Grande dentelle du Cygne", 6888: "Nébuleuse du Croissant", 7023: "Nébuleuse de l'Iris", 253: "Galaxie du Sculpteur", 891: "Galaxie de l'Aiguille d'argent", 4565: "Galaxie de l'Aiguille",
  5055: "Galaxie du Tournesol", 6705: "Amas du Canard sauvage", 6405: "Amas du Papillon", 2264: "Amas de l'Arbre de Noël", 2024: "Nébuleuse de la Flamme", 281: "Nébuleuse Pacman", 7380: "Nébuleuse du Sorcier", 9396: "Nébuleuse de la Trompe d'éléphant",
  9805: "Nébuleuse du Cœur", 9848: "Nébuleuse de l'Âme", 8434: "Nébuleuse de la Tête de cheval", 8405: "Nébuleuse de l'Étoile flamboyante", 8443: "Nébuleuse de la Méduse", 13146: "Nébuleuse du Cocon", 13070: "Nébuleuse du Pélican", 3628: "Galaxie du Hamburger",
  4631: "Galaxie de la Baleine", 4656: "Galaxie de la Crosse de hockey", 4038: "Galaxies des Antennes", 4039: "Galaxies des Antennes", 3242: "Fantôme de Jupiter", 7009: "Nébuleuse Saturne", 6302: "Nébuleuse du Papillon", 3372: "Nébuleuse de la Carène",
  5139: "Oméga du Centaure", 104: "47 du Toucan", 2070: "Nébuleuse de la Tarentule", 650: "Petite nébuleuse de l'Haltère", 1499: "Nébuleuse Californie", 6334: "Nébuleuse de la Patte de chat", 6826: "Nébuleuse clignotante", 457: "Amas de la Chouette", 7789: "Rose de Caroline" };
