# QuantumShapes

Jeu d'usine et d'automatisation qui tourne dans le navigateur, en un seul fichier `index.html`.

On extrait des formes sur des gisements, on les découpe, retourne, empile, peint, catapulte et trie, puis on les met en superposition quantique avant de les livrer au noyau central.

## Jouer

Ouvre `index.html` dans un navigateur récent (Chrome, Firefox, Edge, Safari). Rien à installer.

Pour le publier en ligne, active GitHub Pages sur la branche `main` (Settings → Pages) : le jeu sera servi à l'adresse du site.

## Contenu

- 25 machines : convoyeurs (normal et rapide), fusionneur à 3 entrées, entrepôt nommable avec sorties réglables, répartiteur, trieur, tunnel, catapulte, portail, silo, corbeille, extracteur, découpeur, rotateur, empileur, dépileur, miroir, inverseur, peintre, mélangeur, négatif, décapant, superposeur, observateur, duplicateur.
- 70 niveaux répartis en 8 chapitres, avec trois pièces supplémentaires (feuille, anneau, éclat), puis un mode libre, et 5 familles d'améliorations.
- Étoiles à gagner : commandes bonus, 40 succès et une boutique de décorations (noyau, tapis, table).
- Recettes : clic sur n'importe quelle forme pour voir sa fabrication étape par étape.
- Inventaire avec barre rapide (1 à 0, F, G) et favoris, rangé par catégories (Transport, Aiguillage, Stockage…), triable et filtrable.
- Formes des niveaux propres à chaque monde : jamais deux fois la même, même en mode libre.
- Puces : enregistrer un montage et le recopier dans tous les mondes.
- Catalogue de puces : 14 montages tout faits et testés (découpe, peinture, collecteur 5 voies, croisement, filtre…) à ajouter en un clic.
- Outils Effacer (zone), Déplacer, copier / couper / coller, vitesse du temps de l'arrêt à ×5.
- Guide des machines avec une démonstration animée de chacune.
- Qualité des effets adaptative, sauvegarde automatique toutes les 30 secondes et écran de secours en cas d'erreur.
- Dix emplacements de mondes, difficultés (Détendu, Classique, Exigeant, Créatif), éditeur d'emblème, import et export de sauvegardes.
- Tutoriel, statistiques, musée des formes, tableau des mélanges de couleurs.

## Extensions

Huit extensions sont incluses dans le jeu, **chiffrées** (AES-256-GCM, clé dérivée du code par PBKDF2) : sans leur code d'activation, leur contenu est illisible, même en lisant le code source. Chacune ajoute une pièce, quatre machines et une campagne de 30 niveaux en 3 chapitres :

- **Temps** : rouage, écho, rembobineur, vieillisseur, accélérateur.
- **Gravité** : planète, effondreur, orbiteur, lévitateur, compresseur.
- **Chimie** : goutte, transmutateur, réacteur, distillateur, dissolveur.
- **Électricité** : éclair, dynamo, pylône, soudeur, inducteur (réseau électrique).
- **Optique** : prisme, loupe, kaléidoscope, diffracteur, éclipse.
- **Origami** : pli, plieuse, cranteuse, colleuse, froisseur.
- **Jardin** : pétale, arrosoir, bouturage, greffoir, montée de sève.
- **Climat** : flocon, congélateur, fondoir, souffleur, orage.

Menu principal → Extensions → entrer le code. Puis créer un monde et choisir l'extension dans « Contenu ».

## Commandes principales

| Touche | Action |
|---|---|
| Clic gauche | Poser, tracer un convoyeur en glissant |
| Clic droit | Supprimer (double clic droit : lâcher l'outil) |
| R / T / P | Tourner / variante (sens du rotateur, type de convoyeur) / pipette |
| E / V / M / X | Inventaire / puces / déplacer / effacer |
| Ctrl + C / X / V | Copier / couper / coller une zone |
| J / C / I | Guide des machines / mélanges de couleurs / détails de la mission |
| K | Progression : commandes, succès, boutique |
| B | Revenir au noyau (la souris contre un bord d'écran fait aussi défiler la carte) |
| − / + | Vitesse du temps |
| Échap | Menu de pause |

Les sauvegardes sont gardées dans le stockage local du navigateur ; exporte-les depuis le menu pour les transférer.

## Crédits

Musiques : blesksound, prettyjohn1 et mondamusic (Pixabay). Bruitages fabriqués par modélisation physique avec `sfx/make.py` (bois, carton, papier, métal), intégrés au jeu.
Le dossier `music/` doit rester à côté de `index.html`.


Polices intégrées, sous licence SIL Open Font License 1.1 : Patrick Hand (Patrick Wagesreiter), Lilita One (Juan Montoreano), Courier Prime (Alan Dague-Greene).
