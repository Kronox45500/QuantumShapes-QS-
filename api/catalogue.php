<?php
// Liste des extensions en vente et leurs prix (sans les codes !).
require __DIR__ . '/lib.php';
$cat = [];
foreach (cfg()['dlc'] as $id => $d) {
  $cat[$id] = ['nom' => $d['nom'], 'prix' => prix_txt($d['prix'])];
}
out(['ok' => true, 'cat' => $cat]);
