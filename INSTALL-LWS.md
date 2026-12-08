# Mettre QuantumShapes en ligne sur LWS, avec la boutique

## Ce qu'il faut
- Un hébergement LWS avec PHP 7.4 ou plus récent (cURL et `mail()` sont actifs par défaut).
- Un certificat SSL (HTTPS) : gratuit dans le panneau LWS (Let's Encrypt). Le paiement l'exige.
- Un compte Stripe (stripe.com), activé pour recevoir des paiements.

## Installation
1. Envoie par FTP `index.html` et tout le dossier `api/` dans le dossier du site (par exemple `/www/` ou `/www/quantumshapes/`).
2. Dans `api/`, crée `config.php` à partir de `config.example.php` (le kit privé contient un `config.php` avec les codes déjà remplis).
3. Remplis `site_url`, `stripe_secret` (commence par `sk_test_` pour essayer) et `mail_from` (une adresse de ton domaine, créée dans le panneau LWS).
4. Vérifie que le dossier `api/data/` est accessible en écriture (droits 755 ou 775). Le registre des ventes y est écrit.
5. Ouvre `https://ton-site/api/catalogue.php` : tu dois voir la liste des extensions et leurs prix.

## Tester
Avec une clé `sk_test_`, paie avec la carte de test Stripe `4242 4242 4242 4242` (date future, n'importe quel code). Au retour sur le jeu, la caisse s'ouvre et le code s'affiche.

Quand tout marche, remplace la clé par la clé `sk_live_`.

## Bon à savoir
- `config.php` contient ta clé Stripe et les codes : il ne doit jamais aller sur GitHub (il est dans `.gitignore`).
- Les codes d'activation marchent toujours, même sans la boutique.
- Hors du site (fichier ouvert en local, aperçu sur claude.ai), les boutons « Acheter » sont masqués automatiquement.
- `api/data/livraisons.json` garde la trace de chaque vente (session Stripe, extension, e-mail, date).
