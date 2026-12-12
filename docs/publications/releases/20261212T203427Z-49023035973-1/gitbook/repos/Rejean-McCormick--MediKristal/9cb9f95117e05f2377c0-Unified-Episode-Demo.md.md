<!-- Frozen source: https://github.com/Rejean-McCormick/MediKristal/wiki/Unified-Episode-Demo | commit: ce7bf859c2d59e5b7b4302e741120a305d415d60 | SHA-256: fa1b3bb269a1568937ce85d2b94c0423266f527c5e9160935f63c7eaa9faef6e -->

# Run the unified episode demonstration

Open **Nouveau recueil**, select a reason and choose **Préparer le résumé**. Use several reasons if you want to exercise the multi-selection interface. The reasons you select are recorded as reported information. The demonstration asks separately for its fictitious signs.

1. Select **Démarrer le parcours fictif**. Follow the questions on screen. For the standard two-exam fixture, answer **Non**, **Oui**, then **Non**.
2. Select **Autoriser le test rapide**. MediKristal records the demand. The worker receives it through the local queue and the Orgo double acknowledges it.
3. Select **Marquer la tâche simulée terminée**. The next state still shows a result pending.
4. Open **Laboratoire simulé**, submit **Positif**, and authorize **l’examen de confirmation** when it is presented. Complete the new simulated task and submit its **Positif** result.
5. Choose **Signer et clôturer**. You can then open **Corriger le résultat** on the confirmation, choose **Négatif**, and transmit the correction. The prior decision becomes a decision to review. Its history remains available.
6. Choose **Revenir au dossier d’épisode privé**. The requested revisions, answers, results and decisions belong to the episode created at the start. The export is a private MediKristal JSON projection.

## Useful alternate paths

- **Je ne sais toujours pas** at intake saves an unspecified reason. Missing responses are retained as such.
- **Je ne sais pas** in the fictitious questionnaire opens a review state when the answer is required for the next step.
- A task in the queue remains unacknowledged until the worker records the receipt. Reloading the episode reads the durable state.
- A corrected result is a new version. Replaying the same accepted version with the same content does not add a duplicate result.

[Windows setup](Release-2.2-and-Windows) · [Task and result integration](Orgo-and-Result-Return) · [Private care episode](Private-Care-Episode)
