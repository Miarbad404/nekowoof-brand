> **Note 2026-11-28 (Claude):** the 6-step Atelier configurator named here was abandoned on 2026-11-27 (replacement PENDING, see [00-management/DECISIONS.md](../00-management/DECISIONS.md)). The supplier data fields and the approval gate described below still apply to any Custom Creations ordering method.

# NEKOWOOF — Contrat de données fournisseurs à transmettre au développement (Mission A)

**Statut** : préparation commerciale, **non validé pour mise en production** — 27 novembre 2026. Ce fichier ne demande aucune modification immédiate du code, thème Studio ou architecture. Branche autorisée pour ce document : `docs/suppliers` seulement.

## 1. Données maître des variantes — registre vide jusqu'à validation

Chaque variante commercialisable doit porter explicitement :
- `internal_variant_id`, `shopify_product_id`, `shopify_variant_id`, `collection` (Custom/Originals), `physical_or_digital`, `approval_status`, `version_date`.
- `supplier`, `supplier_product_sku` ou `category/subcategory/options IDs`, `supplier_store_type`, `order_submission_channel` (app **ou** API), `origin_country`, `us_availability`.
- `medium`, `paper_brand`, `paper_gsm`, `canvas_gsm`, `width_in`, `height_in`, `ratio`, `frame_profile`, `frame_color`, `frame_material`, `glazing`, `mat_width`, `mat_color`, `canvas_depth`, `canvas_wrap`, `outer_dimensions`.
- `image_width_px_min`, `image_height_px_min`, `target_ppi`, `color_space`, `icc_profile`, `allowed_file_types`, `max_bytes`, `trim_bleed_wrap`, `orientation`, `proofing_method`.
- `manufacture_cost`, `currency`, `quote_date`, `shipping_cost_by_zone_and_service`, `branding_cost`, `payment_processing_cost`, `art_work_cost`, `damage_reserve`, `tax_treatment`, `retail_price_approved`, `contribution_margin`, `returns_and_claim_policy`.
- `production_business_days_range`, `shipping_transit_range`, `tracked`, `packaging_type`, `number_of_shipments_expected`, `product_photo_rights`, `sample_qc_pass`, `source_urls`.

**Toutes les valeurs non confirmées restent NULL / à valider** ; pas de valeurs par défaut commerciales inventées. Prix observés Lumaprints dans [QUALIFICATION-2026-11-27](./QUALIFICATION-2026-11-27.md) ne sont **pas** des prix de catalogue approuvés.

## 2. Barrière non négociable — Custom

1. Paiement client enregistré puis photo source privée, ID de commande et variante figés.
2. Production artistique interne et contrôles de dimensions/cadrage/PPI/couleur + version finale `art_version_id`.
3. Envoi au client d'une épreuve privée, associée à une version et au produit ; demande de révision si nécessaire.
4. **Autorisation explicite du client sur l'épreuve exacte** : conserver `customer_approval_id`, `approved_art_version_id`, `approved_at`, canal et trace. Ni paiement ni simple upload photo ne valent approbation.
5. Un **seul** mécanisme de libération de production par ligne après contrôle d'égalité : produit/SKU, fichier print, version approuvée, destination, statut paiement, consentement. Bloquer toute réentrance/concurrence (idempotence).
6. Puis seulement soumettre au fournisseur ; journaliser `supplier_order_id`, `submission_id`, version du fichier, montant et réponse. En cas d'erreur, état manuel, **aucun retry non idempotent**.
7. Tracking et notifications de chaque colis séparément ; SAV propre à NekoWoof, sans promettre plus que les conditions client validées.

Cas à tester : client ne répond jamais, révise après approbation, demande annulation, fichier expiré, mauvais ratio, variante remplacée, carte refusée, commande mixte Custom+Originals, retraitement webhook, double clic, retour de statut contradictoire et support sans tracking.

## 3. Par fournisseur : chemin de soumission à évaluer, PAS paramétrage autorisé

### Prodigi
- Documentation Shopify : pause indéfinie possible, configurable dans le dashboard ; l'application dispose de fonction de personnalisation ; validation commande via manuel après assets. https://www.prodigi.com/faq/shopify/ ; https://support.prodigi.com/hc/en-us/articles/13157931074076-Can-I-pause-orders
- API **v5** : draft-first, modifications avant publication, sandbox et observabilité améliorées. https://www.prodigi.com/blog/behind-prodigi-api-v5/ ; https://www.prodigi.com/print-api/docs/
- **Question ouverte** : app Shopify vs API v5, synchronisation unique, scope hold Custom seulement, commandes mixtes et tracking sans « automatically fulfil orders » Shopify. Ne pas paramétrer une app tant que l'approche n'est pas approuvée.

### Lumaprints
- Connected Store Shopify et Standard Store API **exclusifs pour la création de commandes au sein d'un même store**. Sandbox **API seulement**, sans simulation Shopify. https://api-docs.lumaprints.com/doc-2394350
- API : **pas de draft/hold/cancel/edit par API** après soumission. Attendre approbation chez NekoWoof, puis envoyer **une seule fois**. `externalId` est unique **par store**. https://api-docs.lumaprints.com/doc-2508423
- API : URL privée pré-signée acceptée, accessible >=30 minutes après submit, longueur totale <=1024 caractères, nouvelle URL pour chaque version (cache par URL) ; JPG/PNG <=100 MB ; Adobe RGB recommandé. **Jamais de masters ou photos client dans Shopify Files public ni dans Git.** https://api-docs.lumaprints.com/doc-2508423
- Tracking : webhook seulement pour shipments, **sans retry** ; organiser polling en secours. Sandbox ne déclenche pas de webhook shipping et ne simule pas progression. https://api-docs.lumaprints.com/doc-2508423
- Configuration Shopify « Manual Order Submission » documentée mais **règle commandes mixtes non encore testée**. https://www.lumaprints.com/blog/webinar-multi-product-ordering-and-editing/
- ATTENTION : interdiction du fournisseur d'envoyer des **commandes techniques de test** dans l'environnement production API (risque révocation accès). Commande d'échantillon physique véritable uniquement avec autorisation distincte.

## 4. Exigences communes

- **Ne jamais** libérer en production parce que la commande Shopify est « payée », ou parce qu'un mockup a été généré.
- File store : master interne inaccessible publiquement ; si fournisseur exige URL fetchable, URL pré-signée temporaire à accès non authentifié, seulement à la bonne étape, durée conforme fournisseur, fichier versionné immuable, logs sans secrets ni photo.
- Checker dimensions réelles + fonds perdus/canvas image wrap ; le nombre de pixels pour impression est la taille physique finale en pouces x PPI (ex : 12x16 in à 300 PPI = 3600x4800 px ; canvas 16x20 in à 200 PPI = 3200x4000 px hors wrap). Le PPI du fichier ne suffit pas ; pas de promesse sur upscale.
- Multi-colis / multi-fournisseur : prendre en compte shipping réel et la pluralité de tracking ; gérer remboursements/reprints par ligne.
- Digital-only : aucun ordre fournisseur ; Originals physique peut être automatisé **après tests et décision**.
- Aucune taille, finition, couleur, papier ou SKU provisoire visible en boutique ; **aucune option cadre doré proposée sans références, photos, échantillon, vérification et validation**.
- Le développeur reçoit seulement les variantes marquées **APPROVED_FOR_CATALOG** et les règles d'approbation ; toutes les autres restent sur backlog. Si tests de logiciel : boutique de développement uniquement, pas de commande fournisseur réelle.

## 5. Jeux d'essai (sans production)

| ID | Test | Résultat exigé |
|---|---|---|
| T01 | Custom payé sans approbation | Aucun ordre envoyé |
| T02 | Custom approbation V2 après V1 rejetée | V2 seule imprimable et référencée |
| T03 | Double événement et double clic | 1 seule soumission |
| T04 | Commande mixte Custom/Originals | Aucune fuite du Custom ; règles par ligne démontrées |
| T05 | PNG/JPG ratio non conforme ou résolution insuffisante | Rejet avant fournisseur |
| T06 | Presigned URL expirée / mise à jour fichier | Blocage ou nouvelle URL Vn sans réutiliser version en cache |
| T07 | Shipping multiparcels et webhook perdu | Tracking récupéré et rattaché par colis |
| T08 | Fournisseur refuse/carte échoue | Exception manuelle sans fabrication parasite |
| T09 | Digital-only | Aucun appel à fournisseur |
| T10 | Refus approbation / annulation | Aucun envoi, remboursement selon politique NekoWoof validée |

Ce cahier est une spécification commerciale à communiquer dans la conversation développeur, pas une commande de développement ni une sélection finale.
