<?php
// Après le paiement : vérifie auprès de Stripe que la session est payée,
// puis renvoie le code de l'extension (et l'envoie une fois par e-mail).
require __DIR__ . '/lib.php';
$sid = isset($_GET['s']) ? (string)$_GET['s'] : '';
if (!preg_match('/^cs_(test|live)_[A-Za-z0-9]+$/', $sid)) { out(['ok' => false, 'err' => 'Session invalide.'], 400); }
$s = stripe('GET', 'checkout/sessions/' . $sid);
if (!$s) { out(['ok' => false, 'err' => 'Session introuvable.'], 404); }
if (($s['payment_status'] ?? '') !== 'paid') { out(['ok' => false, 'wait' => true]); }
$c = cfg();
$id = $s['metadata']['dlc'] ?? '';
if (!isset($c['dlc'][$id])) { out(['ok' => false, 'err' => 'Extension inconnue.'], 400); }
$d = $c['dlc'][$id];
$reg = registre_lire();
if (!isset($reg[$sid])) {
  $email = $s['customer_details']['email'] ?? '';
  $envoye = $email ? envoyer_code($email, $d['nom'], $d['code']) : false;
  registre_ajouter($sid, ['dlc' => $id, 'email' => $email, 'montant' => $s['amount_total'] ?? null, 'date' => date('c'), 'mail' => $envoye]);
}
out(['ok' => true, 'dlc' => $id, 'code' => $d['code']]);
