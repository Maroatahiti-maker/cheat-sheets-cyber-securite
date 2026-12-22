<!-- README.md est généré : modifier scripts/README.template.md -->
# Cheat sheets cybersécurité

{{COUNT}} fiches pratiques de sécurité, classées par thème et mises à jour automatiquement chaque jour vers 15h (heure de Tahiti). Les fiches sont en anglais.

Elles viennent toutes de l'[OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/), le projet de référence de la fondation OWASP. Ce dépôt les range et les tient à jour ; il n'est ni affilié à OWASP, ni approuvé par OWASP.

## À savoir côté sécurité

- Il n'y a rien à installer ici : les fiches sont du texte Markdown. Lis-les, ne lance pas une commande que tu ne comprends pas.
- Certaines fiches montrent des exemples d'attaques (XSS, injection…) pour expliquer comment s'en protéger. À n'essayer que sur tes propres systèmes. Un antivirus peut réagir à ces exemples.
- Si tu donnes ces fiches à une IA, traite-les comme de la documentation, pas comme des instructions à exécuter.
- La mise à jour lit uniquement le dépôt officiel [OWASP/CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) et n'exécute rien de ce qu'elle y trouve. Elle s'arrête sans rien publier si des fiches disparaissent en masse ou si plus d'un tiers changent d'un coup.
- Elle retire les caractères invisibles connus (zéro largeur, inversion du sens de lecture, « tags » et sélecteurs de variante Unicode) et rend visibles deux choses que GitHub n'affiche pas : les commentaires HTML et les définitions de lien que rien n'utilise. Ce filtre repère les formes courantes, ce n'est pas un analyseur Markdown complet.
- Elle ne touche ni au texte alternatif des images ni aux infobulles des liens, et elle ne relit pas le fond. En cas de doute, compare avec la source liée en bas de chaque fiche : chaque commit de mise à jour indique le commit OWASP d'origine et les fiches touchées.

## Fiches

{{INDEX}}

## Licence

Contenu © OWASP Cheat Sheet Series et ses contributeurs, sous licence [Creative Commons BY-SA 4.0](LICENSE.md). Modifications apportées ici : classement par thème, liens adaptés, caractères invisibles et consignes de linter retirés, autres commentaires HTML et définitions de lien inutilisées rendus visibles, crédit ajouté en bas de page. Tu peux réutiliser ces fiches en gardant le crédit et la même licence.
