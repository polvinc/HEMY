// The words of the film, scene by scene. A sentence is what the subtitle shows; speak.js turns it into what the voice reads.
// {t, v}: subtitle and voice, when they must differ. vis: what the picture shows. Every figure is calculated, none is measured
export const SCRIPT = [
  { id: 'objet', ch: 0, title: 'Polar Base Light : relecture de conception', say: [
    'Voici la Polar Base Light, la base de référence de la monture HEMY. Elle se place entre le trépied et la monture, et elle sert à pointer l’axe de la monture vers le pôle.',
    'Cette vidéo est une relecture : les charges, les articulations, les marges, les points faibles, puis les essais à faire.',
    'Tout est calculé. Rien n’est encore construit, ni mesuré.'],
    vis: 'La base seule tourne lentement. Ses chiffres principaux, puis le plan de la relecture.' },
  { id: 'charges', ch: 1, title: 'Ce que la base doit porter', say: [
    'La base porte la monture, et un télescope de 10,7 kg au plus, à 48° de latitude. Il n’y a pas de contrepoids.',
    'Quand le télescope passe sur le côté, son poids fait un moment de 30 N·m sur la base.',
    'On ajoute une rafale de 7 N·m. Et un accident : quelqu’un s’appuie au bout du tube, soit 150 N·m.'],
    vis: 'Monture et télescope sur le trépied, le télescope passe sur le côté. Les trois moments à la même échelle.' },
  { id: 'architecture', ch: 2, title: 'Quatre ensembles, deux réglages', say: [
    'En bas, la plaque de trépied, qui ne bouge pas. Au-dessus, le plateau d’azimut et ses deux joues tournent autour de la verticale.',
    'Entre les joues, le plateau basculant porte la monture. À l’arrière, l’étrier tient la molette d’altitude et sa tige filetée.',
    'Aucune pièce n’a d’ajustement serré. Le jeu est repris par des cônes, des ressorts, un serrage et de la colle.'],
    vis: 'La base en couleurs par ensemble rigide. Chaque ensemble s’allume quand on le nomme.' },
  { id: 'pivot', ch: 3, title: 'Le pivot d’altitude', say: [
    'Voici le pivot d’altitude, en coupe. Deux vis M12 à pointe conique tiennent le plateau basculant. Elles sont percées de part en part.',
    'Un axe en acier les traverse. Des rondelles ressorts tirent sur cet axe, et pressent chaque cône avec 2 200 N environ.',
    'Cet effort se referme dans l’axe : il n’écarte pas les joues. En service, un cône reçoit 700 N environ, et il reste appuyé sur tout son tour.',
    'Et si un cône se desserre, l’axe tient encore le plateau.'],
    vis: 'Coupe dans le plan du plateau basculant. Pièces nommées, puis le chemin de l’effort en rouge.' },
  { id: 'altitude', ch: 3, title: 'L’entraînement en altitude', say: [
    'La molette est une poulie du commerce, avec un écrou collé au milieu. Elle tourne dans l’étrier, entre deux butées à aiguilles.',
    'La tige filetée ne tourne pas. Elle monte ou elle descend, et le plateau la suit. Un tour de molette fait environ 46 minutes d’arc.',
    'Un second écrou tourne avec la molette. Des ressorts, placés au-dessus, le poussent vers le bas : le filet et les butées n’ont plus de jeu. Ces ressorts tiennent au moins 1,5 fois la plus forte traction.',
    'À chaque bout, une butée arrête la course avant que la tige ne sorte de l’écrou.'],
    vis: 'Coupe de profil qui bouge avec les vraies équations. Puis les deux butées.' },
  { id: 'azimut', ch: 4, title: 'L’azimut', say: [
    'En azimut, le plateau tourne autour d’un roulement à billes, collé au centre. Il glisse sur quatre bandes de PTFE, et trois vis à ressorts le pressent.',
    'La molette entraîne une vis M8. Cette vis entre dans un écrou rond, qui pivote dans la plaque de trépied. Elle reste donc toujours dans l’axe de son écrou.',
    'Au changement de sens, on perd environ 7 minutes d’arc, 13 au pire. Il faut donc toujours finir dans le même sens.'],
    vis: 'Coupe vue de dessus. Le plateau tourne, l’écrou rond pivote. Puis le jeu, en dents de molette.' },
  { id: 'marges', ch: 5, title: 'Les efforts et les marges', say: [
    'Voici les marges. Dans l’aluminium, la contrainte la plus forte est de 170 MPa, pour une limite de 240.',
    'La tige M6 porte le télescope à elle seule : 150 MPa avec la flexion, pour une limite de 640.',
    'Deux cas demandent votre attention. Un point de la plaque de trépied monte à 263 MPa. C’est sans doute un effet du modèle, mais ce n’est pas prouvé.',
    'Et dans l’accident, un cône reçoit plus que ses ressorts ne tiennent : il décolle, il marque son siège, puis l’axe prend la charge.'],
    vis: 'Tableau des contraintes et des efforts, avec leur limite et leur marge.' },
  { id: 'raideur', ch: 6, title: 'La raideur : l’objectif n’est pas tenu', say: [
    'Voici la base sous 70 N·m en altitude. Les mouvements sont grossis 200 fois.',
    'Sur le côté, elle est plus souple. On obtient 45 000 N·m par radian en altitude, et 39 000 sur le côté. L’objectif était de 50 000.',
    'C’est surtout le contact de la bride de la monture qui limite. Avec la bride du kit Power et ses deux vis de plus, on double la raideur sur le côté.'],
    vis: 'Déformée par éléments finis, en altitude puis sur le côté. Barres de raideur face à l’objectif.' },
  { id: 'moteurs', ch: 7, title: 'Les moteurs, en option', say: [
    'En option, deux moteurs entraînent les mêmes molettes, par des courroies. En altitude, le moteur donne 1,5 fois le couple demandé.',
    'En azimut, tout dépend du frottement. Dans le pire cas, le moteur cale. Il faut donc mesurer l’effort à la molette avant d’acheter les moteurs.',
    'Les deux moteurs ensemble ne marchent que de 40 à 51° de latitude. Ailleurs, on en démonte un.'],
    vis: 'La base avec ses deux moteurs et ses courroies, qui tournent. Marges de couple, plage de latitude.' },
  { id: 'fabrication', ch: 8, title: 'La fabrication', say: [
    'Il y a sept pièces à usiner, en aluminium, sans ajustement. Le devis réel est de 149 €, avant le port et les taxes. Avec les pièces du commerce, comptez environ 465 € pour une base.',
    'Le plus délicat se fait à l’atelier : percer les deux vis M12 à 6,5 mm. Il ne reste alors que 1,7 mm de paroi. Faites cet essai avant de commander l’usinage.'],
    vis: 'Les pièces usinées s’écartent. Puis la vis M12 percée, en coupe et cotée.' },
  { id: 'faiblesses', ch: 9, title: 'Les points faibles connus', say: [
    'Voici ce qu’il faut regarder en premier. Le télescope est suspendu à une seule tige M6. Seul le câble de sécurité la double.',
    'L’écrou de la molette d’altitude tient par de la colle et deux vis de pression. S’il glisse, la molette tourne dans le vide, mais le télescope reste tenu.',
    'Le métal est mince à côté des cônes : 1,5 mm. Et le frottement des bandes de PTFE est supposé, pas mesuré.'],
    vis: 'La base pâle. Chaque point faible s’allume en rouge quand on le nomme.' },
  { id: 'essais', ch: 9, title: 'Les essais, dans l’ordre', say: [
    'Avant de poser un télescope, il y a quatre essais. D’abord, l’écrou collé, avec 2,5 N·m. Ensuite, l’effort sur les deux molettes.',
    'Puis la charge, sur un banc : 7,6 kg sur une barre, à 60 cm de l’axe. Le comparateur doit bouger de 0,3 à 0,5 mm.',
    'Enfin, l’essai de basculement du trépied, avec le câble de sécurité en place.'],
    vis: 'Liste des essais, et le montage de l’essai de charge sur le côté.' },
  { id: 'decision', ch: 9, title: 'La décision', say: [
    'La question est simple : peut-on fabriquer un premier exemplaire, un seul, pour l’essayer ?',
    'Une personne qualifiée doit d’abord vérifier les plans. Les plans, les calculs et la 3D sont dans le dépôt.'],
    vis: 'La base tourne lentement. Trois réponses possibles.' },
  { id: 'fin', ch: 9, title: '', bare: true, say: [], min: 4, vis: 'Sources et voix.' }];
