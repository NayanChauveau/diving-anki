# Bilan thermique : correction ciblée — 16 octobre 2026

## Carte et défaut

`n2-froid-bilan-thermique-001`, publiée en Basic puis convertie en QCM, niveaux N2/N4.
Ancien recto : « Un plongeur frissonne malgré une activité musculaire. Quel bilan explique que sa température centrale puisse continuer à baisser ? »

**REVISE — CREDIBILITY, ISOLATION.** Le choix « pertes compensées » ne pouvait expliquer
la baisse annoncée. Il suffisait de raisonner sur le sens du mot « baisser » pour choisir
« pertes supérieures », sans connaître la physiologie du froid. Deux propositions ne
suffisaient pas à constituer un QCM pertinent. « Frissonne malgré une activité musculaire »
était aussi maladroit puisque les frissons sont eux-mêmes des contractions musculaires.

## Contrôle factuel

Sources consultées le 16 octobre 2026 :

- [DAN — Avoid the Chill](https://dan.org/safety-prevention/diver-safety/divers-blog/avoid-the-chill/), article du 16 octobre 2020, rubrique Signs and Symptoms : perte de chaleur supérieure à la production.
- [OpenStax — Biology 2e, 33.3 Homeostasis](https://openstax.org/books/biology-2e/pages/33-3-homeostasis), Heat Conservation and Dissipation : les contractions musculaires utilisent de l’énergie et produisent de la chaleur ; les frissons participent à cette production. La vasoconstriction réduit le débit sanguin périphérique et conserve la chaleur.

Les sources initiales restent attachées à la carte. Aucun seuil clinique ni geste de
prise en charge ajouté. Même objectif : comprendre pourquoi une réponse musculaire au
froid peut ne pas suffire à compenser les pertes. Pas de nouvelle identité ni de carte inverse.
La carte N4 sur la vasoconstriction interroge son effet propre ; elle ne remplace pas ce
raisonnement sur production musculaire et bilan global.

## Rédaction puis critique séparée

Rédaction temporaire en `draft`, puis lecture distincte de chaque proposition et du corrigé
par le même agent. Aucune relecture indépendante revendiquée.

Recto retenu : « En eau froide, un plongeur frissonne et sa température centrale continue
de baisser. Quelle interprétation du bilan thermique est correcte ? »

- **Clé — production augmentée mais inférieure aux pertes.** Les contractions contribuent à la thermogenèse ; la réponse ne se réduit plus au seul signe négatif du bilan.
- **Leurre — production diminuée parce que les frissons utilisent les réserves énergétiques.** Attrait : confondre dépense de réserves et perte de chaleur, comme si l’énergie consommée cessait d’être disponible sous forme thermique. Réfutation : les contractions produisent justement de la chaleur en utilisant cette énergie. Le recto ne décrit pas des réserves épuisées ; leur consommation ne démontre pas une baisse de production.
- **Leurre — production inchangée, frissons réduisant le débit sanguin cutané.** Attrait : attribuer à la réponse visible, les frissons, le mécanisme réel de conservation périphérique de chaleur. Réfutation : cette réduction de débit relève de la vasoconstriction ; les frissons ont un effet de production musculaire. La baisse de température annoncée ne suffit pas, à elle seule, à réfuter ce mécanisme mal attribué.

Seconde critique : **ACCEPT** après relecture.

- **ISOLATION** : eau froide, frissons et évolution centrale précisés ; la question demande une seule interprétation physiologique du bilan, sans paramètres cachés.
- **CREDIBILITY** : les deux leurres décrivent une confusion de thermorégulation ; aucun ne prétend à un équilibre thermique malgré la baisse donnée au recto. L’élimination demande de connaître le rôle des contractions et de la circulation cutanée.
- **LENGTH** : trois propositions de même registre, commençant par l’évolution de la production ; aucune clé seule prudente, ni distracteur rendu faux par un « toujours » ajouté.
- **WHY** : le corrigé distingue utilisation d’énergie, production de chaleur, pertes et vasoconstriction. Il réfute les deux erreurs sans renvoi à une lettre.
- **SENSE** : formulation directe ; retrait de « malgré une activité musculaire ». Le vocabulaire de circulation cutanée est expliqué par le mécanisme.

ID, `anki_model: basic`, niveaux et objectif conservés. Les vérifications techniques et
le contrôle des champs exportés complètent cette critique sans la remplacer.

## Vérifications techniques

`make check` réussi : 585 cartes valides, lint/format et typage sans erreur, schéma à jour, 22 tests réussis et un ignoré. Build final réussi (585 notes). Contrôle du recto et du verso extraits du package : nouvelle question, trois choix, une seule clé et explication à jour ; GUID attendu et modèle Basic historique conservés. Aucun import Anki ni commit effectué.
