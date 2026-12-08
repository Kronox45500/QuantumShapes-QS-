<?php
// Fonctions communes de la boutique QuantumShapes.
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');

function cfg() {
  static $c = null;
  if ($c === null) {
    $f = __DIR__ . '/config.php';
    if (!is_file($f)) { out(['ok' => false, 'err' => 'Boutique non configurée.'], 503); }
    $c = require $f;
  }
  return $c;
}

function out($data, $status = 200) {
  http_response_code($status);
  echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
  exit;
}

function prix_txt($cents) {
  return number_format($cents / 100, 2, ',', ' ') . ' €';
}

// Appel à l'API Stripe avec cURL (pas besoin de Composer).
function stripe($method, $path, $params = []) {
  if (isset(cfg()['stripe_mock'])) { return call_user_func(cfg()['stripe_mock'], $method, $path, $params); } // tests uniquement
  $ch = curl_init('https://api.stripe.com/v1/' . $path . ($method === 'GET' && $params ? '?' . http_build_query($params) : ''));
  curl_setopt_array($ch, [
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_USERPWD => cfg()['stripe_secret'] . ':',
    CURLOPT_TIMEOUT => 20,
  ]);
  if ($method === 'POST') {
    curl_setopt($ch, CURLOPT_POST, true);
    curl_setopt($ch, CURLOPT_POSTFIELDS, http_build_query($params));
  }
  $body = curl_exec($ch);
  $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
  curl_close($ch);
  $json = json_decode((string)$body, true);
  if ($code < 200 || $code >= 300 || !is_array($json)) { return null; }
  return $json;
}

// Petit registre des livraisons (évite d'envoyer deux fois le même e-mail).
function registre_lire() {
  $f = __DIR__ . '/data/livraisons.json';
  if (!is_file($f)) { return []; }
  $d = json_decode((string)file_get_contents($f), true);
  return is_array($d) ? $d : [];
}
function registre_ajouter($session, $info) {
  $f = __DIR__ . '/data/livraisons.json';
  $fp = fopen($f, 'c+');
  if (!$fp) { return; }
  flock($fp, LOCK_EX);
  $d = json_decode((string)stream_get_contents($fp), true);
  if (!is_array($d)) { $d = []; }
  $d[$session] = $info;
  ftruncate($fp, 0); rewind($fp);
  fwrite($fp, json_encode($d, JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT));
  flock($fp, LOCK_UN); fclose($fp);
}

function envoyer_code($email, $nom, $code) {
  $c = cfg();
  $sujet = '=?UTF-8?B?' . base64_encode('Ton extension QuantumShapes : ' . $nom) . '?=';
  $texte = "Bonjour,\n\nMerci pour ton achat ! Voici le code de l'extension « $nom » :\n\n    $code\n\n"
         . "Dans le jeu : menu principal → Extensions → entre le code.\n"
         . "Il marche sur n'importe quel navigateur, garde-le précieusement.\n\n"
         . "Bonne fabrique !\nL'atelier QuantumShapes\n" . $c['site_url'] . "\n";
  $de = '=?UTF-8?B?' . base64_encode($c['mail_name']) . '?= <' . $c['mail_from'] . '>';
  $entetes = "From: $de\r\nReply-To: " . $c['mail_from'] . "\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n";
  return @mail($email, $sujet, $texte, $entetes, '-f' . $c['mail_from']);
}
