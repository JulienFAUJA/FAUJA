# Security and privacy

[Français](#signalement-confidentiel)

## Report a concern

If the repository offers **Security → Report a vulnerability**, you may use that private form. If the form is unavailable, request a private contact without disclosing any details.

Keep suspected vulnerabilities out of public issues, discussions and pull requests. Share the FAUJA build, Python version if relevant, platform, affected command, observed impact and a minimal example using invented data. Remove credentials, personal paths, photos, voice data and document contents before sending anything. No response deadline or support period has been established.

## Work with test data

- Use a copy of an image you have permission to edit. Save the PNG under a new name. A transparent background does not anonymize the person in the picture.
- A Python extension can run code with your account's permissions. Read its Python file, check the origin of its dependencies and decline any extension you cannot verify. A `module.toml` file describes an extension. It provides no isolation.
- Review scripts before running them. The command-line option `--safe-run` restricts the available instructions to simple text and arithmetic. It provides no operating system isolation or hard memory limit.
- `--simulate` inspects metadata and may read script dependencies. Its output can contain private paths. A predicted change is no guarantee of successful execution.

## Signalement confidentiel

Si le formulaire privé **Security → Report a vulnerability** est disponible, vous pouvez l’utiliser. À défaut, demandez un contact privé sans donner de détails techniques.

Indiquez les versions, la plateforme, la commande concernée, les conséquences observées et un exemple fictif minimal. Retirez les secrets, les chemins personnels, les photos, les enregistrements et le contenu des documents. Aucun délai de réponse ni aucune période de maintenance ne sont encore définis.

## Précautions

- Travaillez sur une copie d’une photo que vous avez le droit de modifier. Enregistrez le PNG sous un autre nom. Le détourage laisse la personne identifiable.
- Une extension Python peut agir avec les droits de votre compte. Lisez son code et vérifiez ses dépendances avant de l’utiliser. Le fichier `module.toml` décrit l’extension sans isoler son exécution.
- Examinez les scripts avant de les lancer. Le mode `--safe-run` limite les instructions au texte et aux calculs simples, sans isoler le processus ni garantir une limite de mémoire.
- La simulation peut lire des métadonnées et les dépendances du script. Son résultat peut contenir des chemins privés et ne garantit pas la réussite de l’opération.
