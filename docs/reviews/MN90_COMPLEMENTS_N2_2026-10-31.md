# Compléments MN90 N2 — 31 octobre 2026

Lot de quatre QCM ajoutés au chapitre 12 (`cards/n2/12-tables.yaml`), niveau N2,
après un nouveau recoupement du mode d’emploi FFESSM des tables MN90.

## Sources contrôlées

- FFESSM — Tables et mode d’emploi, juillet 2005, p.1–8 (exemplaire téléchargé par
  l’utilisateur le 31/10/2026, identique en contenu à
  https://ffessm-ctr-aura.fr/wp-content/uploads/2019/03/MN90.pdf déjà cité).
- N2-S05 — Tables MN90-FFESSM, Éditions GAP / Alain Foret, novembre 2013, p.1–6
  (`sources/n2-complements-2026-10-11/tables-mn90.pdf`). Mêmes procédures et valeurs.
- MFT N2 FFESSM mai 2026, p.12 : « Résolution d’au moins un problème de table (pas
  d’utilisation planifiée, pas de lecture inverse, pas d’utilisation en altitude ni de
  mélanges autres que l’air, pas de respiration d’O2 en surface ou au palier) » ; p.17
  et 20 : principes de la table, différents types de plongée.
- Newsletter FFESSM novembre 2024 p.1–2 et article Subaqua « Procédures de rattrapage
  lors de remontées anormales avec un ordinateur » (publié le 14/11/2024, modifié le
  08/12/2025, relu le 31/10/2026).

## Décision de périmètre

Le 6 octobre, P409 (remontée rapide MN90) et P410 (palier interrompu MN90) avaient été
écartés : « procédure historique, pas une seconde procédure à mémoriser »
(`PREPARATION_GLOBALE.md`). Le recoupement du 11 octobre avait maintenu cette séparation.

Décision révisée à la demande de l’utilisateur le 31/10/2026, avec le motif suivant.
Le MFT N2 mai 2026 exige un problème de table et n’en exclut que la planification,
la lecture inverse, l’altitude, les mélanges et l’O2. La remontée rapide et le palier
interrompu restent donc des types de problème de table. Le texte fédéral de 2024 annonce
remplacer les procédures MN90, mais son titre et l’article Subaqua le limitent à la
plongée à l’air ou au nitrox **avec ordinateur**. Les cartes interrogent donc la règle
de la table dans un exercice de tables, en opposant la procédure ordinateur comme leurre.
Les cartes du chapitre 14 (`n2-remontees-anormales-rattrapage-001`,
`-interruption-001`) restent les cartes ordinateur ; l’interférence entre les deux
contextes est volontaire et explicitée dans chaque corrigé. P409/P410 sont couverts par
P646–P648 ; aucun ID existant n’est modifié.

Restent exclus : altitude, nitrox, tableau III, paliers à l’O2 (MFT N2 p.12) ; 60 m et
tables de secours 62/65 m (hors domaine N2) ; réimmersion après une plongée successive
ou consécutive (combinaison réservée à un niveau ultérieur) ; tableau IV (calcul couvert
par les cartes de DTR).

Niveaux : N2 seulement. La pertinence N3 n’a pas été revue dans ce lot ; ne pas ajouter
N3 sans relecture du MFT N3 et consignation dans `docs/reviews/n3/`.

## Revue par ID

Rédaction par la session principale ; critique distincte en lecture seule par un
relecteur séparé (sous-agent), puis corrections et nouvelle critique des IDs révisés.

### P646 — n2-tables-remontee-rapide-001

Apport : procédure MN90 de remontée rapide, absente du catalogue (seule la procédure
ordinateur 2024 était interrogée). Faits : 2005 p.2–3, 2013 p.3. Clé unique.

Première critique : CREDIBILITY/LENGTH rejetés. La clé était l’intersection des
éléments majoritaires (« 5 min » ×2, « paliers de la table » ×2) et « la table » isolait
le leurre 2024. Correction : plan 2×2 (durée de l’arrêt × suite de la remontée) et
« paliers recalculés » au lieu de « paliers de la table ».

| Leurre | Attrait | Réfutation |
| --- | --- | --- |
| 3 min à 15 m, puis paliers recalculés avec au moins 2 min à 3 m | Les 3 min du recto (délai de réimmersion) sont prises pour la durée de l’arrêt | L’arrêt à demi-profondeur dure 5 min ; 3 min est le délai pour redescendre |
| 5 min à 15 m, puis au moins 1 min à 6 m et 5 min à 3 m | Procédure fédérale 2024 apprise au chapitre 14, actuelle et proche | Elle vise la plongée à l’air avec ordinateur ; la table relit les paliers avec la nouvelle durée, avec au moins 2 min à 3 m |
| 3 min à 15 m, puis au moins 1 min à 6 m et 5 min à 3 m | Cumul des deux confusions précédentes, qui partagent le « 3 min » des deux textes | Mêmes réfutations ; aucune des deux procédures ne fixe un arrêt de 3 min |

### P647 — n2-tables-remontee-rapide-calcul-001

Apport : application chiffrée de la durée à retenir après remontée rapide. Ligne 30 m
contrôlée (2005 p.4) : 20 min → 2 min à 3 m ; 25 min → 4 min ; 30 min → 9 min, DTR 12, GPS I.
10 h 00 → 10 h 28 = 28 min, ligne 30 min. Clé unique.

| Leurre | Attrait | Réfutation |
| --- | --- | --- |
| 30 m et 25 min | Ajouter seulement les 5 min d’arrêt à la durée initiale | La durée court jusqu’à la fin de l’arrêt et inclut remontée, surface et redescente |
| 30 m et 20 min | Règle ordinaire : durée arrêtée au départ du fond | La procédure de remontée rapide prolonge la durée jusqu’à la fin de l’arrêt à 15 m |
| 15 m et 30 min | Prendre l’arrêt à demi-profondeur pour une nouvelle profondeur de plongée | La lecture conserve la profondeur maximale, 30 m |

Convergence modérée relevée (30 m ×3) et acceptée : la remplacer ferait perdre la
confusion « durée arrêtée au départ du fond », la plus fréquente.

### P648 — n2-tables-palier-interrompu-001

Apport : procédure MN90-FFESSM du palier interrompu. Faits : 2005 p.3 ; 2013 p.1 et 3
(FFESSM depuis 1998 : refaire le palier interrompu ; Marine nationale : recommencer tous
les paliers) ; 2024 : poursuivre et ajouter 3 min à 3 m, avec ordinateur. Le profil
1 min à 6 m + 20 min à 3 m est la ligne 35 m / 30 min (2005 p.5). Clé unique grâce à
« MN90-FFESSM » au recto.

Première critique : SENSE/WHY. « plus 3 min » elliptique → « plus 3 min à 3 m » ;
« ordinateur » → « air avec ordinateur » ; tautologie « ignore l’interruption »
remplacée par l’absence de crédit des minutes déjà faites.

| Leurre | Attrait | Réfutation |
| --- | --- | --- |
| Faire les 8 min restantes à 3 m | Créditer intuitivement les 12 min déjà faites | Le palier interrompu est refait entièrement, sans crédit |
| Faire les 8 min restantes à 3 m, plus 3 min à 3 m | Procédure 2024 du chapitre 14 | Elle concerne la plongée à l’air avec ordinateur |
| Refaire 1 min à 6 m, puis 20 min à 3 m | Mode d’emploi de la Marine nationale | La FFESSM ne fait reprendre que le palier interrompu |

### P649 — n2-tables-majoration-arrondis-001

Apport : arrondis du tableau II, jusque-là seulement mentionnés (l’exercice
`n2-tables-successive-001` donne directement 0,99). Valeurs 2005 p.6 : 0,92 → 13 (20 m),
12 (22 m) ; 0,95 → 17 (20 m), 15 (22 m). Règles 2005 p.2 et 2013 p.2. Les quatre choix
sont les quatre combinaisons d’arrondi ; la clé n’est ni le minimum ni le maximum.

Première critique : SENSE, phrase « Prendre plus d’azote résiduel ne sous-estime pas
la charge restante » reformulée.

| Leurre | Attrait | Réfutation |
| --- | --- | --- |
| 12 min | Appliquer à l’azote la règle « valeur inférieure » de l’intervalle (tableau I) | Au tableau II, l’azote résiduel s’arrondit vers le haut |
| 17 min | Prendre 20 m, ou la plus grande majoration jugée plus prudente | La profondeur s’arrondit à 22 m, profondeur ensuite utilisée pour les paliers |
| 13 min | Appliquer la règle du tableau I aux deux entrées | Les deux entrées du tableau II s’arrondissent vers le haut |

## Seconde critique et statut

Seconde critique du relecteur séparé, après corrections : ACCEPT_ALL=yes. Plan 2×2 de
P646 équilibré, quatrième choix défendable (cumul de deux confusions réelles) et corrigé
couvrant chaque choix ; P648 et P649 corrigés acceptés ; P647 accepté avec sa
convergence modérée. Contrôle factuel et pédagogique réussis : les quatre cartes passent
en `reviewed`. Le build et l’inspection des rectos/versos restent à faire avec la
prochaine vérification globale.
