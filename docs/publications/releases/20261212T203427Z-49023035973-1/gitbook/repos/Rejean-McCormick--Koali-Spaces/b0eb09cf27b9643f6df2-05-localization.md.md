<!-- Frozen source: https://github.com/Rejean-McCormick/Koali-Spaces/blob/cec86b30f94822dfb84544b4bd1fc83191608fcd/docs/05-design-system/05-localization.md | commit: cec86b30f94822dfb84544b4bd1fc83191608fcd | SHA-256: 5bd846a601ae8c62b27b983df277a132f0da7be85fa8c85881618b921ece93c3 -->

# Localisation

**Classe : Normatif**

Locales locales initiales : `fr-CA` et `en`.

Priorité de résolution recommandée :

```text
label_key -> bundle locale module/Koali -> fallback default label
```

Les IDs restent non localisés. Les routes ne sont pas renommées par traduction.

Le code actuel possède déjà des bundles sous `public/localization/` mais ne résout pas encore systématiquement `label_key`; cette intégration est une priorité de développement.
