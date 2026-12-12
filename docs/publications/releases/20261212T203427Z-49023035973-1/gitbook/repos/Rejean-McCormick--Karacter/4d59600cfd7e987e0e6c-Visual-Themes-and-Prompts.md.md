<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/wiki/Visual-Themes-and-Prompts | commit: bf5dee0ff636f6c8cadaa9405c7aa1b24ff4f86c | SHA-256: be8560309bbee9b9332f3682d82dcdc5a23c900be011b90653891f6242faaf56 -->

# Visual Themes and Image Prompts

**A visual theme changes representation, not personality.** A King Klown character can be illustrated in an alien, mythological or hockey-inspired setting without losing its underlying identity, relationships, or story memory.

## Themes, styles and image modes

- **Universe**: library membership (King Klown or Blank Universe).
- **Visual theme**: reimagines a character's setting/species/visual treatment; Karacter ships preset themes and supports custom themes.
- **Style**: the requested artistic treatment (for example storybook, game, comic, fantasy or photographic).
- **Image mode**: the kind of image requested.

| Image mode | Intended output | Use it for |
|---|---|---|
| **Portrait** | One recognizable square character portrait | Identity and gallery thumbnails |
| **Expressions** | A sheet of four emotional expressions | Emotional range and acting reference |
| **Action** | A character in a particular narrative situation | Showing personality through choices and context |

Each character can retain separate images for each **theme + mode** combination.

## Generate an external image

1. In **Create**, choose the character, visual theme, image mode and style.
2. Write an expressive **visual signature** plus stable identity anchors (such as distinctive hair, jacket, colors or symbols).
3. Add **exclusions** for unwanted visual elements.
4. Adjust the character's polarities under **Understand** if needed.
5. Use **Regenerate** to produce a fresh prompt, then **Copy** or export it.
6. Paste the prompt into ChatGPT/DALL·E or another image generator.
7. Save the result as an image file and import it into Karacter.

Karacter itself **does not generate image pixels** or call an external image API. It cannot promise that independent generators will draw the same face perfectly across themes.

## What the prompt uses

The prompt engine combines identity and visual anchors with theme, style, selected personality cues, and (for an action scene) narrative context. It does not treat visual appearance as proof of a personality trait. A character's visual signature is a *design brief*, not a psychological diagnosis.

If you edit the prompt directly, your draft is preserved until you regenerate it. To apply newly changed axes to an edited prompt, use **Regenerate**.

## Batch prompts

The Create screen includes a batch-prompt export for multiple character prompts. Confirm the selected visual theme and check the generated text before sending it to an image provider. **Batch prompts** are text instructions, not generated artwork.

**Next:** [Portrait Gallery](Portrait-Gallery) · [Personality Polarities](Personality-Polarities)

## Référence propriétaire — snapshot du 7 décembre 2026

Prompt specification; generation and rights clearance are separate.

### Output scope

Karacter prepares **copyable text** for ChatGPT/DALL·E or another external image tool. The baseline v6 has no network generation API. All three modes request **one square image** (`1:1`, target 1024×1024 unless external service differs).

### Personality → visuals rules

- Favor observable behavior, posture, gaze direction and gesture in context, not stereotypes about appearance or protected traits.
- A high preference for reserve should not force downcast eyes or sadness; it may suggest a deliberate, measured social presentation **when relevant**.
- Many personality attributes, like loyalty or wisdom, do not have unique facial expressions: use narrative action or props only if grounded in story fields.
- Neutral 3/3 preferences should not be described as middling talent.
- If a priority visual cue contradicts the identity lock, identity lock wins; flag the conflict for author review.
- User-written 'negative prompts' (e.g. "not a circus clown") remain authoritative over automatic theme defaults.

Source du dépôt : `docs/visuals/02_PROMPT_SPEC.md` (extrait documentaire ; les résultats de test mentionnés sont ceux de la source, non réexécutés pour cette mise à jour).
