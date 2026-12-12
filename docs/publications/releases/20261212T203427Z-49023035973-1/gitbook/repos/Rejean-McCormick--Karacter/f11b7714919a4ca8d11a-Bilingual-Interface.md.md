<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/wiki/Bilingual-Interface | commit: bf5dee0ff636f6c8cadaa9405c7aa1b24ff4f86c | SHA-256: 15bb41dbc9c80220f996a969eff7d4dfa23281f2aa64a6611a72b40eaada98e3 -->

# Bilingual Interface — English / Français

Karacter 7.4 provides an interface switch between **English (EN)** and **French (FR)**. Use the button in the top bar.

## What changes

- Primary navigation: Create, Understand, Simulate, Story and Gallery.
- Supported interface labels, help text and action controls.
- Generated simulation explanations where localization is implemented.
- Save-state indicators such as **Saved locally / Enregistré localement**.

## What does not change

- **User-authored text**: names, biographies, custom scenarios and narrative notes remain in the language you wrote them.
- Character IDs, linked polarity scores, stored artwork and canonical events.
- Data-format keys and backup structure.

The locale preference is stored with the workspace, subject to local persistence. The current application makes no translation-service call.

## Example

A character named **King Klown** retains the same profile under EN and FR. Switching the UI is not the same thing as translating all of its narrative prose.

## If parts remain untranslated

Some source-pack descriptions, custom templates, older authored text or technical error messages may still appear in their original language. This does not mean the character was changed. You may edit personal text manually if you want bilingual copies.

For localization architecture and future contributions, see [Technical Reference](Technical-Reference) and [Contributing and Development](Contributing-and-Development).

**Next:** [Getting Started](Getting-Started) · [Troubleshooting](Troubleshooting)

## Référence propriétaire — snapshot du 7 décembre 2026

Design requirements, not an accessibility certification.

### Languages

Karacter supports **English (`en`) and French (`fr`)** for every application-owned string: navigation, menus, controls, hints, dialogs, errors, comparison captions, example prompts and export UI.

- Locale preference persists across sessions when storage is available.
- Default locale: browser language if `fr` or `en`, otherwise English (proposed; review decision register).
- User-authored strings **never auto-translate**: character names, lore, custom pole labels, custom scenes, relationships and prompt edits remain exact.
- Built-in reference datasets use stable IDs and optional localized labels.
- Schema keys/IDs are English and stable, independent of interface locale.
- A locale change must not reset active character, tab, slider, scenario, stakes, theme or unsaved text.

### Implementation

Use key-based messages like `polarities.preferenceNote` with interpolation and plural rules where needed. Do not scrape/replace rendered DOM strings after the fact. Translate accessible names, validation messages, toast notifications and tooltips as first-class keys. Missing keys must be caught by tests and fallback visibly to English rather than broken placeholders.

Source du dépôt : `docs/technical/04_I18N_ACCESSIBILITY.md` (extrait documentaire ; les résultats de test mentionnés sont ceux de la source, non réexécutés pour cette mise à jour).
