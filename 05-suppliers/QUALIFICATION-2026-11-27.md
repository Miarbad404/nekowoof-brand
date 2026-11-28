# NEKOWOOF — Qualification fournisseurs / avancement du 27 novembre 2026

> Périmètre : USA, achats, catalogue, marges, fabrication, livraison et SAV. Document de travail, **pas une autorisation d'achat, de communication externe ou de déploiement technique**. Source historique : [SUPPLIER-RECAP](./SUPPLIER-RECAP.md).

## Légende et hiérarchie de preuve

- **[V] Vérifié documentaire** : contenu retrouvé sur une page officielle à la date indiquée. Ne vaut ni commande testée ni engagement contractuel.
- **[D] Déclaré fournisseur** : réponse commerciale relatée dans le dossier initial. À confirmer dans le compte, devis ou contrat.
- **[P] Proposition interne** : recommandation non encore validée par le propriétaire.
- **[DEC] Décision validée** : explicitement fixée par le propriétaire / consignes de projet.
- **[Q] Question ouverte** : information absente, conflictuelle ou non testée.

## 1. État commercial réel

- [DEC] Marché initial : États-Unis. Produits prioritaires : Fine Art Print, Framed Art, Gallery Canvas ; Framed Canvas reste à évaluer. Deux gammes : Custom Creations et NekoWoof Originals.
- [DEC] Aucune fabrication d'un Custom avant **approbation explicite et tracée du client pour une version précise** ; aucune dépense, commande d'échantillon, abonnement payant ou communication externe sans autorisation préalable.
- [DEC] Aucune modification du thème Studio, du code, de l'architecture ni d'une autre branche que `docs/suppliers`. Mission B développement annulée ; Mission A demeure.
- [Q] Aucun fournisseur final, prix retail, liste des variantes approuvées, compte fournisseur effectivement ouvert, crédit effectivement activé, commande d'échantillon exécutée ni livraison réelle constatée dans le dossier de référence. Ne pas inférer une absence certaine hors dossier.
- [P] Prodigi et Lumaprints restent les deux fournisseurs à qualifier en priorité ; Printful, Printify, Gelato et FinerWorks restent des candidats, sans classement final.

## 2. Informations nouvellement vérifiées sur pages officielles (27/11/2026)

### Prodigi

1. [V] Le *pause/edit window* permet 2 h, 6 h, 24 h ou **maintien indéfini jusqu'à libération manuelle** ; l'absence de délai est le comportement par défaut (traitement immédiat). Avant libération, modification possible notamment SKU, image, vitesse de livraison, adresse (sauf pays), inserts, lignes. Source : https://support.prodigi.com/hc/en-us/articles/13157931074076-Can-I-pause-orders
2. [V] La FAQ Shopify conseille « Pause indefinitely, until manually released » pour les commandes personnalisées ; elle demande de **créer les listings Shopify d'abord**, puis de les importer dans Prodigi. Cela nuance la déclaration fournisseur précédente sur la génération/synchronisation des fiches produit. **Écart documentaire à clarifier**. Source : https://www.prodigi.com/faq/shopify/
3. [V] La FAQ Shopify avertit que le réglage Shopify « automatically fulfil orders » peut empêcher la remontée des mises à jour de suivi. Source identique.
4. [V] **Print API v5** : brouillons éditables avant soumission, meilleure visibilité cycle de vie, sandbox et statuts. Article Prodigi daté du 26/11/2026 : https://www.prodigi.com/blog/behind-prodigi-api-v5/ ; FAQ : https://www.prodigi.com/faq/print-api/ ; référence : https://www.prodigi.com/print-api/docs/ . [Q] Tester effectivement le chemin Shopify-vers-brouillon / API v5 sans double transmission et avec fichier final personnalisé.
5. [V] Des différences de dimension réelle cm/in existent selon pays de fabrication pour certains SKUs globaux : exemple annoncé GLOBAL-FAP-18x24 = 18x24 in aux USA versus 45x60 cm au UK. Geler dimensions présentées par pays/SKU. https://support.prodigi.com/hc/en-us/articles/13165507220764-Prints-are-listed-in-cm-and-inches-what-will-be-the-size-of-my-print
6. [V] Plateforme de base sans abonnement obligatoire. Prodigi Pro optionnel £40/mois (ou équivalent £35/mois avec paiement annuel) et réduction générale annoncée de 15 % sur la plupart des produits, 10 % textile ; les inserts ont réduction de 75 %. **Aucun abonnement souscrit**. Sources : https://www.prodigi.com/faq/about-prodigi/ ; https://support.prodigi.com/hc/en-us/articles/19847909843100-How-much-can-I-save-with-Prodigi-Pro ; https://www.prodigi.com/faq/packaging/ . Point mort théorique sans insert, à 15 % de produits éligibles : £40/0,15 = £266,67 de dépense mensuelle de production éligible, hors autres conditions/FX/frais. **Ce n'est pas un seuil de commande validé ni une prévision**.
7. [D] Qualité giclée, supports, protection, sites, délais, crédits d'échantillons et SAV : voir le récap initial. [Q] Pas de devis US complet par SKU/ZIP/service validé, ni de test physique.

### Lumaprints

1. [V] Prix de fabrication **affichés publiquement** (USD), sans validation d'un devis complet : Fine Art Paper Archival Matte 12x16 in **$5.92** ; Framed Fine Art Paper 12x16 in **$27.04** (table du profil 0.875 x 0.875 in, colonne « No Mat » ; vitrage/options exactes à vérifier au checkout) ; Stretched Canvas 16x20 in, épaisseur 1.5 in **$30.73**. Excluent shipping, frais éventuels, taxes, remakes, coût artistique et vente. Sources : https://www.lumaprints.com/fine-art-paper-prints/ ; https://www.lumaprints.com/framed-fine-art-paper/ ; https://www.lumaprints.com/pricing/ . **Ces produits ne sont pas des variantes Shopify validées**.
2. [V] Paper « Premium Archival Smooth Matte » : 230 gsm, sans acide (page fabricant). https://www.lumaprints.com/fine-art-paper-prints/
3. [V] Shopify connecté et API ne peuvent pas soumettre des commandes sous **le même magasin connecté** : l'API accepte seulement un **Standard Store**. Le sandbox Lumaprints **ne synchronise pas les boutiques Shopify**, ne simule pas progression logistique ni webhooks d'expédition. Source : https://api-docs.lumaprints.com/doc-2394350 ; https://api-docs.lumaprints.com/doc-2508423
4. [V] Son API **ne possède pas de draft ni de hold**, et une commande soumise ne peut pas être éditée via API ; mettre en attente **dans NekoWoof avant POST /orders**, ne jamais compter sur annulation ultérieure. `externalId` unique par store empêche certains doublons. Source : https://api-docs.lumaprints.com/doc-2508423
5. [V] L'API reçoit **une URL JPG/PNG**, pas un upload ; liens pré-signés autorisés, durée accessible au minimum **30 minutes** après soumission, URL <= 1024 caractères. Caching par URL : toute révision doit avoir une nouvelle URL. Format JPG/PNG <= 100 MB, Adobe RGB recommandé pour l'impression. Source : https://api-docs.lumaprints.com/doc-2508423 . [Q] Confirmer conservation, sécurité des photos et versionnement compatibles avec nos exigences.
6. [V] Webhook API : **expédition uniquement**, pas de notification de production/erreur ; événement envoyé une fois, sans retry. Recommandation fournisseur : interrogation `GET /shipments/{orderNumber}` toutes les 30 min en secours. Source : https://api-docs.lumaprints.com/doc-2508423
7. [V] Prix shipping via `POST /api/v1/pricing/shipping`, configuration de commande + adresse réelle ; API pas de tableau fixe complet. https://api-docs.lumaprints.com/api-10598366 . [Q] Pas de tarif de transit end-to-end garanti, pas de prix complet par destination.
8. [V] FAQ officielle : expédition white label, sans facture ni marketing Lumaprints, mais l'adresse de retour reste celle du site de production ; papier >8x10 in expédié par défaut en tube triangulaire, envoi à plat optionnel et possiblement payant. https://www.lumaprints.com/faq/
9. [V] Documentation d'intégration préconise « Manual Order Submission » sur commandes personnalisées. **À tester pour commandes mixtes et Originals**. https://www.lumaprints.com/blog/webinar-multi-product-ordering-and-editing/
10. [V] Documentation sandbox interdit explicitement les commandes de test techniques en production : elles peuvent conduire à la révocation d'accès API. Une commande d'échantillon physique payée et approuvée est une vraie commande, pas un test technique. https://api-docs.lumaprints.com/doc-2394350 et https://api-docs.lumaprints.com/doc-2508423
11. [D] Deux ateliers US, matériaux canvas, crédits $50, SAV 14 jours : dossier initial, non vérifiés par essais indépendants.

### Candidats de réserve (pas écartés)

- [V] Printful : personnalisation Shopify importée en brouillons, validation manuelle avant fabrication selon sa documentation. https://help.printful.com/hc/en-us/articles/50264216563345-How-does-Printful-s-personalization-feature-for-Shopify-work
- [V] Printify : réglage « Manual » empêche le départ automatique dans le flux standard ; tester exceptions produit / modes express. https://help.printify.com/hc/en-us/articles/4483625253265-How-do-I-set-up-store-details-and-order-approval-settings
- [V] Gelato : flux Shopify avec approbation manuelle documenté. https://support.gelato.com/en/articles/8996403-how-can-i-order-customized-designs-through-shopify
- [V] FinerWorks : drop shipping, branding et possibilités Shopify/API annoncées sur son site ; pas de test ni de cotation comparable. https://finerworks.com/dropship.aspx
- [D] Échanges Printify Enterprise et Gelato Platinum : dossier initial. Éviter les offres volume avant volume réel.

## 3. Benchmark provisoire sans prétendre comparer des supports identiques

| Test | Description cible [P] | Lumaprints affiché [V] | Prodigi [Q] | Contrainte |
|---|---|---:|---|---|
| P1 | Papier mat archival, 12x16 in, sans cadre | $5.92 (230 gsm) | SKU + devis inconnus | Prodigi Enhanced Matte = support potentiellement différent (200 gsm déclaré) ; comparer aussi rendu |
| F1 | Papier mat encadré 12x16 in, cadre rectiligne noir, sans passe-partout, acrylique | $27.04 **prix de table 0.875 in/no mat**, options finales à confirmer | SKU + devis inconnus | Même largeur de profil, vitrage, finition et qualité avant comparaison |
| C1 | Canvas tendu 16x20 in, épaisseur proche 1.5 in, wrap à spécifier | $30.73 (1.5 in) | SKU + devis inconnus | Prodigi 38 mm ≈ 1.5 in, mais encres, textile et bords peuvent différer |

Aucun cadre doré, moulure décorative, vitrage haut de gamme, photomontage ni fini non approuvé ne doit apparaître sur la boutique. La présence de variantes *gold* dans certains catalogues publics ne vaut **aucune décision d'offre**.

## 4. Calcul commercial à compléter pour chaque variante / adresse US

`Contribution avant publicité = prix vente encaissé hors taxes collectées - coût production - shipping réel fournisseur - branding - remises/promo assumées - frais paiement - coût de création/QC/proof - provision SAV/remakes - autres coûts variables`.

`Contribution après acquisition = contribution avant publicité - CAC de la commande`.

Ne pas appeler cette contribution « bénéfice net » : abonnements, frais fixes, taxes, chargebacks et gestion des retours demeurent distincts. En cas de « livraison gratuite », déduire le transport fournisseur même si le checkout n'affiche aucun frais. Pour les commandes mixtes, sommer les colis **par fournisseur** et **par type**. Calculer au moins trois ZIP tests : 10001 (NY), 75201 (TX), 90001 (CA), sans les utiliser comme promesse de service.

[P] Score futur sur données : qualité échantillons 30 %, contribution complète 25 %, sécurité commandes Custom 20 %, fiabilité production/livraison 15 %, SAV/support 10 %. Score inconnu tant que les données manquent. Conditions disqualifiantes : départ Custom sans approbation, erreurs de fichier, incohérence SKU/matériau, coût non traçable, promesses non tenables.

## 5. Questions prêtes à être envoyées — **AUCUNE COMMUNICATION ENVOYÉE**

### Prodigi, interlocuteur historique Etleva Luzha

1. Fournir SKU US exact, lien de fiche, finitions/ICC/marges de coupe, poids/packaging et devis production + shipping Standard/tracked pour P1/F1/C1 vers ZIP 10001/75201/90001, en détaillant taxes et multi-colis.
2. Confirmer si la « pause indéfinie » fonctionne au niveau des seules variantes Custom quand Originals partent automatiquement, y compris commandes mixtes ; capture/vidéo du paramétrage et cycle de validation Shopify.
3. Confirmer support **API v5** et brouillons avec Shopify : compatibilité app/API, règles anti-double soumission, quotas, webhooks, comportement d'une épreuve modifiée et API sandbox.
4. Décrire composition exacte (cadre bois, acrylique, papier, bords), différences par atelier US, tolérances dimensionnelles et photos authentiques réutilisables. Confirmer options réellement disponibles sur chaque SKU, sans présumer cadre doré.
5. Donner conditions écrites d'échantillon -50 %, site d'impression US, shipping, défaut/retour, prise en charge casse et pic saisonnier ; branding par site/SKU, transparence si colis séparés.
6. Clarifier la contradiction « création produits depuis Prodigi » déclarée versus FAQ actuelle « Shopify listing d'abord ».

### Lumaprints, interlocuteur historique Ivan Mendez

1. Produire devis détaillés P1/F1/C1 (incluant vitrage, papier de cadre, options, shipping Standard/tracked et emballage) vers ZIP 10001/75201/90001, et références/identifiants exacts des options.
2. Confirmer si « Manual Order Submission » Shopify est paramétrable **par produit/ligne** (Custom vs Originals) et quelle règle s'applique aux commandes mixtes ; comment remplacer le fichier sans production accidentelle.
3. Confirmer frontière Connected Store / Standard Store / API, gestion synchronisée Shopify, anti-doublons, retour tracking ; impossibilité de tester l'app en sandbox et protocole sûr d'une vraie commande d'échantillon seulement après approbation.
4. Recommander politique de liens pré-signés et délai de téléchargement des masters ; gestion de révisions, confidentialité, présence d'une prévisualisation réelle de placement; règles image wrap/mirror.
5. Confirmer remboursement/reprint 14 jours, recours perdu, coût/condition de réexpédition, gestion PO box, paquet neutre et crédit initial $50 (éligibilité, frais shipping, date expiration).
6. Communiquer samples physiques ou photos réelles des cadres et canvas, dimensions hors tout, rendu standard et option envoi à plat, provenance des deux sites US pour nos SKUs.

## 6. Actions, responsables et barrières de validation

| Phase | Prochaine action | Responsable | Autorisation / état |
|---|---|---|---|
| 1 | Préparer demandes consolidées et référence P1/F1/C1 | Pôle fournisseurs | Préparé, **non envoyé** |
| 2 | Obtenir prix complets et shipping SKU/ZIP | Fournisseurs après autorisation de contact | [Q] |
| 3 | Calibrer tableau de coûts et marges par variante | Pôle fournisseurs | [Q] attend devis et prix retail |
| 4 | Sélectionner packs échantillons comparables, même visuel et US | Pôle fournisseurs | [P], **aucune commande sans autorisation** |
| 5 | Faire QC papier/canvas/cadre/emballage/transport et couleurs | Évaluateur désigné | [Q], matériel non reçu |
| 6 | Exécuter test sandbox et revue de sécurité Order Hold | Développeur dans sa mission séparée | Spécifications ici ; **aucune modification technique ici** |
| 7 | Émettre catalogue SKU validés et conditions clients | Pôle fournisseurs + direction | [Q], après tests |
| 8 | Sélection définitive et budget | Direction NekoWoof | Pas encore décidé |

**Ne pas confondre** [V] documentation publique, [D] déclaration d'un commercial, test réel, [P] scénario interne et [DEC] approbation propriétaire.

## 7. Documents de coordination

- [Synthèse historique](./SUPPLIER-RECAP.md)
- [Données et barrières de validation pour Atelier / développeur](./APPROVAL-GATE.md)
- Date de consultation des pages officielles : **27 novembre 2026**.
