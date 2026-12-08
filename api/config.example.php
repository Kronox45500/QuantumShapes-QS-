<?php
// Copie ce fichier en « config.php » sur ton hébergement LWS, puis remplis-le.
// config.php ne doit JAMAIS être mis sur GitHub (il est dans .gitignore).
return [
  // Adresse publique du jeu (dossier qui contient index.html), sans « / » final.
  'site_url' => 'https://www.exemple.fr/quantumshapes',

  // Clé secrète Stripe : Tableau de bord Stripe → Développeurs → Clés API.
  // Commence par sk_test_ pour les essais, sk_live_ pour les vraies ventes.
  'stripe_secret' => 'sk_test_REMPLACE_MOI',

  // Expéditeur des e-mails de livraison (une adresse de ton domaine LWS).
  'mail_from' => 'boutique@exemple.fr',
  'mail_name' => 'QuantumShapes',

  // Les extensions en vente : prix en centimes, et le code d'activation
  // (celui de codes.json dans le kit privé).
  'dlc' => [
    'temps'   => ['nom' => 'Temps',       'prix' => 299, 'code' => 'QS-TEMPS-XXXX-XXXX-XXXX'],
    'gravite' => ['nom' => 'Gravité',     'prix' => 299, 'code' => 'QS-GRAVI-XXXX-XXXX-XXXX'],
    'chimie'  => ['nom' => 'Chimie',      'prix' => 299, 'code' => 'QS-CHIMI-XXXX-XXXX-XXXX'],
    'elec'    => ['nom' => 'Électricité', 'prix' => 299, 'code' => 'QS-ELECT-XXXX-XXXX-XXXX'],
  ],
];
