<?php
// Crée une page de paiement Stripe Checkout pour une extension.
require __DIR__ . '/lib.php';
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { out(['ok' => false, 'err' => 'Méthode non autorisée.'], 405); }
$in = json_decode((string)file_get_contents('php://input'), true);
$id = is_array($in) && isset($in['dlc']) ? (string)$in['dlc'] : '';
$c = cfg();
if (!isset($c['dlc'][$id])) { out(['ok' => false, 'err' => 'Extension inconnue.'], 400); }
if (empty($in['consent'])) { out(['ok' => false, 'err' => 'Coche la case pour continuer.'], 400); }
$d = $c['dlc'][$id];
$s = stripe('POST', 'checkout/sessions', [
  'mode' => 'payment',
  'locale' => 'fr',
  'line_items' => [[
    'quantity' => 1,
    'price_data' => [
      'currency' => 'eur',
      'unit_amount' => (int)$d['prix'],
      'product_data' => ['name' => 'QuantumShapes — Extension ' . $d['nom']],
    ],
  ]],
  'metadata' => ['dlc' => $id, 'renonciation_retractation' => 'oui'],
  'payment_intent_data' => ['metadata' => ['dlc' => $id]],
  'success_url' => $c['site_url'] . '/?achat={CHECKOUT_SESSION_ID}',
  'cancel_url' => $c['site_url'] . '/?achat=annule',
]);
if (!$s || empty($s['url'])) { out(['ok' => false, 'err' => 'Le paiement n\'a pas pu être préparé. Réessaie dans un instant.'], 502); }
out(['ok' => true, 'url' => $s['url']]);
