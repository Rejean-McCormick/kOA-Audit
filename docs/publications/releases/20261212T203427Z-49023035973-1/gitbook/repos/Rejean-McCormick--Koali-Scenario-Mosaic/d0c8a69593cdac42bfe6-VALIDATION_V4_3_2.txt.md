<!-- Frozen source: https://github.com/Rejean-McCormick/Koali-Scenario-Mosaic/blob/c5842426ca762ae3faae40d9efbcc92a8ba83888/docs/VALIDATION_V4_3_2.txt | commit: c5842426ca762ae3faae40d9efbcc92a8ba83888 | SHA-256: df0f74ecec6728f8b76b8c3b6dfde7e80d74ef97f9c8c8eeaf1a68f1ec388936 -->


> koali-scenario-mosaic@4.3.2 validate
> npm run validate:mosaic && npm run validate:territory-labels && npm run validate:repo && npm run validate:images && npm run validate:copy && npm run validate:i18n && npm run validate:name


> koali-scenario-mosaic@4.3.2 validate:mosaic
> node scripts/validate-mosaic.mjs

✓ 120 assignments
✓ 150 slots / 30 reserved
✓ exact 20 × 6 regular honeycomb panorama
✓ 8 contiguous 5 × 3 category territories
✓ panoramic viewBox ratio 3.57:1

> koali-scenario-mosaic@4.3.2 validate:territory-labels
> node scripts/validate-territory-labels.mjs

✓ 8 versioned territory anchors
✓ EN/FR territory map labels
✓ GSAP/SplitText magnetic progressive enhancement
✓ fine-pointer, reduced-motion, observer, and sleep/wake contracts

> koali-scenario-mosaic@4.3.2 validate:repo
> python scripts/validate-repo.py

120 shared scenarios; 240 localized documents; 20 × 6 panoramic honeycomb; bilingual EN/FR routes

> koali-scenario-mosaic@4.3.2 validate:images
> python scripts/validate-images.py

Scenario PNGs available: 31 / 120; SVG fallback: 89
Bilingual scenario image validation passed.

> koali-scenario-mosaic@4.3.2 validate:copy
> python scripts/validate-copy.py

Preview-copy validation: 240 localized scenario documents checked (120 EN + 120 FR)
Bilingual scenario preview-copy validation passed.

> koali-scenario-mosaic@4.3.2 validate:i18n
> python scripts/validate-i18n.py

Bilingual contract: 120 shared identities + 120 EN + 120 FR editorial documents
Bilingual routing, content separation, language switch, and offline previews validated.

> koali-scenario-mosaic@4.3.2 validate:name
> node scripts/validate-name.mjs

✓ canonical brand: Koali
✓ positioning: Koali, the Sociotechnical Operating System
✓ bilingual interface names: Koali Scenario Mosaic / Mosaïque de scénarios Koali
✓ brand color: #1e6864

Offline local references checked: 2422
Broken local references: 0

Scenario-source integrity against supplied v4.3.1:
- 240 localized scenario files: exact match
- src/data/scenarios.json: exact match
- src/i18n/fr-tags.json: exact match

Fresh npm install / full Astro build was not completed in this generation environment because npm install timed out before node_modules was created.
