# FAUJA · Référence du langage

## À taper dans FAUJA

```fauja
CHERCHER:
    .DESTINATION: "."
    .CRITERES:
        .CONDITION:
            .CHAMPS:
                .TAILLE:
                    .SUPERIEUR_A: 3
```

Ce script cherche dans le dossier de travail et retient les fichiers de plus de 3 octets. Dans l’IDE, remplacez le point par le chemin absolu de votre dossier de test. Indentez chaque niveau de quatre espaces. Un booléen s'écrit VRAI ou FAUX.

La variante suivante sélectionne un fichier dont le nom sans extension contient large, et dont la taille dépasse 3 octets.

```fauja
CHERCHER:
    .DESTINATION: "."
    .CRITERES:
        .TOUTES:
            .CONDITION:
                .CHAMPS:
                    .TAILLE:
                        .SUPERIEUR_A: 3
            .CONDITION:
                .CHAMPS:
                    .NOM_FICHIER:
                        .CONTIENT: "large"
```

## Combiner les critères

Dans un filtre, utilisez `ET`, `OU`, `XOR` (exactement une condition) et `SANS` ou `DIFFERENT_DE`. Les parenthèses permettent de changer la priorité. Les paramètres d’action restent littéraux.

Exemple FAUJA avec `.TAILLE: >= 100 ET < 500` et `.EXTENSION: JPG OU PNG` dans le bloc `.FICHIER`. La taille se mesure en octets. L’égalité utilise simplement `:` dans FAUJA et `=` dans Modux.

Dans Modux et Modux 3D, essayez `CHERCHER FICHIER TAILLE>=100 ET <500 EXTENSION=JPG OU PNG`. Pour une date, `DATE_CREATION=APRES 2026-01-01` exclut le 1er janvier entier. `PLUS_RECENT` signifie `APRES` et `PLUS_ANCIEN` signifie `AVANT`. Les dates acceptent AAAA-MM-JJ, JJ/MM/AAAA ou une heure locale comme 2026-01-01T14:30.

## À taper dans Modux (autre syntaxe)

`CHERCHER FICHIER.EXT="txt" DESTINATION="."`

Cet autre exemple cherche les fichiers .txt. En Modux, saisissez la commande sur une seule ligne et affectez les valeurs avec = ; gardez les guillemets autour des textes et chemins.

Généré par `fauja --reference FR`. Les exemples sont indépendants. Utilisez un dossier de test.

Chaque fiche donne la syntaxe du verbe sous forme d'une arborescence indentée. Les lignes montrent les attributs possibles, dont certains sont des variantes exclusives ; choisissez les champs indiqués pour le mode voulu. Le mot valeur représente la donnée à saisir selon le type. Les exemples complets sont indiqués séparément.

`[]` marque un champ répétable et `…` un groupe récursif. Les chemins imbriqués suivent les blocs indentés.

`*` indique un champ obligatoire du catalogue. Les autres contraintes dépendent du mode. Les alias restent utilisables. Les effets et permissions déclarés peuvent être incomplets.

Pour les groupes de conditions récursifs, les enfants reprennent les mêmes formes. Les champs ou opérateurs refusés dans le contexte sont indiqués dans les fiches.

Les commandes courtes commencent par `fauja ` dans la palette. Modux accepte aussi la forme sans préfixe. RETURN est réservé aux scripts. Android limite DISPLAY au texte. Les actions SoftHUB requièrent un fournisseur.

Un paramètre inconnu ou un type incompatible interrompt la validation. Les fichiers sources doivent exister. Simulez les écritures avec `--simulate` avant de les lancer.

Couverture : 121 verbes ; 2567 chemins d’attribut ; 2567 descriptions renseignées.

## AMELIORER_VOIX · experimental

Comparer des extraits de voix.

Script · Commande courte et Modux → `STRING`

Graphies · `AMELIORER_VOIX`

### Syntaxe de script

```fauja
AMELIORER_VOIX:
    .VOIX: valeur  # obligatoire
    .EXTRAITS: valeur  # obligatoire
    .NOM_VOIX: valeur  # obligatoire
    .ORIGINAL: valeur
    .ESSAIS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.VOIX`* — Syntaxe · `.VOIX: valeur` (retrait de 4 espaces) — texte entre guillemets — AMELIORER_VOIX — Voix de départ.
- `.EXTRAITS`* — Syntaxe · `.EXTRAITS: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — AMELIORER_VOIX — Audio candidat.
- `.NOM_VOIX`* — Syntaxe · `.NOM_VOIX: valeur` (retrait de 4 espaces) — texte entre guillemets — AMELIORER_VOIX — Nouveau nom si un candidat est meilleur.
- `.ORIGINAL` — Syntaxe · `.ORIGINAL: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — AMELIORER_VOIX — Référence MP3 ou WAV si elle n’est pas liée.
- `.ESSAIS` — Syntaxe · `.ESSAIS: valeur` (retrait de 4 espaces) — entier — AMELIORER_VOIX — Nombre positif d’essais.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — AMELIORER_VOIX — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AMELIORER_VOIX > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AMELIORER_VOIX > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Publier sous un nouveau nom une voix mieux classée

JSON · `string`

## AMELIORER_VOIX_AUTO · experimental

Comparer les audios d’un dossier.

Script · Commande courte et Modux → `STRING`

Graphies · `AMELIORER_VOIX_AUTO`

### Syntaxe de script

```fauja
AMELIORER_VOIX_AUTO:
    .VOIX: valeur  # obligatoire
    .DOSSIER: valeur  # obligatoire
    .NOM_VOIX: valeur  # obligatoire
    .ORIGINAL: valeur
    .ESSAIS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.VOIX`* — Syntaxe · `.VOIX: valeur` (retrait de 4 espaces) — texte entre guillemets — AMELIORER_VOIX_AUTO — Voix de départ.
- `.DOSSIER`* — Syntaxe · `.DOSSIER: valeur` (retrait de 4 espaces) — chemin d'un dossier entre guillemets — AMELIORER_VOIX_AUTO — Audio candidat.
- `.NOM_VOIX`* — Syntaxe · `.NOM_VOIX: valeur` (retrait de 4 espaces) — texte entre guillemets — AMELIORER_VOIX_AUTO — Nouveau nom si un candidat est meilleur.
- `.ORIGINAL` — Syntaxe · `.ORIGINAL: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — AMELIORER_VOIX_AUTO — Référence MP3 ou WAV si elle n’est pas liée.
- `.ESSAIS` — Syntaxe · `.ESSAIS: valeur` (retrait de 4 espaces) — entier — AMELIORER_VOIX_AUTO — Nombre positif d’essais.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — AMELIORER_VOIX_AUTO — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AMELIORER_VOIX_AUTO > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AMELIORER_VOIX_AUTO > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Publier sous un nouveau nom une voix mieux classée

JSON · `string`

## ARBITRAGE · experimental

Déclarer arbitrage pour les déductions FAUJA.

Script · Modux interactif · Android en mémoire → `ANY`

Graphies · `ARBITRAGE`

### Syntaxe de script

```fauja
ARBITRAGE:
    .NOM: valeur  # obligatoire
    .PROPRIETAIRE: valeur
    .DUREE_VALIDITE: valeur
    .CONTEXTE: valeur
    .VERSION_REGLE: valeur
    .VERSION_LOGICIEL: valeur
    .MOTEUR: valeur  # répétable selon le parent
    .FOURNISSEUR: valeur  # répétable selon le parent
    .MODE: valeur  # répétable selon le parent
    .QUESTION: valeur  # répétable selon le parent
    .TRANSMETTRE: valeur  # répétable selon le parent
    .RESULTAT: valeur  # répétable selon le parent
    .DEFAUT: valeur  # répétable selon le parent
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — texte entre guillemets — ARBITRAGE — Nom de la règle ou de la décision.
- `.PROPRIETAIRE` — Syntaxe · `.PROPRIETAIRE: valeur` (retrait de 4 espaces) — texte entre guillemets — ARBITRAGE — Owner.
- `.DUREE_VALIDITE` — Syntaxe · `.DUREE_VALIDITE: valeur` (retrait de 4 espaces) — texte entre guillemets — ARBITRAGE — Lifetime.
- `.CONTEXTE` — Syntaxe · `.CONTEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — ARBITRAGE — Context.
- `.VERSION_REGLE` — Syntaxe · `.VERSION_REGLE: valeur` (retrait de 4 espaces) — texte entre guillemets — ARBITRAGE — Version rule.
- `.VERSION_LOGICIEL` — Syntaxe · `.VERSION_LOGICIEL: valeur` (retrait de 4 espaces) — texte entre guillemets — ARBITRAGE — Version software.
- `.MOTEUR`[] — Syntaxe · `.MOTEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ARBITRAGE — Moteur.
- `.FOURNISSEUR`[] — Syntaxe · `.FOURNISSEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ARBITRAGE — Fournisseur.
- `.MODE`[] — Syntaxe · `.MODE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ARBITRAGE — Mode.
- `.QUESTION`[] — Syntaxe · `.QUESTION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ARBITRAGE — Question.
- `.TRANSMETTRE`[] — Syntaxe · `.TRANSMETTRE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ARBITRAGE — Transmettre.
- `.RESULTAT`[] — Syntaxe · `.RESULTAT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ARBITRAGE — Resultat.
- `.DEFAUT`[] — Syntaxe · `.DEFAUT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ARBITRAGE — Defaut.

Effets · Enregistrer la définition selon sa durée de vie

## ASSOCIATION · experimental

Déclarer association pour les déductions FAUJA.

Script · Modux interactif · Android en mémoire → `ANY`

Graphies · `ASSOCIATION`

### Syntaxe de script

```fauja
ASSOCIATION:
    .NOM: valeur  # obligatoire
    .PROPRIETAIRE: valeur
    .DUREE_VALIDITE: valeur
    .CONTEXTE: valeur
    .VERSION_REGLE: valeur
    .VERSION_LOGICIEL: valeur
    .SOURCE: valeur  # répétable selon le parent
    .CRITERE: valeur  # répétable selon le parent
    .SI_AMBIGUITE: valeur  # répétable selon le parent
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — texte entre guillemets — ASSOCIATION — Nom de la règle ou de la décision.
- `.PROPRIETAIRE` — Syntaxe · `.PROPRIETAIRE: valeur` (retrait de 4 espaces) — texte entre guillemets — ASSOCIATION — Owner.
- `.DUREE_VALIDITE` — Syntaxe · `.DUREE_VALIDITE: valeur` (retrait de 4 espaces) — texte entre guillemets — ASSOCIATION — Lifetime.
- `.CONTEXTE` — Syntaxe · `.CONTEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — ASSOCIATION — Context.
- `.VERSION_REGLE` — Syntaxe · `.VERSION_REGLE: valeur` (retrait de 4 espaces) — texte entre guillemets — ASSOCIATION — Version rule.
- `.VERSION_LOGICIEL` — Syntaxe · `.VERSION_LOGICIEL: valeur` (retrait de 4 espaces) — texte entre guillemets — ASSOCIATION — Version software.
- `.SOURCE`[] — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ASSOCIATION — Source.
- `.CRITERE`[] — Syntaxe · `.CRITERE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ASSOCIATION — Critere.
- `.SI_AMBIGUITE`[] — Syntaxe · `.SI_AMBIGUITE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ASSOCIATION — Si ambiguite.

Effets · Enregistrer la définition selon sa durée de vie

## AUTOUR · experimental

Rechercher dans un rayon donné autour d’un point.

Script → `ANY`

Graphies · `AUTOUR`

### Syntaxe de script

```fauja
AUTOUR:
    .SOURCE: valeur
    .DE:
        .NOM: valeur
        .LATITUDE: valeur
        .LONGITUDE: valeur
    .RAYON: valeur
    .CARTE:
        .SOURCE: valeur
        .MODE: valeur
        .ALLER: valeur
        .VUE: valeur
        .ALTITUDE: valeur
        .ORIENTATION: valeur
        .REVENIR: valeur
        .COUCHES: valeur
        .AJOUTER:
            .NOM: valeur
            .MODELE: valeur
        .NOM: valeur
        .COUCHE: valeur
        .MODELE: valeur
        .HAUTEUR: valeur
        .COULEUR: valeur
        .MASQUER: valeur
        .AFFICHER: valeur
        .ISOLER: valeur
        .RETIRER: valeur
        .VIDER: valeur
        .OPACITE: valeur
        .CACHE: valeur
        .PRECACHER: valeur
        .RAYON: valeur
        .PERMANENT: valeur
        .SURVOLER: valeur
        .VITESSE: valeur
        .ACTUALISER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — AUTOUR — MapChecker · source.
- `.DE` — Syntaxe · `.DE:` (retrait de 4 espaces) — bloc indenté — AUTOUR — MapChecker · de.
- `.DE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .DE — MapChecker · nom.
- `.DE.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .DE — MapChecker · latitude.
- `.DE.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .DE — MapChecker · longitude.
- `.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — AUTOUR — MapChecker · rayon.
- `.CARTE` — Syntaxe · `.CARTE:` (retrait de 4 espaces) — bloc indenté — AUTOUR — MapChecker · carte.
- `.CARTE.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · source.
- `.CARTE.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · mode.
- `.CARTE.ALLER` — Syntaxe · `.ALLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · aller.
- `.CARTE.VUE` — Syntaxe · `.VUE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · vue.
- `.CARTE.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · altitude.
- `.CARTE.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · orientation.
- `.CARTE.REVENIR` — Syntaxe · `.REVENIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · revenir.
- `.CARTE.COUCHES` — Syntaxe · `.COUCHES: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · couches.
- `.CARTE.AJOUTER` — Syntaxe · `.AJOUTER:` (retrait de 8 espaces) — bloc indenté — AUTOUR > .CARTE — MapChecker · ajouter.
- `.CARTE.AJOUTER.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE > .AJOUTER — MapChecker · nom.
- `.CARTE.AJOUTER.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE > .AJOUTER — MapChecker · modele.
- `.CARTE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · nom.
- `.CARTE.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · couche.
- `.CARTE.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · modele.
- `.CARTE.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · hauteur.
- `.CARTE.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · couleur.
- `.CARTE.MASQUER` — Syntaxe · `.MASQUER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · masquer.
- `.CARTE.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · afficher.
- `.CARTE.ISOLER` — Syntaxe · `.ISOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · isoler.
- `.CARTE.RETIRER` — Syntaxe · `.RETIRER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · retirer.
- `.CARTE.VIDER` — Syntaxe · `.VIDER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · vider.
- `.CARTE.OPACITE` — Syntaxe · `.OPACITE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · opacite.
- `.CARTE.CACHE` — Syntaxe · `.CACHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · cache.
- `.CARTE.PRECACHER` — Syntaxe · `.PRECACHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · precacher.
- `.CARTE.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · rayon.
- `.CARTE.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · permanent.
- `.CARTE.SURVOLER` — Syntaxe · `.SURVOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · survoler.
- `.CARTE.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · vitesse.
- `.CARTE.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .CARTE — MapChecker · actualiser.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — AUTOUR — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AUTOUR > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## MOYENNER · stable

Moyenne de nombres.

Script · Commande courte et Modux → `NUMBER`

Graphies · `MOYENNER`, `MOYENNE`

### Syntaxe de script

```fauja
MOYENNER:
    .LISTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
MOYENNER:
    .LISTE: [1, 2, 3]
```

Modux — `MOYENNER LISTE=[1, 2, 3]`

Attributs

- `.LISTE`* — Syntaxe · `.LISTE: valeur` (retrait de 4 espaces) — ARRAY — MOYENNER — Liste de nombres.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — MOYENNER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MOYENNER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MOYENNER > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `number`

Pipeline · `— → number`

## CAPITALISER · stable

Mettre la première lettre en majuscule.

Script · Commande courte et Modux · Android → `STRING`

Graphies · `CAPITALISER`

### Syntaxe de script

```fauja
CAPITALISER:
    .TEXTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
CAPITALISER:
    .TEXTE: "Bonjour Ada"
```

Modux — `CAPITALISER TEXTE="Bonjour Ada"`

Attributs

- `.TEXTE`* — Syntaxe · `.TEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — CAPITALISER — Graphies : `.TEXTE_ATTR` — Texte à transformer.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — CAPITALISER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CAPITALISER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CAPITALISER > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `string`

Pipeline · `string → string`

## CARTE · experimental

Afficher une carte et gérer ses couches.

Script → `ANY`

Graphies · `CARTE`

### Syntaxe de script

```fauja
CARTE:
    .SOURCE: valeur
    .MODE: valeur
    .ALLER: valeur
    .VUE: valeur
    .ALTITUDE: valeur
    .ORIENTATION: valeur
    .REVENIR: valeur
    .COUCHES: valeur
    .AJOUTER:
        .NOM: valeur
        .MODELE: valeur
    .NOM: valeur
    .COUCHE: valeur
    .MODELE: valeur
    .HAUTEUR: valeur
    .COULEUR: valeur
    .MASQUER: valeur
    .AFFICHER: valeur
    .ISOLER: valeur
    .RETIRER: valeur
    .VIDER: valeur
    .OPACITE: valeur
    .CACHE: valeur
    .PRECACHER: valeur
    .RAYON: valeur
    .PERMANENT: valeur
    .SURVOLER: valeur
    .VITESSE: valeur
    .ACTUALISER: valeur
    .RETOURNER:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · source.
- `.MODE` — Syntaxe · `.MODE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · mode.
- `.ALLER` — Syntaxe · `.ALLER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · aller.
- `.VUE` — Syntaxe · `.VUE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · vue.
- `.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · altitude.
- `.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · orientation.
- `.REVENIR` — Syntaxe · `.REVENIR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — Graphies : `.RETOUR` — MapChecker · revenir.
- `.COUCHES` — Syntaxe · `.COUCHES: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · couches.
- `.AJOUTER` — Syntaxe · `.AJOUTER:` (retrait de 4 espaces) — bloc indenté — CARTE — MapChecker · ajouter.
- `.AJOUTER.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CARTE > .AJOUTER — MapChecker · nom.
- `.AJOUTER.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CARTE > .AJOUTER — MapChecker · modele.
- `.NOM` — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · nom.
- `.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · couche.
- `.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · modele.
- `.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · hauteur.
- `.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · couleur.
- `.MASQUER` — Syntaxe · `.MASQUER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · masquer.
- `.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · afficher.
- `.ISOLER` — Syntaxe · `.ISOLER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · isoler.
- `.RETIRER` — Syntaxe · `.RETIRER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · retirer.
- `.VIDER` — Syntaxe · `.VIDER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · vider.
- `.OPACITE` — Syntaxe · `.OPACITE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · opacite.
- `.CACHE` — Syntaxe · `.CACHE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · cache.
- `.PRECACHER` — Syntaxe · `.PRECACHER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · precacher.
- `.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · rayon.
- `.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · permanent.
- `.SURVOLER` — Syntaxe · `.SURVOLER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · survoler.
- `.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · vitesse.
- `.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CARTE — MapChecker · actualiser.
- `.RETOURNER` — Syntaxe · `.RETOURNER:` (retrait de 4 espaces) — bloc indenté — CARTE — Restitution du résultat.
- `.RETOURNER.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CARTE > .RETOURNER (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOURNER.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CARTE > .RETOURNER — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## CERTIFIER · experimental

Vérifier avec Lean si la règle SOURCE implique la règle TARGET.

Script → `STRING`

Graphies · `CERTIFIER`

### Syntaxe de script

```fauja
CERTIFIER:
    .CHEMIN_FICHIER: valeur  # obligatoire
    .SOURCE: valeur  # obligatoire
    .CIBLE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — CERTIFIER — Script FAUJA local.
- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — texte entre guillemets — CERTIFIER — Règle prémisse.
- `.CIBLE`* — Syntaxe · `.CIBLE: valeur` (retrait de 4 espaces) — texte entre guillemets — CERTIFIER — Règle conséquence.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — CERTIFIER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CERTIFIER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CERTIFIER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Vérifier avec Lean si la règle SOURCE implique la règle TARGET

## CHATGPT · experimental

Consulter ChatGPT avec le texte fourni.

Script · Commande courte et Modux → `STRING`

Graphies · `CHATGPT`

### Syntaxe de script

```fauja
CHATGPT:
    .TEXTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
    .MODE: valeur
```

Attributs

- `.TEXTE`* — Syntaxe · `.TEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — CHATGPT — Graphies : `.TEXTE_ATTR` — Texte à transformer.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — CHATGPT — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHATGPT > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHATGPT > .RETOUR — Nom à donner au résultat pour le réutiliser.
- `.MODE` — Syntaxe · `.MODE: valeur` (retrait de 4 espaces) — texte entre guillemets — CHATGPT (`SUIVI`) — Reprendre la dernière conversation de cette session.

Effets · Envoyer le texte à l’API OpenAI

Permissions · network.external

JSON · `string`

Pipeline · `string → string`

## CHOISIR · experimental

Sélectionner un résultat par son numéro.

Script → `ANY`

Graphies · `CHOISIR`

### Syntaxe de script

```fauja
CHOISIR:
    .SOURCE: valeur
    .NUMERO: valeur
    .CARTE:
        .SOURCE: valeur
        .MODE: valeur
        .ALLER: valeur
        .VUE: valeur
        .ALTITUDE: valeur
        .ORIENTATION: valeur
        .REVENIR: valeur
        .COUCHES: valeur
        .AJOUTER:
            .NOM: valeur
            .MODELE: valeur
        .NOM: valeur
        .COUCHE: valeur
        .MODELE: valeur
        .HAUTEUR: valeur
        .COULEUR: valeur
        .MASQUER: valeur
        .AFFICHER: valeur
        .ISOLER: valeur
        .RETIRER: valeur
        .VIDER: valeur
        .OPACITE: valeur
        .CACHE: valeur
        .PRECACHER: valeur
        .RAYON: valeur
        .PERMANENT: valeur
        .SURVOLER: valeur
        .VITESSE: valeur
        .ACTUALISER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CHOISIR — MapChecker · source.
- `.NUMERO` — Syntaxe · `.NUMERO: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CHOISIR — MapChecker · numero.
- `.CARTE` — Syntaxe · `.CARTE:` (retrait de 4 espaces) — bloc indenté — CHOISIR — MapChecker · carte.
- `.CARTE.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · source.
- `.CARTE.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · mode.
- `.CARTE.ALLER` — Syntaxe · `.ALLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · aller.
- `.CARTE.VUE` — Syntaxe · `.VUE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · vue.
- `.CARTE.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · altitude.
- `.CARTE.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · orientation.
- `.CARTE.REVENIR` — Syntaxe · `.REVENIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · revenir.
- `.CARTE.COUCHES` — Syntaxe · `.COUCHES: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · couches.
- `.CARTE.AJOUTER` — Syntaxe · `.AJOUTER:` (retrait de 8 espaces) — bloc indenté — CHOISIR > .CARTE — MapChecker · ajouter.
- `.CARTE.AJOUTER.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE > .AJOUTER — MapChecker · nom.
- `.CARTE.AJOUTER.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE > .AJOUTER — MapChecker · modele.
- `.CARTE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · nom.
- `.CARTE.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · couche.
- `.CARTE.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · modele.
- `.CARTE.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · hauteur.
- `.CARTE.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · couleur.
- `.CARTE.MASQUER` — Syntaxe · `.MASQUER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · masquer.
- `.CARTE.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · afficher.
- `.CARTE.ISOLER` — Syntaxe · `.ISOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · isoler.
- `.CARTE.RETIRER` — Syntaxe · `.RETIRER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · retirer.
- `.CARTE.VIDER` — Syntaxe · `.VIDER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · vider.
- `.CARTE.OPACITE` — Syntaxe · `.OPACITE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · opacite.
- `.CARTE.CACHE` — Syntaxe · `.CACHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · cache.
- `.CARTE.PRECACHER` — Syntaxe · `.PRECACHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · precacher.
- `.CARTE.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · rayon.
- `.CARTE.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · permanent.
- `.CARTE.SURVOLER` — Syntaxe · `.SURVOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · survoler.
- `.CARTE.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · vitesse.
- `.CARTE.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .CARTE — MapChecker · actualiser.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — CHOISIR — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHOISIR > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## CLONER · experimental

Créer une voix à partir d’un échantillon WAV.

Script · Commande courte et Modux → `STRING`

Graphies · `CLONER`

### Syntaxe de script

```fauja
CLONER:
    .ECHANTILLON: valeur  # obligatoire
    .NOM_VOIX: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.ECHANTILLON`* — Syntaxe · `.ECHANTILLON: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — CLONER — WAV de référence.
- `.NOM_VOIX`* — Syntaxe · `.NOM_VOIX: valeur` (retrait de 4 espaces) — texte entre guillemets — CLONER — Nom de la voix à enregistrer.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — CLONER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CLONER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CLONER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Créer ou remplacer une voix nommée dans le profil local

JSON · `string`

## COMPARER_VOIX · experimental

Lister les phrases restant à préparer pour une voix.

Script · Commande courte et Modux → `ARRAY`

Graphies · `COMPARER_VOIX`

### Syntaxe de script

```fauja
COMPARER_VOIX:
    .SOURCE: valeur  # obligatoire
    .CIBLE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — texte entre guillemets — COMPARER_VOIX — Voix ou périmètre.
- `.CIBLE`* — Syntaxe · `.CIBLE: valeur` (retrait de 4 espaces) — texte entre guillemets — COMPARER_VOIX — Voix à compléter.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — COMPARER_VOIX — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — COMPARER_VOIX > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — COMPARER_VOIX > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `array[string]`

Pipeline · `— → array[string]`

## COMPRESSER · experimental

Compresser un fichier en gzip.

Script · Commande courte et Modux → `STRING`

Graphies · `COMPRESSER`

### Syntaxe de script

```fauja
COMPRESSER:
    .SOURCE: valeur  # obligatoire
    .DESTINATION: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — COMPRESSER — Fichier ou fichiers source.
- `.DESTINATION`* — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — COMPRESSER — Chemin de sortie.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — COMPRESSER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — COMPRESSER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — COMPRESSER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Créer un fichier gzip

JSON · `string`

## CONCATENER · stable

Concaténer des textes.

Script · Commande courte et Modux → `STRING`

Graphies · `CONCATENER`

### Syntaxe de script

```fauja
CONCATENER:
    .TYPE: valeur
    .LISTE: valeur
    .ORIENTATION: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
    .TEXTE1: valeur
    .TEXTE2: valeur
    .TEXTE3: valeur
    .GESTION_GUILLEMETS: valeur
    .SEPARATEUR: valeur
```

```fauja
CONCATENER:
    .LISTE: ["a", "b"]
```

Modux — `CONCATENER LISTE=["a", "b"]`

Attributs

- `.TYPE` — Syntaxe · `.TYPE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CONCATENER (`IMAGE`, `TEXTE`) — Type de la déclaration ou du contenu.
- `.LISTE` — Syntaxe · `.LISTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CONCATENER — Liste ordonnée de valeurs.
- `.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CONCATENER (`PAYSAGE`, `PORTRAIT`) — Orientation réservée à l’assemblage d’images.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — CONCATENER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CONCATENER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CONCATENER > .RETOUR — Nom à donner au résultat pour le réutiliser.
- `.TEXTE1` — Syntaxe · `.TEXTE1: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CONCATENER — Premier texte.
- `.TEXTE2` — Syntaxe · `.TEXTE2: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CONCATENER — Deuxième texte.
- `.TEXTE3` — Syntaxe · `.TEXTE3: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CONCATENER — Troisième texte.
- `.GESTION_GUILLEMETS` — Syntaxe · `.GESTION_GUILLEMETS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CONCATENER (`LAISSER`, `SUPPRIMER`, `ENGLOBER_RESULTAT_ENTRE`) — Gestion des guillemets du résultat.
- `.SEPARATEUR` — Syntaxe · `.SEPARATEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CONCATENER — Texte à insérer entre les éléments.

JSON · `string`

Pipeline · `— → string`

## CONCATENER_WAV · experimental

Assembler des fichiers WAV PCM.

Script · Commande courte et Modux → `FILEPATH`

Graphies · `CONCATENER_WAV`

### Syntaxe de script

```fauja
CONCATENER_WAV:
    .SOURCE: valeur  # obligatoire
    .DESTINATION: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — ARRAY — CONCATENER_WAV — Liste ordonnée de chemins WAV.
- `.DESTINATION`* — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — CONCATENER_WAV — Nouveau fichier WAV.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — CONCATENER_WAV — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CONCATENER_WAV > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CONCATENER_WAV > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Assembler des WAV PCM sans écraser la destination

JSON · `string`

## CONFIGURER · experimental

Choisir le venv Python utilisé par les imports suivants.

Script → `ANY`

Graphies · `CONFIGURER`

### Syntaxe de script

```fauja
CONFIGURER:
    .ENVIRONNEMENT: valeur  # obligatoire
```

Attributs

- `.ENVIRONNEMENT`* — Syntaxe · `.ENVIRONNEMENT: valeur` (retrait de 4 espaces) — chemin d'un dossier entre guillemets — CONFIGURER — Dossier racine du venv Python.

## CONNAISSANCES · experimental

Déclarer connaissances pour les déductions FAUJA.

Script · Modux interactif · Android en mémoire → `ANY`

Graphies · `CONNAISSANCES`

### Syntaxe de script

```fauja
CONNAISSANCES:
    .NOM: valeur  # obligatoire
    .PROPRIETAIRE: valeur
    .DUREE_VALIDITE: valeur
    .CONTEXTE: valeur
    .VERSION_REGLE: valeur
    .VERSION_LOGICIEL: valeur
    .SOURCE: valeur  # répétable selon le parent
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — texte entre guillemets — CONNAISSANCES — Nom de la règle ou de la décision.
- `.PROPRIETAIRE` — Syntaxe · `.PROPRIETAIRE: valeur` (retrait de 4 espaces) — texte entre guillemets — CONNAISSANCES — Owner.
- `.DUREE_VALIDITE` — Syntaxe · `.DUREE_VALIDITE: valeur` (retrait de 4 espaces) — texte entre guillemets — CONNAISSANCES — Lifetime.
- `.CONTEXTE` — Syntaxe · `.CONTEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — CONNAISSANCES — Context.
- `.VERSION_REGLE` — Syntaxe · `.VERSION_REGLE: valeur` (retrait de 4 espaces) — texte entre guillemets — CONNAISSANCES — Version rule.
- `.VERSION_LOGICIEL` — Syntaxe · `.VERSION_LOGICIEL: valeur` (retrait de 4 espaces) — texte entre guillemets — CONNAISSANCES — Version software.
- `.SOURCE`[] — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CONNAISSANCES — Source.

Effets · Enregistrer la définition selon sa durée de vie

## CONTENU · experimental

Contenu de fichier.

Catalogue → `ANY`

Graphies · `CONTENU`

### Syntaxe déclarée (catalogue)

```fauja
CONTENU:
```

Non implémenté dans les scripts.

## CONVERTIR · deprecated

Mot-clé historique sans implémentation.

Catalogue → `ANY`

Graphies · `CONVERTIR`

### Syntaxe déclarée (catalogue)

```fauja
CONVERTIR:
```

Non implémenté dans les scripts.

## CONVERTIR_VOIX · experimental

Synthétiser ou convertir une source pour les voix choisies.

Script · Commande courte et Modux → `ANY`

Graphies · `CONVERTIR_VOIX`

### Syntaxe de script

```fauja
CONVERTIR_VOIX:
    .SOURCE: valeur  # obligatoire
    .TYPE_SOURCE: valeur
    .VOIX: valeur  # obligatoire
    .SORTIE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — texte entre guillemets — CONVERTIR_VOIX — Graphies : `.AUDIO` — Microphone, WAV, texte ou fichier texte à convertir.
- `.TYPE_SOURCE` — Syntaxe · `.TYPE_SOURCE: valeur` (retrait de 4 espaces) — texte entre guillemets — CONVERTIR_VOIX (`MICRO`, `wav`, `CHAÎNE`, `txt`) — Type facultatif de source.
- `.VOIX`* — Syntaxe · `.VOIX: valeur` (retrait de 4 espaces) — texte entre guillemets — CONVERTIR_VOIX — Voix séparées par des virgules ou TOUTES_LES_VOIX.
- `.SORTIE`* — Syntaxe · `.SORTIE: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — CONVERTIR_VOIX — Nouveau WAV ou dossier du lot.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — CONVERTIR_VOIX — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CONVERTIR_VOIX > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CONVERTIR_VOIX > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Créer un nouveau WAV par voix choisie

JSON · `any`

Une sortie renvoie un chemin WAV. Plusieurs sorties renvoient une liste de chemins.

## CREER · stable

Créer un fichier texte ou image avec .TYPE et paramètres spécialisés.

Script · Commande courte et Modux → `STRING`

Graphies · `CREER`

### Syntaxe de script

```fauja
CREER:
    .TYPE: valeur  # obligatoire
    .CHEMIN_FICHIER: valeur  # obligatoire
    .SOURCE: valeur
    .ACTION:
        .FLOU:  # répétable selon le parent
            .RAYON: valeur
        .REDIMENSIONNER: valeur  # répétable selon le parent
        .CONVERTIR: valeur  # répétable selon le parent
        .POINTS_DE_REPERE: valeur  # répétable selon le parent
        .REMPLACER:  # répétable selon le parent
            .CHERCHER_TEXTE: valeur
            .TEXTE: valeur
        .NIVEAUX_GRIS: valeur  # répétable selon le parent
        .CONTOURS: valeur  # répétable selon le parent
        .TOURNER: valeur  # répétable selon le parent
        .ANNOTER: valeur  # répétable selon le parent
        .DEFINIR: valeur  # répétable selon le parent
        .AJOUTER: valeur  # répétable selon le parent
        .EXTRAIRE_AUDIO: valeur  # répétable selon le parent
    .TEXTE: valeur
    .CHERCHER_TEXTE: valeur
    .LARGEUR: valeur
    .HAUTEUR: valeur
    .COULEUR: valeur
    .RAYON: valeur
    .ANGLE: valeur
    .ANNOTATION: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
CREER:
    .TYPE: "TEXT"
    .CHEMIN_FICHIER: "image-note.txt"
    .TEXTE: "OK"
```

Modux — `CREER TYPE="TEXT" CHEMIN_FICHIER="image-note.txt" TEXTE="OK"`

Attributs

- `.TYPE`* — Syntaxe · `.TYPE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CREER (`TEXTE`, `IMAGE`, `VIDEO`) — Type du fichier.
- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — CREER — Chemin de sortie.
- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — CREER — Fichier source facultatif pour une copie.
- `.ACTION` — Syntaxe · `.ACTION:` (retrait de 4 espaces) — bloc indenté — CREER — Actions ordonnées : .BLUR, .RESIZE, .CONVERT, .LANDMARKS….
- `.ACTION.FLOU`[] — Syntaxe · `.FLOU:` (retrait de 8 espaces) — bloc indenté — CREER > .ACTION — Flou gaussien.
- `.ACTION.FLOU.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CREER > .ACTION > .FLOU — Rayon du flou.
- `.ACTION.REDIMENSIONNER`[] — Syntaxe · `.REDIMENSIONNER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .ACTION — Redimensionner : largeur,hauteur.
- `.ACTION.CONVERTIR`[] — Syntaxe · `.CONVERTIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .ACTION — Convertir l'espace colorimétrique : RGB2GRAY ou GRAY2RGB.
- `.ACTION.POINTS_DE_REPERE`[] — Syntaxe · `.POINTS_DE_REPERE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .ACTION — Graphies : `.LANDMARK` — Calque de landmarks fourni par BodyPoseReco.
- `.ACTION.REMPLACER`[] — Syntaxe · `.REMPLACER:` (retrait de 8 espaces) — bloc indenté — CREER > .ACTION — Remplacer le texte cherché.
- `.ACTION.REMPLACER.CHERCHER_TEXTE` — Syntaxe · `.CHERCHER_TEXTE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CREER > .ACTION > .REMPLACER — Texte à rechercher.
- `.ACTION.REMPLACER.TEXTE` — Syntaxe · `.TEXTE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CREER > .ACTION > .REMPLACER — Graphies : `.TEXTE_ATTR` — Texte à traiter.
- `.ACTION.NIVEAUX_GRIS`[] — Syntaxe · `.NIVEAUX_GRIS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .ACTION — Convertir l’image en niveaux de gris.
- `.ACTION.CONTOURS`[] — Syntaxe · `.CONTOURS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .ACTION — Faire ressortir les contours de l’image.
- `.ACTION.TOURNER`[] — Syntaxe · `.TOURNER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .ACTION — Faire pivoter l’image.
- `.ACTION.ANNOTER`[] — Syntaxe · `.ANNOTER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .ACTION — Ajouter une annotation à l’image.
- `.ACTION.DEFINIR`[] — Syntaxe · `.DEFINIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .ACTION — Définir une valeur.
- `.ACTION.AJOUTER`[] — Syntaxe · `.AJOUTER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .ACTION — Ajouter à la fin du contenu.
- `.ACTION.EXTRAIRE_AUDIO`[] — Syntaxe · `.EXTRAIRE_AUDIO: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .ACTION — Extraire la piste audio d’une vidéo.
- `.TEXTE` — Syntaxe · `.TEXTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CREER — Graphies : `.TEXTE_ATTR` — Texte à écrire ou à insérer.
- `.CHERCHER_TEXTE` — Syntaxe · `.CHERCHER_TEXTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CREER — Texte recherché pour REPLACE.
- `.LARGEUR` — Syntaxe · `.LARGEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CREER — Largeur en pixels.
- `.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CREER — Hauteur en pixels.
- `.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CREER — Couleur de fond.
- `.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CREER — Rayon du flou.
- `.ANGLE` — Syntaxe · `.ANGLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CREER — Angle en degrés.
- `.ANNOTATION` — Syntaxe · `.ANNOTATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CREER — Objet JSON d'annotation FiP.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — CREER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CREER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Créer un fichier

JSON · `string`

## CROISER · experimental

Croiser deux sources de données géographiques.

Script → `ANY`

Graphies · `CROISER`

### Syntaxe de script

```fauja
CROISER:
    .SOURCE: valeur
    .AVEC: valeur
    .RAYON: valeur
    .ZONE: valeur
    .CARTE:
        .SOURCE: valeur
        .MODE: valeur
        .ALLER: valeur
        .VUE: valeur
        .ALTITUDE: valeur
        .ORIENTATION: valeur
        .REVENIR: valeur
        .COUCHES: valeur
        .AJOUTER:
            .NOM: valeur
            .MODELE: valeur
        .NOM: valeur
        .COUCHE: valeur
        .MODELE: valeur
        .HAUTEUR: valeur
        .COULEUR: valeur
        .MASQUER: valeur
        .AFFICHER: valeur
        .ISOLER: valeur
        .RETIRER: valeur
        .VIDER: valeur
        .OPACITE: valeur
        .CACHE: valeur
        .PRECACHER: valeur
        .RAYON: valeur
        .PERMANENT: valeur
        .SURVOLER: valeur
        .VITESSE: valeur
        .ACTUALISER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CROISER — MapChecker · source.
- `.AVEC` — Syntaxe · `.AVEC: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CROISER — MapChecker · avec.
- `.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CROISER — MapChecker · rayon.
- `.ZONE` — Syntaxe · `.ZONE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CROISER — MapChecker · zone.
- `.CARTE` — Syntaxe · `.CARTE:` (retrait de 4 espaces) — bloc indenté — CROISER — MapChecker · carte.
- `.CARTE.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · source.
- `.CARTE.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · mode.
- `.CARTE.ALLER` — Syntaxe · `.ALLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · aller.
- `.CARTE.VUE` — Syntaxe · `.VUE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · vue.
- `.CARTE.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · altitude.
- `.CARTE.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · orientation.
- `.CARTE.REVENIR` — Syntaxe · `.REVENIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · revenir.
- `.CARTE.COUCHES` — Syntaxe · `.COUCHES: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · couches.
- `.CARTE.AJOUTER` — Syntaxe · `.AJOUTER:` (retrait de 8 espaces) — bloc indenté — CROISER > .CARTE — MapChecker · ajouter.
- `.CARTE.AJOUTER.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CROISER > .CARTE > .AJOUTER — MapChecker · nom.
- `.CARTE.AJOUTER.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CROISER > .CARTE > .AJOUTER — MapChecker · modele.
- `.CARTE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · nom.
- `.CARTE.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · couche.
- `.CARTE.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · modele.
- `.CARTE.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · hauteur.
- `.CARTE.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · couleur.
- `.CARTE.MASQUER` — Syntaxe · `.MASQUER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · masquer.
- `.CARTE.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · afficher.
- `.CARTE.ISOLER` — Syntaxe · `.ISOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · isoler.
- `.CARTE.RETIRER` — Syntaxe · `.RETIRER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · retirer.
- `.CARTE.VIDER` — Syntaxe · `.VIDER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · vider.
- `.CARTE.OPACITE` — Syntaxe · `.OPACITE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · opacite.
- `.CARTE.CACHE` — Syntaxe · `.CACHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · cache.
- `.CARTE.PRECACHER` — Syntaxe · `.PRECACHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · precacher.
- `.CARTE.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · rayon.
- `.CARTE.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · permanent.
- `.CARTE.SURVOLER` — Syntaxe · `.SURVOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · survoler.
- `.CARTE.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · vitesse.
- `.CARTE.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .CARTE — MapChecker · actualiser.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — CROISER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CROISER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## DECISION · experimental

Déclarer decision pour les déductions FAUJA.

Script · Modux interactif · Android en mémoire → `ANY`

Graphies · `DECISION`

### Syntaxe de script

```fauja
DECISION:
    .NOM: valeur  # obligatoire
    .PROPRIETAIRE: valeur
    .DUREE_VALIDITE: valeur
    .CONTEXTE: valeur
    .VERSION_REGLE: valeur
    .VERSION_LOGICIEL: valeur
    .TYPE: valeur  # répétable selon le parent
    .CANDIDAT: valeur  # répétable selon le parent
    .DEFAUT: valeur  # répétable selon le parent
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — texte entre guillemets — DECISION — Nom de la règle ou de la décision.
- `.PROPRIETAIRE` — Syntaxe · `.PROPRIETAIRE: valeur` (retrait de 4 espaces) — texte entre guillemets — DECISION — Owner.
- `.DUREE_VALIDITE` — Syntaxe · `.DUREE_VALIDITE: valeur` (retrait de 4 espaces) — texte entre guillemets — DECISION — Lifetime.
- `.CONTEXTE` — Syntaxe · `.CONTEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — DECISION — Context.
- `.VERSION_REGLE` — Syntaxe · `.VERSION_REGLE: valeur` (retrait de 4 espaces) — texte entre guillemets — DECISION — Version rule.
- `.VERSION_LOGICIEL` — Syntaxe · `.VERSION_LOGICIEL: valeur` (retrait de 4 espaces) — texte entre guillemets — DECISION — Version software.
- `.TYPE`[] — Syntaxe · `.TYPE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DECISION — Type.
- `.CANDIDAT`[] — Syntaxe · `.CANDIDAT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DECISION — Candidat.
- `.DEFAUT`[] — Syntaxe · `.DEFAUT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DECISION — Defaut.

Effets · Enregistrer la définition selon sa durée de vie

## DECOMPRESSER · experimental

Décompresser un fichier gzip.

Script · Commande courte et Modux → `STRING`

Graphies · `DECOMPRESSER`

### Syntaxe de script

```fauja
DECOMPRESSER:
    .SOURCE: valeur  # obligatoire
    .DESTINATION: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DECOMPRESSER — Fichier ou fichiers source.
- `.DESTINATION`* — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DECOMPRESSER — Chemin de sortie.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — DECOMPRESSER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — DECOMPRESSER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — DECOMPRESSER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Décompresser vers un nouveau fichier

JSON · `string`

## DEDUIRE · experimental

Évaluer une règle ou une décision à la demande.

Script · Modux interactif · Android en mémoire → `ANY`

Graphies · `DEDUIRE`

### Syntaxe de script

```fauja
DEDUIRE:
    .NOM: valeur  # obligatoire
    .FAITS:
        .CORPS:
            .ANGLE_GENOU_GAUCHE: valeur
    .TEMPS: valeur
    .PISTE: valeur
    .SESSION: valeur
    .RAPPORT: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — texte entre guillemets — DEDUIRE — Nom de la règle ou de la décision.
- `.FAITS` — Syntaxe · `.FAITS:` (retrait de 4 espaces) — bloc indenté — DEDUIRE — Faits.
- `.FAITS.CORPS` — Syntaxe · `.CORPS:` (retrait de 8 espaces) — bloc indenté — DEDUIRE > .FAITS — Corps.
- `.FAITS.CORPS.ANGLE_GENOU_GAUCHE` — Syntaxe · `.ANGLE_GENOU_GAUCHE: valeur` (retrait de 12 espaces) — nombre — DEDUIRE > .FAITS > .CORPS — Angle genou gauche.
- `.TEMPS` — Syntaxe · `.TEMPS: valeur` (retrait de 4 espaces) — nombre — DEDUIRE — Temps.
- `.PISTE` — Syntaxe · `.PISTE: valeur` (retrait de 4 espaces) — texte entre guillemets — DEDUIRE — Piste.
- `.SESSION` — Syntaxe · `.SESSION: valeur` (retrait de 4 espaces) — texte entre guillemets — DEDUIRE — Session.
- `.RAPPORT` — Syntaxe · `.RAPPORT: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — DEDUIRE — Rapport.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — DEDUIRE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — DEDUIRE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — DEDUIRE > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Lire le catalogue et le rapport de poses indiqué

## SUPPRIMER · stable

Supprimer un fichier ordinaire.

Script · Commande courte et Modux → `FILEPATH`

Graphies · `SUPPRIMER`

### Syntaxe de script

```fauja
SUPPRIMER:
    .CHEMIN_FICHIER: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
SUPPRIMER:
    .CHEMIN_FICHIER: "copie.txt"
```

Modux — `SUPPRIMER CHEMIN_FICHIER="copie.txt"`

Attributs

- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — SUPPRIMER — Fichier à supprimer.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — SUPPRIMER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SUPPRIMER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SUPPRIMER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Supprimer un fichier ordinaire

JSON · `string`

## AFFICHER · stable

Afficher un texte ou le contenu d'un fichier texte.

Script · Commande courte et Modux · Android → `STRING`

Graphies · `AFFICHER`

### Syntaxe de script

```fauja
AFFICHER:
    .TEXTE: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
    .CHEMIN_FICHIER: valeur
```

```fauja
AFFICHER:
    .TEXTE: "Bonjour Ada"
```

Modux — `AFFICHER TEXTE="Bonjour Ada"`

Attributs

- `.TEXTE` — Syntaxe · `.TEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — AFFICHER — Graphies : `.TEXTE_ATTR` — Texte à afficher.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — AFFICHER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AFFICHER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — AFFICHER > .RETOUR — Nom à donner au résultat pour le réutiliser.
- `.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — AFFICHER — Chemin du fichier texte.

JSON · `string`

Pipeline · `string / integer / number → string`

## DOCUMENT · experimental

Chercher des documents.

Script · Commande courte et Modux → `ARRAY`

Graphies · `DOCUMENT`

### Syntaxe de script

```fauja
DOCUMENT:
    .FICHIER:  # obligatoire
        .EXTENSION: valeur
        .CHEMIN_FICHIER: valeur
        .NOM_FICHIER: valeur
        .TYPE:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .NOM:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .TAILLE:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .DATE_CREATION:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
    .DESTINATION: valeur
    .CRITERES:
        .CONDITION:  # répétable selon le parent
            .CHAMP: valeur
            .CHAMPS:
                .TYPE:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .NOM:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .NOM_FICHIER:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .EXTENSION:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .CHEMIN_FICHIER:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .TAILLE:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .SUPERIEUR_A: valeur
                    .SUPERIEUR_OU_EGAL: valeur
                    .INFERIEUR_A: valeur
                    .INFERIEUR_OU_EGAL: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
                .DATE_CREATION:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR: "texte"
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR: "texte"
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT: "texte"
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .TOUTES:  # répétable selon le parent, groupe récursif
        .AU_MOINS_UNE:  # répétable selon le parent, groupe récursif
        .NON:  # répétable selon le parent, groupe récursif
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
        .CHAMP: valeur
    .EXTENSION: valeur
    .CHEMIN_FICHIER: valeur
    .NOM_FICHIER: valeur
```

Attributs

- `.FICHIER`* — Syntaxe · `.FICHIER:` (retrait de 4 espaces) — bloc indenté — DOCUMENT — Critères de fichier.
- `.FICHIER.EXTENSION` — Syntaxe · `.EXTENSION: valeur` (retrait de 8 espaces) — extension, par exemple txt — DOCUMENT > .FICHIER — Extension de fichier à retenir.
- `.FICHIER.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 8 espaces) — chemin d'un fichier entre guillemets — DOCUMENT > .FICHIER — Chemin de fichier.
- `.FICHIER.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER: valeur` (retrait de 8 espaces) — texte entre guillemets — DOCUMENT > .FICHIER — Nom du fichier.
- `.FICHIER.TYPE` — Syntaxe · `.TYPE:` (retrait de 8 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .FICHIER — Type de la déclaration ou du contenu.
- `.FICHIER.TYPE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .FICHIER > .TYPE — Valeur exactement égale à celle indiquée.
- `.FICHIER.TYPE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .FICHIER > .TYPE — Valeur différente de celle indiquée.
- `.FICHIER.TYPE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .FICHIER > .TYPE — Valeur strictement supérieure au seuil.
- `.FICHIER.TYPE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .FICHIER > .TYPE — Valeur supérieure ou égale au seuil.
- `.FICHIER.TYPE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .FICHIER > .TYPE — Valeur strictement inférieure au seuil.
- `.FICHIER.TYPE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .FICHIER > .TYPE — Valeur inférieure ou égale au seuil.
- `.FICHIER.TYPE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .FICHIER > .TYPE — Texte attendu au début.
- `.FICHIER.TYPE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .TYPE > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .TYPE > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .FICHIER > .TYPE — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.TYPE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .TYPE > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .TYPE > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .FICHIER > .TYPE — Texte dont la présence est requise.
- `.FICHIER.TYPE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .TYPE > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .TYPE > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .FICHIER > .TYPE — Motif à rechercher.
- `.FICHIER.NOM` — Syntaxe · `.NOM:` (retrait de 8 espaces) — texte entre guillemets — DOCUMENT > .FICHIER — Nom à utiliser dans le script.
- `.FICHIER.NOM.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — texte entre guillemets — DOCUMENT > .FICHIER > .NOM — Valeur exactement égale à celle indiquée.
- `.FICHIER.NOM.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — texte entre guillemets — DOCUMENT > .FICHIER > .NOM — Valeur différente de celle indiquée.
- `.FICHIER.NOM.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — texte entre guillemets — DOCUMENT > .FICHIER > .NOM — Valeur strictement supérieure au seuil.
- `.FICHIER.NOM.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — texte entre guillemets — DOCUMENT > .FICHIER > .NOM — Valeur supérieure ou égale au seuil.
- `.FICHIER.NOM.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — texte entre guillemets — DOCUMENT > .FICHIER > .NOM — Valeur strictement inférieure au seuil.
- `.FICHIER.NOM.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — texte entre guillemets — DOCUMENT > .FICHIER > .NOM — Valeur inférieure ou égale au seuil.
- `.FICHIER.NOM.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — texte entre guillemets — DOCUMENT > .FICHIER > .NOM — Texte attendu au début.
- `.FICHIER.NOM.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .NOM > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .NOM > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — texte entre guillemets — DOCUMENT > .FICHIER > .NOM — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.NOM.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .NOM > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .NOM > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — texte entre guillemets — DOCUMENT > .FICHIER > .NOM — Texte dont la présence est requise.
- `.FICHIER.NOM.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .NOM > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .NOM > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — texte entre guillemets — DOCUMENT > .FICHIER > .NOM — Motif à rechercher.
- `.FICHIER.TAILLE` — Syntaxe · `.TAILLE:` (retrait de 8 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .FICHIER — Taille du fichier.
- `.FICHIER.TAILLE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .FICHIER > .TAILLE — Valeur exactement égale à celle indiquée.
- `.FICHIER.TAILLE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .FICHIER > .TAILLE — Valeur différente de celle indiquée.
- `.FICHIER.TAILLE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .FICHIER > .TAILLE — Valeur strictement supérieure au seuil.
- `.FICHIER.TAILLE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .FICHIER > .TAILLE — Valeur supérieure ou égale au seuil.
- `.FICHIER.TAILLE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .FICHIER > .TAILLE — Valeur strictement inférieure au seuil.
- `.FICHIER.TAILLE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .FICHIER > .TAILLE — Valeur inférieure ou égale au seuil.
- `.FICHIER.TAILLE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .FICHIER > .TAILLE — Texte attendu au début.
- `.FICHIER.TAILLE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .TAILLE > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .TAILLE > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .FICHIER > .TAILLE — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.TAILLE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .TAILLE > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .TAILLE > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .FICHIER > .TAILLE — Texte dont la présence est requise.
- `.FICHIER.TAILLE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .TAILLE > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .TAILLE > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .FICHIER > .TAILLE — Motif à rechercher.
- `.FICHIER.DATE_CREATION` — Syntaxe · `.DATE_CREATION:` (retrait de 8 espaces) — date de création — DOCUMENT > .FICHIER — Date et heure de création.
- `.FICHIER.DATE_CREATION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — date de création — DOCUMENT > .FICHIER > .DATE_CREATION — Valeur exactement égale à celle indiquée.
- `.FICHIER.DATE_CREATION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — date de création — DOCUMENT > .FICHIER > .DATE_CREATION — Valeur différente de celle indiquée.
- `.FICHIER.DATE_CREATION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — date de création — DOCUMENT > .FICHIER > .DATE_CREATION — Valeur strictement supérieure au seuil.
- `.FICHIER.DATE_CREATION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — date de création — DOCUMENT > .FICHIER > .DATE_CREATION — Valeur supérieure ou égale au seuil.
- `.FICHIER.DATE_CREATION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — date de création — DOCUMENT > .FICHIER > .DATE_CREATION — Valeur strictement inférieure au seuil.
- `.FICHIER.DATE_CREATION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — date de création — DOCUMENT > .FICHIER > .DATE_CREATION — Valeur inférieure ou égale au seuil.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — date de création — DOCUMENT > .FICHIER > .DATE_CREATION — Texte attendu au début.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .DATE_CREATION > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .DATE_CREATION > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — date de création — DOCUMENT > .FICHIER > .DATE_CREATION — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.DATE_CREATION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .DATE_CREATION > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .DATE_CREATION > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — date de création — DOCUMENT > .FICHIER > .DATE_CREATION — Texte dont la présence est requise.
- `.FICHIER.DATE_CREATION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .FICHIER > .DATE_CREATION > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .FICHIER > .DATE_CREATION > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — date de création — DOCUMENT > .FICHIER > .DATE_CREATION — Motif à rechercher.
- `.DESTINATION` — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — chemin d'un dossier entre guillemets — DOCUMENT — Dossier racine.
- `.CRITERES` — Syntaxe · `.CRITERES:` (retrait de 4 espaces) — bloc indenté (pas de valeur sur cette ligne) — DOCUMENT — Filtre les résultats. Placez exactement une CONDITION ou un groupe TOUTES, AU_MOINS_UNE ou NON sous ce bloc.
- `.CRITERES.CONDITION`[] — Syntaxe · `.CONDITION:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — DOCUMENT > .CRITERES — Choisissez un seul sélecteur. Avec CHAMPS, placez l’opérateur sous la propriété choisie. Avec CHAMP, placez un seul opérateur au même niveau.
- `.CRITERES.CONDITION.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION — Nom de la propriété à comparer dans la forme courte du test, par exemple FILENAME ou SIZE.
- `.CRITERES.CONDITION.CHAMPS` — Syntaxe · `.CHAMPS:` (retrait de 12 espaces) — bloc indenté (pas de valeur sur cette ligne) — DOCUMENT > .CRITERES > .CONDITION — Choisit la propriété à comparer : placez son opérateur sous le nom de la propriété.
- `.CRITERES.CONDITION.CHAMPS.TYPE` — Syntaxe · `.TYPE:` (retrait de 16 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER · bloc de comparaison indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS — Compare la catégorie détectée à partir du type de média du fichier : IMAGE, VIDEO ou FICHIER.
- `.CRITERES.CONDITION.CHAMPS.TYPE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.NOM` — Syntaxe · `.NOM:` (retrait de 16 espaces) — texte entre guillemets · bloc de comparaison indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS — Compare le nom complet du fichier, extension comprise (par exemple large.txt).
- `.CRITERES.CONDITION.CHAMPS.NOM.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — texte entre guillemets — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — texte entre guillemets — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — texte entre guillemets — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER:` (retrait de 16 espaces) — texte entre guillemets · bloc de comparaison indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS — Compare le nom du fichier sans son extension (par exemple large pour large.txt).
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — texte entre guillemets — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — texte entre guillemets — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — texte entre guillemets — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION` — Syntaxe · `.EXTENSION:` (retrait de 16 espaces) — extension, par exemple txt · bloc de comparaison indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS — Compare l’extension sans le point, par exemple txt. Les tests d’égalité ignorent la casse.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — extension, par exemple txt — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — extension, par exemple txt — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — extension, par exemple txt — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER:` (retrait de 16 espaces) — chemin d'un fichier entre guillemets · bloc de comparaison indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS — Compare le chemin complet du fichier.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.TAILLE` — Syntaxe · `.TAILLE:` (retrait de 16 espaces) — taille de fichier : entier en octets, par exemple 3 · bloc de comparaison indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS — Compare la taille du fichier. Un entier sans unité représente un nombre d'octets.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Vérifie le début du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Vérifie que le texte contient la valeur indiquée. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Compare le texte à une expression régulière. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION` — Syntaxe · `.DATE_CREATION:` (retrait de 16 espaces) — date de création · bloc de comparaison indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS — Compare la date de création du fichier lorsqu’elle est disponible, sous la forme textuelle ISO AAAA-MM-JJTHH:MM:SS.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — date de création — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — date de création — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — date de création — DOCUMENT > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.VALEUR` — Syntaxe · `.VALEUR: valeur` (retrait de 12 espaces) — non accepté dans ce contexte — DOCUMENT > .CRITERES > .CONDITION — Valeur à comparer, littérale ou issue d’une variable %NOM. Ajoutez exactement un opérateur au même niveau. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CRITERES.CONDITION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION — Vérifie le début du texte.
- `.CRITERES.CONDITION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — DOCUMENT > .CRITERES > .CONDITION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — DOCUMENT > .CRITERES > .CONDITION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — DOCUMENT > .CRITERES > .CONDITION — Compare le texte à une expression régulière.
- `.CRITERES.TOUTES`[]… — Syntaxe · `.TOUTES:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — DOCUMENT > .CRITERES — Valide le groupe seulement si tous ses tests et sous-groupes réussissent. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.CRITERES.AU_MOINS_UNE`[]… — Syntaxe · `.AU_MOINS_UNE:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — DOCUMENT > .CRITERES — Valide le groupe dès qu'un de ses tests ou sous-groupes réussit. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.CRITERES.NON`[]… — Syntaxe · `.NON:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — DOCUMENT > .CRITERES — Inverse le résultat de l’unique condition ou groupe placé sous ce bloc. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — DOCUMENT — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — DOCUMENT > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`, `CONSOLE_ACTIF`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — DOCUMENT > .RETOUR — Nom à donner au résultat pour le réutiliser.
- `.RETOUR.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — DOCUMENT > .RETOUR — Champ à lire, FILEPATH par défaut.
- `.EXTENSION` — Syntaxe · `.EXTENSION: valeur` (retrait de 4 espaces) — extension, par exemple txt — DOCUMENT — Extension de fichier à retenir.
- `.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — DOCUMENT — Chemin de fichier.
- `.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER: valeur` (retrait de 4 espaces) — texte entre guillemets — DOCUMENT — Nom du fichier.

Effets · Parcourir les documents du dossier choisi

JSON · `array[string]`

Pipeline · `— → array[string]`

## EXECUTER · experimental

Exécuter un fichier.

Catalogue → `ANY`

Graphies · `EXECUTER`

### Syntaxe déclarée (catalogue)

```fauja
EXECUTER:
    .CHEMIN_FICHIER: valeur  # obligatoire
    .ACTION: valeur
```

Non implémenté dans les scripts.

Attributs

- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — EXECUTER — Chemin du fichier ciblé.
- `.ACTION` — Syntaxe · `.ACTION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — EXECUTER — Action à appliquer.

## EXPLIQUER · experimental

Afficher les preuves d’une déduction.

Script · Modux interactif · Android en mémoire → `ANY`

Graphies · `EXPLIQUER`

### Syntaxe de script

```fauja
EXPLIQUER:
    .NOM: valeur  # obligatoire
    .FAITS:
        .CORPS:
            .ANGLE_GENOU_GAUCHE: valeur
    .TEMPS: valeur
    .PISTE: valeur
    .SESSION: valeur
    .RAPPORT: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — texte entre guillemets — EXPLIQUER — Nom de la règle ou de la décision.
- `.FAITS` — Syntaxe · `.FAITS:` (retrait de 4 espaces) — bloc indenté — EXPLIQUER — Faits.
- `.FAITS.CORPS` — Syntaxe · `.CORPS:` (retrait de 8 espaces) — bloc indenté — EXPLIQUER > .FAITS — Corps.
- `.FAITS.CORPS.ANGLE_GENOU_GAUCHE` — Syntaxe · `.ANGLE_GENOU_GAUCHE: valeur` (retrait de 12 espaces) — nombre — EXPLIQUER > .FAITS > .CORPS — Angle genou gauche.
- `.TEMPS` — Syntaxe · `.TEMPS: valeur` (retrait de 4 espaces) — nombre — EXPLIQUER — Temps.
- `.PISTE` — Syntaxe · `.PISTE: valeur` (retrait de 4 espaces) — texte entre guillemets — EXPLIQUER — Piste.
- `.SESSION` — Syntaxe · `.SESSION: valeur` (retrait de 4 espaces) — texte entre guillemets — EXPLIQUER — Session.
- `.RAPPORT` — Syntaxe · `.RAPPORT: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — EXPLIQUER — Rapport.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — EXPLIQUER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — EXPLIQUER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — EXPLIQUER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Lire le catalogue et le rapport de poses indiqué

## EXPORTER · experimental

Enregistrer les résultats géographiques dans un fichier.

Script → `ANY`

Graphies · `EXPORTER`

### Syntaxe de script

```fauja
EXPORTER:
    .SOURCE: valeur
    .FORMAT: valeur
    .FICHIER: valeur
    .GEOJSON: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — EXPORTER — MapChecker · source.
- `.FORMAT` — Syntaxe · `.FORMAT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — EXPORTER — MapChecker · format.
- `.FICHIER` — Syntaxe · `.FICHIER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — EXPORTER — MapChecker · fichier.
- `.GEOJSON` — Syntaxe · `.GEOJSON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — EXPORTER — MapChecker · geojson.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — EXPORTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — EXPORTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — EXPORTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## EXPORTER_VOIX · experimental

Exporter une banque vocale portable.

Script · Commande courte et Modux → `STRING`

Graphies · `EXPORTER_VOIX`

### Syntaxe de script

```fauja
EXPORTER_VOIX:
    .VOIX: valeur  # obligatoire
    .DESTINATION: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.VOIX`* — Syntaxe · `.VOIX: valeur` (retrait de 4 espaces) — texte entre guillemets — EXPORTER_VOIX — Voix à exporter.
- `.DESTINATION`* — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — PATH — EXPORTER_VOIX — Fichier mvpack.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — EXPORTER_VOIX — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — EXPORTER_VOIX > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — EXPORTER_VOIX > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `string`

Pipeline · `— → string`

## EXTRAIRE · experimental

Extraire des visages ou détourer une personne.

Script → `ANY`

Graphies · `EXTRAIRE`

### Syntaxe de script

```fauja
EXTRAIRE:
    .TYPE: valeur  # obligatoire
    .SOURCE: valeur  # obligatoire
    .INDEX: valeur
    .IDENTIFIER: valeur
    .DOSSIER: valeur
    .ARRIERE_PLAN: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.TYPE`* — Syntaxe · `.TYPE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — EXTRAIRE (`PERSONNE`, `VISAGES`) — Sujet.
- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — EXTRAIRE — Photo locale.
- `.INDEX` — Syntaxe · `.INDEX: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — EXTRAIRE — Personne de gauche à droite, à partir de 1.
- `.IDENTIFIER` — Syntaxe · `.IDENTIFIER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — EXTRAIRE (`OUI`, `NON`) — Interroger Reco.
- `.DOSSIER` — Syntaxe · `.DOSSIER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — EXTRAIRE — Dossier des fonds.
- `.ARRIERE_PLAN` — Syntaxe · `.ARRIERE_PLAN: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — EXTRAIRE — Image de fond.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — EXTRAIRE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — EXTRAIRE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — EXTRAIRE > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Lire une photo et créer des images temporaires, avec accès Reco pour les visages

## EXTRAIRE_VOIX · experimental

Extraire les passages d’une voix.

Script · Commande courte et Modux → `FILEPATH`

Graphies · `EXTRAIRE_VOIX`

### Syntaxe de script

```fauja
EXTRAIRE_VOIX:
    .AUDIO: valeur  # obligatoire
    .VOIX: valeur  # obligatoire
    .SORTIE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.AUDIO`* — Syntaxe · `.AUDIO: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — EXTRAIRE_VOIX — Fichier WAV ou MP3 à analyser.
- `.VOIX`* — Syntaxe · `.VOIX: valeur` (retrait de 4 espaces) — texte entre guillemets — EXTRAIRE_VOIX — Nom de la voix.
- `.SORTIE`* — Syntaxe · `.SORTIE: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — EXTRAIRE_VOIX — Nouveau WAV.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — EXTRAIRE_VOIX — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — EXTRAIRE_VOIX > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — EXTRAIRE_VOIX > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Créer un nouveau WAV avec les passages retenus

JSON · `filepath`

## FICHIER · experimental

Décrire un fichier.

Catalogue → `ANY`

Graphies · `FICHIER`

### Syntaxe déclarée (catalogue)

```fauja
FICHIER:
    .EXTENSION: valeur
    .CHEMIN_FICHIER: valeur
    .NOM_FICHIER: valeur
```

Non implémenté dans les scripts.

Attributs

- `.EXTENSION` — Syntaxe · `.EXTENSION: valeur` (retrait de 4 espaces) — extension, par exemple txt — FICHIER — Extension de fichier à retenir.
- `.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — FICHIER — Chemin de fichier.
- `.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER: valeur` (retrait de 4 espaces) — texte entre guillemets — FICHIER — Nom du fichier.

## FIN_CHRONOMETRE · experimental

Arrêter la mesure nommée et remplacer sa variable par la durée.

Script → `ANY`

Graphies · `FIN_CHRONOMETRE`

### Syntaxe de script

```fauja
FIN_CHRONOMETRE:
    .NOM: valeur  # obligatoire
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FIN_CHRONOMETRE — Référence à la variable de durée.

## GEO.CHERCHER · experimental

Rechercher des lieux ou des données géographiques.

Script → `ANY`

Graphies · `GEO.CHERCHER`

### Syntaxe de script

```fauja
GEO.CHERCHER:
    .LIEU:
        .TYPE: valeur
        .NOM: valeur
        .LATITUDE: valeur
        .LONGITUDE: valeur
        .AUTOUR:
            .NOM: valeur
            .LATITUDE: valeur
            .LONGITUDE: valeur
        .RAYON: valeur
    .DONNEES:
        .SUJET: valeur
        .VILLE: valeur
        .FORMAT: valeur
        .DEPARTEMENT: valeur
        .REGION: valeur
        .ANNEE: valeur
        .PAGE: valeur
        .PRODUCTEUR: valeur
        .LICENCE: valeur
        .ETIQUETTE: valeur
    .AVIONS:
        .AUTOUR:
            .NOM: valeur
            .LATITUDE: valeur
            .LONGITUDE: valeur
        .RAYON: valeur
        .FOURNISSEUR: valeur
    .METEO:
        .LIEU:
            .TYPE: valeur
            .NOM: valeur
            .LATITUDE: valeur
            .LONGITUDE: valeur
            .AUTOUR:
                .NOM: valeur
                .LATITUDE: valeur
                .LONGITUDE: valeur
            .RAYON: valeur
    .POLLUTION:
        .LIEU:
            .TYPE: valeur
            .NOM: valeur
            .LATITUDE: valeur
            .LONGITUDE: valeur
            .AUTOUR:
                .NOM: valeur
                .LATITUDE: valeur
                .LONGITUDE: valeur
            .RAYON: valeur
    .NAVIRES:
        .AUTOUR:
            .NOM: valeur
            .LATITUDE: valeur
            .LONGITUDE: valeur
        .RAYON: valeur
    .TRAFIC:
        .AUTOUR:
            .NOM: valeur
            .LATITUDE: valeur
            .LONGITUDE: valeur
        .RAYON: valeur
    .AUTOUR:
        .NOM: valeur
        .LATITUDE: valeur
        .LONGITUDE: valeur
    .RAYON: valeur
    .VILLE: valeur
    .FORMAT: valeur
    .PAGE: valeur
    .DEPARTEMENT: valeur
    .REGION: valeur
    .ANNEE: valeur
    .ACTUALISER: valeur
    .CARTE:
        .SOURCE: valeur
        .MODE: valeur
        .ALLER: valeur
        .VUE: valeur
        .ALTITUDE: valeur
        .ORIENTATION: valeur
        .REVENIR: valeur
        .COUCHES: valeur
        .AJOUTER:
            .NOM: valeur
            .MODELE: valeur
        .NOM: valeur
        .COUCHE: valeur
        .MODELE: valeur
        .HAUTEUR: valeur
        .COULEUR: valeur
        .MASQUER: valeur
        .AFFICHER: valeur
        .ISOLER: valeur
        .RETIRER: valeur
        .VIDER: valeur
        .OPACITE: valeur
        .CACHE: valeur
        .PRECACHER: valeur
        .RAYON: valeur
        .PERMANENT: valeur
        .SURVOLER: valeur
        .VITESSE: valeur
        .ACTUALISER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.LIEU` — Syntaxe · `.LIEU:` (retrait de 4 espaces) — bloc indenté — GEO.CHERCHER — MapChecker · lieu.
- `.LIEU.TYPE` — Syntaxe · `.TYPE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .LIEU — MapChecker · type.
- `.LIEU.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .LIEU — MapChecker · nom.
- `.LIEU.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .LIEU — MapChecker · latitude.
- `.LIEU.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .LIEU — MapChecker · longitude.
- `.LIEU.AUTOUR` — Syntaxe · `.AUTOUR:` (retrait de 8 espaces) — bloc indenté — GEO.CHERCHER > .LIEU — MapChecker · autour.
- `.LIEU.AUTOUR.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .LIEU > .AUTOUR — MapChecker · nom.
- `.LIEU.AUTOUR.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .LIEU > .AUTOUR — MapChecker · latitude.
- `.LIEU.AUTOUR.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .LIEU > .AUTOUR — MapChecker · longitude.
- `.LIEU.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .LIEU — MapChecker · rayon.
- `.DONNEES` — Syntaxe · `.DONNEES:` (retrait de 4 espaces) — bloc indenté — GEO.CHERCHER — Graphies : `.DATA` — MapChecker · data.
- `.DONNEES.SUJET` — Syntaxe · `.SUJET: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .DONNEES — MapChecker · sujet.
- `.DONNEES.VILLE` — Syntaxe · `.VILLE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .DONNEES — MapChecker · ville.
- `.DONNEES.FORMAT` — Syntaxe · `.FORMAT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .DONNEES — MapChecker · format.
- `.DONNEES.DEPARTEMENT` — Syntaxe · `.DEPARTEMENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .DONNEES — MapChecker · departement.
- `.DONNEES.REGION` — Syntaxe · `.REGION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .DONNEES — MapChecker · region.
- `.DONNEES.ANNEE` — Syntaxe · `.ANNEE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .DONNEES — MapChecker · annee.
- `.DONNEES.PAGE` — Syntaxe · `.PAGE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .DONNEES — MapChecker · page.
- `.DONNEES.PRODUCTEUR` — Syntaxe · `.PRODUCTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .DONNEES — MapChecker · producteur.
- `.DONNEES.LICENCE` — Syntaxe · `.LICENCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .DONNEES — MapChecker · licence.
- `.DONNEES.ETIQUETTE` — Syntaxe · `.ETIQUETTE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .DONNEES — Graphies : `.TAG` — MapChecker · tag.
- `.AVIONS` — Syntaxe · `.AVIONS:` (retrait de 4 espaces) — bloc indenté — GEO.CHERCHER — MapChecker · avions.
- `.AVIONS.AUTOUR` — Syntaxe · `.AUTOUR:` (retrait de 8 espaces) — bloc indenté — GEO.CHERCHER > .AVIONS — MapChecker · autour.
- `.AVIONS.AUTOUR.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .AVIONS > .AUTOUR — MapChecker · nom.
- `.AVIONS.AUTOUR.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .AVIONS > .AUTOUR — MapChecker · latitude.
- `.AVIONS.AUTOUR.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .AVIONS > .AUTOUR — MapChecker · longitude.
- `.AVIONS.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .AVIONS — MapChecker · rayon.
- `.AVIONS.FOURNISSEUR` — Syntaxe · `.FOURNISSEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .AVIONS — MapChecker · fournisseur.
- `.METEO` — Syntaxe · `.METEO:` (retrait de 4 espaces) — bloc indenté — GEO.CHERCHER — MapChecker · meteo.
- `.METEO.LIEU` — Syntaxe · `.LIEU:` (retrait de 8 espaces) — bloc indenté — GEO.CHERCHER > .METEO — MapChecker · lieu.
- `.METEO.LIEU.TYPE` — Syntaxe · `.TYPE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .METEO > .LIEU — MapChecker · type.
- `.METEO.LIEU.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .METEO > .LIEU — MapChecker · nom.
- `.METEO.LIEU.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .METEO > .LIEU — MapChecker · latitude.
- `.METEO.LIEU.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .METEO > .LIEU — MapChecker · longitude.
- `.METEO.LIEU.AUTOUR` — Syntaxe · `.AUTOUR:` (retrait de 12 espaces) — bloc indenté — GEO.CHERCHER > .METEO > .LIEU — MapChecker · autour.
- `.METEO.LIEU.AUTOUR.NOM` — Syntaxe · `.NOM: valeur` (retrait de 16 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .METEO > .LIEU > .AUTOUR — MapChecker · nom.
- `.METEO.LIEU.AUTOUR.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 16 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .METEO > .LIEU > .AUTOUR — MapChecker · latitude.
- `.METEO.LIEU.AUTOUR.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 16 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .METEO > .LIEU > .AUTOUR — MapChecker · longitude.
- `.METEO.LIEU.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .METEO > .LIEU — MapChecker · rayon.
- `.POLLUTION` — Syntaxe · `.POLLUTION:` (retrait de 4 espaces) — bloc indenté — GEO.CHERCHER — MapChecker · pollution.
- `.POLLUTION.LIEU` — Syntaxe · `.LIEU:` (retrait de 8 espaces) — bloc indenté — GEO.CHERCHER > .POLLUTION — MapChecker · lieu.
- `.POLLUTION.LIEU.TYPE` — Syntaxe · `.TYPE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .POLLUTION > .LIEU — MapChecker · type.
- `.POLLUTION.LIEU.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .POLLUTION > .LIEU — MapChecker · nom.
- `.POLLUTION.LIEU.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .POLLUTION > .LIEU — MapChecker · latitude.
- `.POLLUTION.LIEU.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .POLLUTION > .LIEU — MapChecker · longitude.
- `.POLLUTION.LIEU.AUTOUR` — Syntaxe · `.AUTOUR:` (retrait de 12 espaces) — bloc indenté — GEO.CHERCHER > .POLLUTION > .LIEU — MapChecker · autour.
- `.POLLUTION.LIEU.AUTOUR.NOM` — Syntaxe · `.NOM: valeur` (retrait de 16 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .POLLUTION > .LIEU > .AUTOUR — MapChecker · nom.
- `.POLLUTION.LIEU.AUTOUR.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 16 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .POLLUTION > .LIEU > .AUTOUR — MapChecker · latitude.
- `.POLLUTION.LIEU.AUTOUR.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 16 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .POLLUTION > .LIEU > .AUTOUR — MapChecker · longitude.
- `.POLLUTION.LIEU.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .POLLUTION > .LIEU — MapChecker · rayon.
- `.NAVIRES` — Syntaxe · `.NAVIRES:` (retrait de 4 espaces) — bloc indenté — GEO.CHERCHER — MapChecker · navires.
- `.NAVIRES.AUTOUR` — Syntaxe · `.AUTOUR:` (retrait de 8 espaces) — bloc indenté — GEO.CHERCHER > .NAVIRES — MapChecker · autour.
- `.NAVIRES.AUTOUR.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .NAVIRES > .AUTOUR — MapChecker · nom.
- `.NAVIRES.AUTOUR.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .NAVIRES > .AUTOUR — MapChecker · latitude.
- `.NAVIRES.AUTOUR.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .NAVIRES > .AUTOUR — MapChecker · longitude.
- `.NAVIRES.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .NAVIRES — MapChecker · rayon.
- `.TRAFIC` — Syntaxe · `.TRAFIC:` (retrait de 4 espaces) — bloc indenté — GEO.CHERCHER — MapChecker · trafic.
- `.TRAFIC.AUTOUR` — Syntaxe · `.AUTOUR:` (retrait de 8 espaces) — bloc indenté — GEO.CHERCHER > .TRAFIC — MapChecker · autour.
- `.TRAFIC.AUTOUR.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .TRAFIC > .AUTOUR — MapChecker · nom.
- `.TRAFIC.AUTOUR.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .TRAFIC > .AUTOUR — MapChecker · latitude.
- `.TRAFIC.AUTOUR.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .TRAFIC > .AUTOUR — MapChecker · longitude.
- `.TRAFIC.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .TRAFIC — MapChecker · rayon.
- `.AUTOUR` — Syntaxe · `.AUTOUR:` (retrait de 4 espaces) — bloc indenté — GEO.CHERCHER — MapChecker · autour.
- `.AUTOUR.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .AUTOUR — MapChecker · nom.
- `.AUTOUR.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .AUTOUR — MapChecker · latitude.
- `.AUTOUR.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .AUTOUR — MapChecker · longitude.
- `.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.CHERCHER — MapChecker · rayon.
- `.VILLE` — Syntaxe · `.VILLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.CHERCHER — MapChecker · ville.
- `.FORMAT` — Syntaxe · `.FORMAT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.CHERCHER — MapChecker · format.
- `.PAGE` — Syntaxe · `.PAGE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.CHERCHER — MapChecker · page.
- `.DEPARTEMENT` — Syntaxe · `.DEPARTEMENT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.CHERCHER — MapChecker · departement.
- `.REGION` — Syntaxe · `.REGION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.CHERCHER — MapChecker · region.
- `.ANNEE` — Syntaxe · `.ANNEE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.CHERCHER — MapChecker · annee.
- `.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.CHERCHER — MapChecker · actualiser.
- `.CARTE` — Syntaxe · `.CARTE:` (retrait de 4 espaces) — bloc indenté — GEO.CHERCHER — MapChecker · carte.
- `.CARTE.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · source.
- `.CARTE.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · mode.
- `.CARTE.ALLER` — Syntaxe · `.ALLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · aller.
- `.CARTE.VUE` — Syntaxe · `.VUE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · vue.
- `.CARTE.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · altitude.
- `.CARTE.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · orientation.
- `.CARTE.REVENIR` — Syntaxe · `.REVENIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · revenir.
- `.CARTE.COUCHES` — Syntaxe · `.COUCHES: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · couches.
- `.CARTE.AJOUTER` — Syntaxe · `.AJOUTER:` (retrait de 8 espaces) — bloc indenté — GEO.CHERCHER > .CARTE — MapChecker · ajouter.
- `.CARTE.AJOUTER.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE > .AJOUTER — MapChecker · nom.
- `.CARTE.AJOUTER.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE > .AJOUTER — MapChecker · modele.
- `.CARTE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · nom.
- `.CARTE.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · couche.
- `.CARTE.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · modele.
- `.CARTE.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · hauteur.
- `.CARTE.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · couleur.
- `.CARTE.MASQUER` — Syntaxe · `.MASQUER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · masquer.
- `.CARTE.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · afficher.
- `.CARTE.ISOLER` — Syntaxe · `.ISOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · isoler.
- `.CARTE.RETIRER` — Syntaxe · `.RETIRER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · retirer.
- `.CARTE.VIDER` — Syntaxe · `.VIDER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · vider.
- `.CARTE.OPACITE` — Syntaxe · `.OPACITE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · opacite.
- `.CARTE.CACHE` — Syntaxe · `.CACHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · cache.
- `.CARTE.PRECACHER` — Syntaxe · `.PRECACHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · precacher.
- `.CARTE.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · rayon.
- `.CARTE.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · permanent.
- `.CARTE.SURVOLER` — Syntaxe · `.SURVOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · survoler.
- `.CARTE.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · vitesse.
- `.CARTE.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .CARTE — MapChecker · actualiser.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — GEO.CHERCHER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.CHERCHER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## GEO.COMPTER · experimental

Compter les résultats par groupe.

Script → `ANY`

Graphies · `GEO.COMPTER`

### Syntaxe de script

```fauja
GEO.COMPTER:
    .SOURCE: valeur
    .PAR: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.COMPTER — MapChecker · source.
- `.PAR` — Syntaxe · `.PAR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.COMPTER — MapChecker · par.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — GEO.COMPTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.COMPTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.COMPTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## GEO.IMPORTER · experimental

Importer des données au format GeoJSON.

Script → `ANY`

Graphies · `GEO.IMPORTER`

### Syntaxe de script

```fauja
GEO.IMPORTER:
    .GEOJSON: valeur
    .MODELE: valeur
    .NOM: valeur
    .CARTE:
        .SOURCE: valeur
        .MODE: valeur
        .ALLER: valeur
        .VUE: valeur
        .ALTITUDE: valeur
        .ORIENTATION: valeur
        .REVENIR: valeur
        .COUCHES: valeur
        .AJOUTER:
            .NOM: valeur
            .MODELE: valeur
        .NOM: valeur
        .COUCHE: valeur
        .MODELE: valeur
        .HAUTEUR: valeur
        .COULEUR: valeur
        .MASQUER: valeur
        .AFFICHER: valeur
        .ISOLER: valeur
        .RETIRER: valeur
        .VIDER: valeur
        .OPACITE: valeur
        .CACHE: valeur
        .PRECACHER: valeur
        .RAYON: valeur
        .PERMANENT: valeur
        .SURVOLER: valeur
        .VITESSE: valeur
        .ACTUALISER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.GEOJSON` — Syntaxe · `.GEOJSON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.IMPORTER — MapChecker · geojson.
- `.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.IMPORTER — MapChecker · modele.
- `.NOM` — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — GEO.IMPORTER — MapChecker · nom.
- `.CARTE` — Syntaxe · `.CARTE:` (retrait de 4 espaces) — bloc indenté — GEO.IMPORTER — MapChecker · carte.
- `.CARTE.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · source.
- `.CARTE.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · mode.
- `.CARTE.ALLER` — Syntaxe · `.ALLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · aller.
- `.CARTE.VUE` — Syntaxe · `.VUE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · vue.
- `.CARTE.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · altitude.
- `.CARTE.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · orientation.
- `.CARTE.REVENIR` — Syntaxe · `.REVENIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · revenir.
- `.CARTE.COUCHES` — Syntaxe · `.COUCHES: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · couches.
- `.CARTE.AJOUTER` — Syntaxe · `.AJOUTER:` (retrait de 8 espaces) — bloc indenté — GEO.IMPORTER > .CARTE — MapChecker · ajouter.
- `.CARTE.AJOUTER.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE > .AJOUTER — MapChecker · nom.
- `.CARTE.AJOUTER.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE > .AJOUTER — MapChecker · modele.
- `.CARTE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · nom.
- `.CARTE.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · couche.
- `.CARTE.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · modele.
- `.CARTE.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · hauteur.
- `.CARTE.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · couleur.
- `.CARTE.MASQUER` — Syntaxe · `.MASQUER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · masquer.
- `.CARTE.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · afficher.
- `.CARTE.ISOLER` — Syntaxe · `.ISOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · isoler.
- `.CARTE.RETIRER` — Syntaxe · `.RETIRER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · retirer.
- `.CARTE.VIDER` — Syntaxe · `.VIDER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · vider.
- `.CARTE.OPACITE` — Syntaxe · `.OPACITE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · opacite.
- `.CARTE.CACHE` — Syntaxe · `.CACHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · cache.
- `.CARTE.PRECACHER` — Syntaxe · `.PRECACHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · precacher.
- `.CARTE.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · rayon.
- `.CARTE.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · permanent.
- `.CARTE.SURVOLER` — Syntaxe · `.SURVOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · survoler.
- `.CARTE.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · vitesse.
- `.CARTE.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .CARTE — MapChecker · actualiser.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — GEO.IMPORTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.IMPORTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## GEO.OUVRIR · experimental

Ouvrir un jeu de données géographiques.

Script → `ANY`

Graphies · `GEO.OUVRIR`

### Syntaxe de script

```fauja
GEO.OUVRIR:
    .DONNEES:
        .SUJET: valeur
        .VILLE: valeur
        .FORMAT: valeur
        .DEPARTEMENT: valeur
        .REGION: valeur
        .ANNEE: valeur
        .PAGE: valeur
        .PRODUCTEUR: valeur
        .LICENCE: valeur
        .ETIQUETTE: valeur
    .CARTE:
        .SOURCE: valeur
        .MODE: valeur
        .ALLER: valeur
        .VUE: valeur
        .ALTITUDE: valeur
        .ORIENTATION: valeur
        .REVENIR: valeur
        .COUCHES: valeur
        .AJOUTER:
            .NOM: valeur
            .MODELE: valeur
        .NOM: valeur
        .COUCHE: valeur
        .MODELE: valeur
        .HAUTEUR: valeur
        .COULEUR: valeur
        .MASQUER: valeur
        .AFFICHER: valeur
        .ISOLER: valeur
        .RETIRER: valeur
        .VIDER: valeur
        .OPACITE: valeur
        .CACHE: valeur
        .PRECACHER: valeur
        .RAYON: valeur
        .PERMANENT: valeur
        .SURVOLER: valeur
        .VITESSE: valeur
        .ACTUALISER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.DONNEES` — Syntaxe · `.DONNEES:` (retrait de 4 espaces) — bloc indenté — GEO.OUVRIR — Graphies : `.DATA` — MapChecker · data.
- `.DONNEES.SUJET` — Syntaxe · `.SUJET: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .DONNEES — MapChecker · sujet.
- `.DONNEES.VILLE` — Syntaxe · `.VILLE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .DONNEES — MapChecker · ville.
- `.DONNEES.FORMAT` — Syntaxe · `.FORMAT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .DONNEES — MapChecker · format.
- `.DONNEES.DEPARTEMENT` — Syntaxe · `.DEPARTEMENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .DONNEES — MapChecker · departement.
- `.DONNEES.REGION` — Syntaxe · `.REGION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .DONNEES — MapChecker · region.
- `.DONNEES.ANNEE` — Syntaxe · `.ANNEE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .DONNEES — MapChecker · annee.
- `.DONNEES.PAGE` — Syntaxe · `.PAGE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .DONNEES — MapChecker · page.
- `.DONNEES.PRODUCTEUR` — Syntaxe · `.PRODUCTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .DONNEES — MapChecker · producteur.
- `.DONNEES.LICENCE` — Syntaxe · `.LICENCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .DONNEES — MapChecker · licence.
- `.DONNEES.ETIQUETTE` — Syntaxe · `.ETIQUETTE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .DONNEES — Graphies : `.TAG` — MapChecker · tag.
- `.CARTE` — Syntaxe · `.CARTE:` (retrait de 4 espaces) — bloc indenté — GEO.OUVRIR — MapChecker · carte.
- `.CARTE.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · source.
- `.CARTE.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · mode.
- `.CARTE.ALLER` — Syntaxe · `.ALLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · aller.
- `.CARTE.VUE` — Syntaxe · `.VUE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · vue.
- `.CARTE.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · altitude.
- `.CARTE.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · orientation.
- `.CARTE.REVENIR` — Syntaxe · `.REVENIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · revenir.
- `.CARTE.COUCHES` — Syntaxe · `.COUCHES: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · couches.
- `.CARTE.AJOUTER` — Syntaxe · `.AJOUTER:` (retrait de 8 espaces) — bloc indenté — GEO.OUVRIR > .CARTE — MapChecker · ajouter.
- `.CARTE.AJOUTER.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE > .AJOUTER — MapChecker · nom.
- `.CARTE.AJOUTER.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE > .AJOUTER — MapChecker · modele.
- `.CARTE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · nom.
- `.CARTE.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · couche.
- `.CARTE.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · modele.
- `.CARTE.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · hauteur.
- `.CARTE.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · couleur.
- `.CARTE.MASQUER` — Syntaxe · `.MASQUER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · masquer.
- `.CARTE.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · afficher.
- `.CARTE.ISOLER` — Syntaxe · `.ISOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · isoler.
- `.CARTE.RETIRER` — Syntaxe · `.RETIRER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · retirer.
- `.CARTE.VIDER` — Syntaxe · `.VIDER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · vider.
- `.CARTE.OPACITE` — Syntaxe · `.OPACITE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · opacite.
- `.CARTE.CACHE` — Syntaxe · `.CACHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · cache.
- `.CARTE.PRECACHER` — Syntaxe · `.PRECACHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · precacher.
- `.CARTE.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · rayon.
- `.CARTE.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · permanent.
- `.CARTE.SURVOLER` — Syntaxe · `.SURVOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · survoler.
- `.CARTE.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · vitesse.
- `.CARTE.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .CARTE — MapChecker · actualiser.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — GEO.OUVRIR — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — GEO.OUVRIR > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## IDENTIFIER · experimental

Identifier un élément avec une fonction autorisée.

Script → `ANY`

Graphies · `IDENTIFIER`

### Syntaxe de script

```fauja
IDENTIFIER:
    .TYPE: valeur  # obligatoire
    .REFERENCE:  # obligatoire
        .FICHIER: valeur  # obligatoire
        .INSTANT_VISIBLE: valeur
        .INDEX: valeur
        .ENREGISTRER: valeur
    .SOURCE: valeur
    .PORTRAIT: valeur
    .PRECHARGER: valeur
    .RECURSIF: valeur
    .RAPIDE: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.TYPE`* — Syntaxe · `.TYPE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — IDENTIFIER (`VISAGE`) — Type à identifier.
- `.REFERENCE`* — Syntaxe · `.REFERENCE:` (retrait de 4 espaces) — bloc indenté — IDENTIFIER — Média ou embedding de référence ; contexte indenté.
- `.REFERENCE.FICHIER`* — Syntaxe · `.FICHIER: valeur` (retrait de 8 espaces) — chemin d'un fichier entre guillemets — IDENTIFIER > .REFERENCE — Image, vidéo ou embedding .ref de référence.
- `.REFERENCE.INSTANT_VISIBLE` — Syntaxe · `.INSTANT_VISIBLE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — IDENTIFIER > .REFERENCE — Instant HH:MM:SS dans la vidéo de référence.
- `.REFERENCE.INDEX` — Syntaxe · `.INDEX: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — IDENTIFIER > .REFERENCE — Visage de référence à sélectionner, à partir de 1.
- `.REFERENCE.ENREGISTRER` — Syntaxe · `.ENREGISTRER: valeur` (retrait de 8 espaces) — chemin d'un fichier entre guillemets — IDENTIFIER > .REFERENCE — Graphies : `.SAUVER` — Enregistrer explicitement l'embedding dans un fichier .ref.
- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — IDENTIFIER — Médias à parcourir : dossier, vidéo locale, URL vidéo, YouTube ou page web.
- `.PORTRAIT` — Syntaxe · `.PORTRAIT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — IDENTIFIER (`OUI`, `NON`) — SFace rapide pour une photo avec une seule personne.
- `.PRECHARGER` — Syntaxe · `.PRECHARGER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — IDENTIFIER (`OUI`) — Préparer SFace sans analyser de photo.
- `.RECURSIF` — Syntaxe · `.RECURSIF: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — IDENTIFIER (`OUI`, `NON`) — Inclure les sous-dossiers de SOURCE (NON par défaut).
- `.RAPIDE` — Syntaxe · `.RAPIDE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — IDENTIFIER (`OUI`, `NON`, `INDEX`) — Photos avec SFace (OUI) ou les 100 meilleurs fichiers du dossier préparé (INDEX).
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — IDENTIFIER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — IDENTIFIER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — IDENTIFIER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## SI · experimental

Choisir un sous-script.

Script → `ANY`

Graphies · `SI`

### Syntaxe de script

```fauja
SI:
    .CONDITION:  # répétable selon le parent
        .VALEUR: valeur
        .EGAL_A: valeur
        .DIFFERENT_DE: valeur
        .SUPERIEUR_A: valeur
        .SUPERIEUR_OU_EGAL: valeur
        .INFERIEUR_A: valeur
        .INFERIEUR_OU_EGAL: valeur
        .COMMENCE_PAR: "texte"
            .REGEX:
                .MOTIF: valeur
        .TERMINE_PAR: "texte"
            .REGEX:
                .MOTIF: valeur
        .CONTIENT: "texte"
            .REGEX:
                .MOTIF: valeur
        .CORRESPOND: valeur
    .TOUTES:  # répétable selon le parent, groupe récursif
    .AU_MOINS_UNE:  # répétable selon le parent, groupe récursif
    .NON:  # répétable selon le parent, groupe récursif
    .ALORS: SCRIPT.OUI  # obligatoire
    .SINON: SCRIPT.NON
```

### Syntaxe de SI avec un test direct

```fauja
SI:
    .CONDITION:
        .VALEUR: <valeur ou %VARIABLE>
        .EGAL_A: <valeur>
    .ALORS: SCRIPT.<nom>
    .SINON: SCRIPT.<nom>
```

Le test contient VALEUR et un seul opérateur. Un groupe TOUTES, AU_MOINS_UNE ou NON peut remplacer CONDITION au même niveau. ALORS est obligatoire et SINON facultatif. Remplacez les noms par ceux des fichiers réels à côté du script principal.

Créez les trois fichiers ci-dessous dans le même dossier. Exécutez choix.fja. La première branche renvoie OUI. Remplacez 3 par 0 dans le test pour obtenir NON.

`choix.fja`

```fauja
SI:
    .CONDITION:
        .VALEUR: 3
        .SUPERIEUR_A: 2
    .ALORS: SCRIPT.OUI
    .SINON: SCRIPT.NON
```

`OUI.fja`

```fauja
MAJUSCULE:
    .TEXTE: "oui"
```

`NON.fja`

```fauja
MAJUSCULE:
    .TEXTE: "non"
```

Attributs

- `.CONDITION`[] — Syntaxe · `.CONDITION:` (retrait de 4 espaces) — bloc indenté (pas de valeur sur cette ligne) — SI — Comparez une valeur avec un opérateur : VALEUR et un seul opérateur au même niveau. SI accepte une seule condition ou un groupe directement sous le verbe.
- `.CONDITION.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 8 espaces) — non accepté dans ce contexte — SI > .CONDITION — Réservé aux recherches sur un résultat ; dans SI utilisez VALEUR pour la comparaison. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS` — Syntaxe · `.CHAMPS:` (retrait de 8 espaces) — non accepté dans ce contexte — SI > .CONDITION — Réservé aux recherches sur un résultat ; dans SI utilisez VALEUR pour la comparaison. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE` — Syntaxe · `.TYPE:` (retrait de 12 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS — Compare la catégorie détectée à partir du type de média du fichier : IMAGE, VIDEO ou FICHIER. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs égales à celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs différentes de celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE — Vérifie le début du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE — Vérifie que le texte contient la valeur indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE > .CONTIENT — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TYPE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TYPE — Compare le texte à une expression régulière. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM` — Syntaxe · `.NOM:` (retrait de 12 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS — Compare le nom complet du fichier, extension comprise (par exemple large.txt). — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs égales à celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs différentes de celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM — Vérifie le début du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM — Vérifie que le texte contient la valeur indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM > .CONTIENT — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM — Compare le texte à une expression régulière. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER:` (retrait de 12 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS — Compare le nom du fichier sans son extension (par exemple large pour large.txt). — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs égales à celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs différentes de celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie le début du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie que le texte contient la valeur indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.NOM_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .NOM_FICHIER — Compare le texte à une expression régulière. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION` — Syntaxe · `.EXTENSION:` (retrait de 12 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS — Compare l’extension sans le point, par exemple txt. Les tests d’égalité ignorent la casse. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs égales à celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs différentes de celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION — Vérifie le début du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION — Vérifie que le texte contient la valeur indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.EXTENSION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .EXTENSION — Compare le texte à une expression régulière. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER:` (retrait de 12 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS — Compare le chemin complet du fichier. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs égales à celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs différentes de celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie le début du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie que le texte contient la valeur indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.CHEMIN_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Compare le texte à une expression régulière. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE` — Syntaxe · `.TAILLE:` (retrait de 12 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS — Compare la taille du fichier. Un entier sans unité représente un nombre d'octets. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs égales à celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs différentes de celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE — Vérifie le début du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE — Vérifie que le texte contient la valeur indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.TAILLE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .TAILLE — Compare le texte à une expression régulière. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION` — Syntaxe · `.DATE_CREATION:` (retrait de 12 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS — Compare la date de création du fichier lorsqu’elle est disponible, sous la forme textuelle ISO AAAA-MM-JJTHH:MM:SS. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs égales à celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs différentes de celle indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie le début du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie que le texte contient la valeur indiquée. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT — Remplace la comparaison littérale par un motif. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.CHAMPS.DATE_CREATION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 16 espaces) — non accepté dans ce contexte — SI > .CONDITION > .CHAMPS > .DATE_CREATION — Compare le texte à une expression régulière. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CONDITION.VALEUR` — Syntaxe · `.VALEUR: valeur` (retrait de 8 espaces) — valeur littérale ou variable %NOM — SI > .CONDITION — Valeur à comparer, littérale ou issue d’une variable %NOM. Ajoutez exactement un opérateur au même niveau.
- `.CONDITION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SI > .CONDITION — Accepte les valeurs égales à celle indiquée.
- `.CONDITION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SI > .CONDITION — Accepte les valeurs différentes de celle indiquée.
- `.CONDITION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SI > .CONDITION — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CONDITION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SI > .CONDITION — Retient les valeurs supérieures ou égales au seuil.
- `.CONDITION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SI > .CONDITION — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CONDITION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SI > .CONDITION — Retient les valeurs inférieures ou égales au seuil.
- `.CONDITION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 8 espaces) — texte ou bloc REGEX > MOTIF — SI > .CONDITION — Vérifie le début du texte.
- `.CONDITION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 12 espaces) — bloc indenté — SI > .CONDITION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CONDITION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 16 espaces) — type non précisé par le catalogue — SI > .CONDITION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CONDITION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 8 espaces) — texte ou bloc REGEX > MOTIF — SI > .CONDITION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CONDITION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 12 espaces) — bloc indenté — SI > .CONDITION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CONDITION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 16 espaces) — type non précisé par le catalogue — SI > .CONDITION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CONDITION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 8 espaces) — texte ou bloc REGEX > MOTIF — SI > .CONDITION — Vérifie que le texte contient la valeur indiquée.
- `.CONDITION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 12 espaces) — bloc indenté — SI > .CONDITION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CONDITION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 16 espaces) — type non précisé par le catalogue — SI > .CONDITION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CONDITION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SI > .CONDITION — Compare le texte à une expression régulière.
- `.TOUTES`[]… — Syntaxe · `.TOUTES:` (retrait de 4 espaces) — bloc indenté (pas de valeur sur cette ligne) — SI — Valide le groupe seulement si tous ses tests et sous-groupes réussissent. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.AU_MOINS_UNE`[]… — Syntaxe · `.AU_MOINS_UNE:` (retrait de 4 espaces) — bloc indenté (pas de valeur sur cette ligne) — SI — Valide le groupe dès qu'un de ses tests ou sous-groupes réussit. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.NON`[]… — Syntaxe · `.NON:` (retrait de 4 espaces) — bloc indenté (pas de valeur sur cette ligne) — SI — Inverse le résultat de l’unique condition ou groupe placé sous ce bloc. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.ALORS`* — Syntaxe · `.ALORS: SCRIPT.OUI` (retrait de 4 espaces) — référence de sous-script — SI — Sous-script exécuté quand la condition est vraie. Exemple : SCRIPT.OUI désigne OUI.fja dans le dossier du script principal.
- `.SINON` — Syntaxe · `.SINON: SCRIPT.NON` (retrait de 4 espaces) — référence de sous-script — SI — Sous-script facultatif exécuté quand la condition est fausse. Exemple : SCRIPT.NON désigne NON.fja. Les fichiers référencés doivent exister, y compris pour la branche non sélectionnée.

## IMAGE · experimental

Chercher des images.

Script · Commande courte et Modux → `ARRAY`

Graphies · `IMAGE`

### Syntaxe de script

```fauja
IMAGE:
    .FICHIER:  # obligatoire
        .EXTENSION: valeur
        .CHEMIN_FICHIER: valeur
        .NOM_FICHIER: valeur
        .TYPE:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .NOM:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .TAILLE:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .DATE_CREATION:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .DIMENSIONS:
            .LARGEUR:
                .EGAL_A: valeur
                .DIFFERENT_DE: valeur
                .SUPERIEUR_A: valeur
                .SUPERIEUR_OU_EGAL: valeur
                .INFERIEUR_A: valeur
                .INFERIEUR_OU_EGAL: valeur
                .COMMENCE_PAR:
                    .REGEX:
                        .MOTIF: valeur
                .TERMINE_PAR:
                    .REGEX:
                        .MOTIF: valeur
                .CONTIENT:
                    .REGEX:
                        .MOTIF: valeur
                .CORRESPOND: valeur
            .HAUTEUR:
                .EGAL_A: valeur
                .DIFFERENT_DE: valeur
                .SUPERIEUR_A: valeur
                .SUPERIEUR_OU_EGAL: valeur
                .INFERIEUR_A: valeur
                .INFERIEUR_OU_EGAL: valeur
                .COMMENCE_PAR:
                    .REGEX:
                        .MOTIF: valeur
                .TERMINE_PAR:
                    .REGEX:
                        .MOTIF: valeur
                .CONTIENT:
                    .REGEX:
                        .MOTIF: valeur
                .CORRESPOND: valeur
            .NOMBRE_PIXELS:
                .EGAL_A: valeur
                .DIFFERENT_DE: valeur
                .SUPERIEUR_A: valeur
                .SUPERIEUR_OU_EGAL: valeur
                .INFERIEUR_A: valeur
                .INFERIEUR_OU_EGAL: valeur
                .COMMENCE_PAR:
                    .REGEX:
                        .MOTIF: valeur
                .TERMINE_PAR:
                    .REGEX:
                        .MOTIF: valeur
                .CONTIENT:
                    .REGEX:
                        .MOTIF: valeur
                .CORRESPOND: valeur
    .DESTINATION: valeur
    .CRITERES:
        .CONDITION:  # répétable selon le parent
            .CHAMP: valeur
            .CHAMPS:
                .TYPE:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .NOM:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .NOM_FICHIER:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .EXTENSION:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .CHEMIN_FICHIER:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .TAILLE:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .SUPERIEUR_A: valeur
                    .SUPERIEUR_OU_EGAL: valeur
                    .INFERIEUR_A: valeur
                    .INFERIEUR_OU_EGAL: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
                .DATE_CREATION:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .DIMENSIONS:
                    .LARGEUR:
                        .EGAL_A: valeur
                        .DIFFERENT_DE: valeur
                        .SUPERIEUR_A: valeur
                        .SUPERIEUR_OU_EGAL: valeur
                        .INFERIEUR_A: valeur
                        .INFERIEUR_OU_EGAL: valeur
                            .REGEX:
                                .MOTIF: valeur
                            .REGEX:
                                .MOTIF: valeur
                            .REGEX:
                                .MOTIF: valeur
                    .HAUTEUR:
                        .EGAL_A: valeur
                        .DIFFERENT_DE: valeur
                        .SUPERIEUR_A: valeur
                        .SUPERIEUR_OU_EGAL: valeur
                        .INFERIEUR_A: valeur
                        .INFERIEUR_OU_EGAL: valeur
                            .REGEX:
                                .MOTIF: valeur
                            .REGEX:
                                .MOTIF: valeur
                            .REGEX:
                                .MOTIF: valeur
                    .NOMBRE_PIXELS:
                        .EGAL_A: valeur
                        .DIFFERENT_DE: valeur
                        .SUPERIEUR_A: valeur
                        .SUPERIEUR_OU_EGAL: valeur
                        .INFERIEUR_A: valeur
                        .INFERIEUR_OU_EGAL: valeur
                            .REGEX:
                                .MOTIF: valeur
                            .REGEX:
                                .MOTIF: valeur
                            .REGEX:
                                .MOTIF: valeur
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR: "texte"
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR: "texte"
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT: "texte"
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .TOUTES:  # répétable selon le parent, groupe récursif
        .AU_MOINS_UNE:  # répétable selon le parent, groupe récursif
        .NON:  # répétable selon le parent, groupe récursif
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
        .CHAMP: valeur
    .EXTENSION: valeur
    .CHEMIN_FICHIER: valeur
    .NOM_FICHIER: valeur
```

Attributs

- `.FICHIER`* — Syntaxe · `.FICHIER:` (retrait de 4 espaces) — bloc indenté — IMAGE — Critères d'image.
- `.FICHIER.EXTENSION` — Syntaxe · `.EXTENSION: valeur` (retrait de 8 espaces) — extension, par exemple txt — IMAGE > .FICHIER — Extension de fichier à retenir.
- `.FICHIER.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 8 espaces) — chemin d'un fichier entre guillemets — IMAGE > .FICHIER — Chemin de fichier.
- `.FICHIER.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER: valeur` (retrait de 8 espaces) — texte entre guillemets — IMAGE > .FICHIER — Nom du fichier.
- `.FICHIER.TYPE` — Syntaxe · `.TYPE:` (retrait de 8 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .FICHIER — Type de la déclaration ou du contenu.
- `.FICHIER.TYPE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .FICHIER > .TYPE — Valeur exactement égale à celle indiquée.
- `.FICHIER.TYPE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .FICHIER > .TYPE — Valeur différente de celle indiquée.
- `.FICHIER.TYPE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .FICHIER > .TYPE — Valeur strictement supérieure au seuil.
- `.FICHIER.TYPE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .FICHIER > .TYPE — Valeur supérieure ou égale au seuil.
- `.FICHIER.TYPE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .FICHIER > .TYPE — Valeur strictement inférieure au seuil.
- `.FICHIER.TYPE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .FICHIER > .TYPE — Valeur inférieure ou égale au seuil.
- `.FICHIER.TYPE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .FICHIER > .TYPE — Texte attendu au début.
- `.FICHIER.TYPE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .TYPE > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .TYPE > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .FICHIER > .TYPE — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.TYPE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .TYPE > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .TYPE > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .FICHIER > .TYPE — Texte dont la présence est requise.
- `.FICHIER.TYPE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .TYPE > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .TYPE > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .FICHIER > .TYPE — Motif à rechercher.
- `.FICHIER.NOM` — Syntaxe · `.NOM:` (retrait de 8 espaces) — texte entre guillemets — IMAGE > .FICHIER — Nom à utiliser dans le script.
- `.FICHIER.NOM.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — texte entre guillemets — IMAGE > .FICHIER > .NOM — Valeur exactement égale à celle indiquée.
- `.FICHIER.NOM.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — texte entre guillemets — IMAGE > .FICHIER > .NOM — Valeur différente de celle indiquée.
- `.FICHIER.NOM.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — texte entre guillemets — IMAGE > .FICHIER > .NOM — Valeur strictement supérieure au seuil.
- `.FICHIER.NOM.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — texte entre guillemets — IMAGE > .FICHIER > .NOM — Valeur supérieure ou égale au seuil.
- `.FICHIER.NOM.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — texte entre guillemets — IMAGE > .FICHIER > .NOM — Valeur strictement inférieure au seuil.
- `.FICHIER.NOM.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — texte entre guillemets — IMAGE > .FICHIER > .NOM — Valeur inférieure ou égale au seuil.
- `.FICHIER.NOM.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — texte entre guillemets — IMAGE > .FICHIER > .NOM — Texte attendu au début.
- `.FICHIER.NOM.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .NOM > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .NOM > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — texte entre guillemets — IMAGE > .FICHIER > .NOM — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.NOM.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .NOM > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .NOM > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — texte entre guillemets — IMAGE > .FICHIER > .NOM — Texte dont la présence est requise.
- `.FICHIER.NOM.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .NOM > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .NOM > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — texte entre guillemets — IMAGE > .FICHIER > .NOM — Motif à rechercher.
- `.FICHIER.TAILLE` — Syntaxe · `.TAILLE:` (retrait de 8 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .FICHIER — Taille du fichier.
- `.FICHIER.TAILLE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .FICHIER > .TAILLE — Valeur exactement égale à celle indiquée.
- `.FICHIER.TAILLE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .FICHIER > .TAILLE — Valeur différente de celle indiquée.
- `.FICHIER.TAILLE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .FICHIER > .TAILLE — Valeur strictement supérieure au seuil.
- `.FICHIER.TAILLE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .FICHIER > .TAILLE — Valeur supérieure ou égale au seuil.
- `.FICHIER.TAILLE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .FICHIER > .TAILLE — Valeur strictement inférieure au seuil.
- `.FICHIER.TAILLE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .FICHIER > .TAILLE — Valeur inférieure ou égale au seuil.
- `.FICHIER.TAILLE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .FICHIER > .TAILLE — Texte attendu au début.
- `.FICHIER.TAILLE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .TAILLE > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .TAILLE > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .FICHIER > .TAILLE — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.TAILLE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .TAILLE > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .TAILLE > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .FICHIER > .TAILLE — Texte dont la présence est requise.
- `.FICHIER.TAILLE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .TAILLE > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .TAILLE > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .FICHIER > .TAILLE — Motif à rechercher.
- `.FICHIER.DATE_CREATION` — Syntaxe · `.DATE_CREATION:` (retrait de 8 espaces) — date de création — IMAGE > .FICHIER — Date et heure de création.
- `.FICHIER.DATE_CREATION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — date de création — IMAGE > .FICHIER > .DATE_CREATION — Valeur exactement égale à celle indiquée.
- `.FICHIER.DATE_CREATION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — date de création — IMAGE > .FICHIER > .DATE_CREATION — Valeur différente de celle indiquée.
- `.FICHIER.DATE_CREATION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — date de création — IMAGE > .FICHIER > .DATE_CREATION — Valeur strictement supérieure au seuil.
- `.FICHIER.DATE_CREATION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — date de création — IMAGE > .FICHIER > .DATE_CREATION — Valeur supérieure ou égale au seuil.
- `.FICHIER.DATE_CREATION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — date de création — IMAGE > .FICHIER > .DATE_CREATION — Valeur strictement inférieure au seuil.
- `.FICHIER.DATE_CREATION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — date de création — IMAGE > .FICHIER > .DATE_CREATION — Valeur inférieure ou égale au seuil.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — date de création — IMAGE > .FICHIER > .DATE_CREATION — Texte attendu au début.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .DATE_CREATION > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DATE_CREATION > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — date de création — IMAGE > .FICHIER > .DATE_CREATION — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.DATE_CREATION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .DATE_CREATION > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DATE_CREATION > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — date de création — IMAGE > .FICHIER > .DATE_CREATION — Texte dont la présence est requise.
- `.FICHIER.DATE_CREATION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .FICHIER > .DATE_CREATION > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DATE_CREATION > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — date de création — IMAGE > .FICHIER > .DATE_CREATION — Motif à rechercher.
- `.FICHIER.DIMENSIONS` — Syntaxe · `.DIMENSIONS:` (retrait de 8 espaces) — DIMENSIONS — IMAGE > .FICHIER — Dimensions de l’image.
- `.FICHIER.DIMENSIONS.LARGEUR` — Syntaxe · `.LARGEUR:` (retrait de 12 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS — Largeur en pixels.
- `.FICHIER.DIMENSIONS.LARGEUR.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR — Valeur exactement égale à celle indiquée.
- `.FICHIER.DIMENSIONS.LARGEUR.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR — Valeur différente de celle indiquée.
- `.FICHIER.DIMENSIONS.LARGEUR.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR — Valeur strictement supérieure au seuil.
- `.FICHIER.DIMENSIONS.LARGEUR.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR — Valeur supérieure ou égale au seuil.
- `.FICHIER.DIMENSIONS.LARGEUR.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR — Valeur strictement inférieure au seuil.
- `.FICHIER.DIMENSIONS.LARGEUR.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR — Valeur inférieure ou égale au seuil.
- `.FICHIER.DIMENSIONS.LARGEUR.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR — Texte attendu au début.
- `.FICHIER.DIMENSIONS.LARGEUR.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — bloc indenté — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DIMENSIONS.LARGEUR.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DIMENSIONS.LARGEUR.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.DIMENSIONS.LARGEUR.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — bloc indenté — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DIMENSIONS.LARGEUR.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DIMENSIONS.LARGEUR.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR — Texte dont la présence est requise.
- `.FICHIER.DIMENSIONS.LARGEUR.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — bloc indenté — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DIMENSIONS.LARGEUR.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DIMENSIONS.LARGEUR.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .LARGEUR — Motif à rechercher.
- `.FICHIER.DIMENSIONS.HAUTEUR` — Syntaxe · `.HAUTEUR:` (retrait de 12 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS — Hauteur en pixels.
- `.FICHIER.DIMENSIONS.HAUTEUR.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR — Valeur exactement égale à celle indiquée.
- `.FICHIER.DIMENSIONS.HAUTEUR.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR — Valeur différente de celle indiquée.
- `.FICHIER.DIMENSIONS.HAUTEUR.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR — Valeur strictement supérieure au seuil.
- `.FICHIER.DIMENSIONS.HAUTEUR.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR — Valeur supérieure ou égale au seuil.
- `.FICHIER.DIMENSIONS.HAUTEUR.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR — Valeur strictement inférieure au seuil.
- `.FICHIER.DIMENSIONS.HAUTEUR.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR — Valeur inférieure ou égale au seuil.
- `.FICHIER.DIMENSIONS.HAUTEUR.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR — Texte attendu au début.
- `.FICHIER.DIMENSIONS.HAUTEUR.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — bloc indenté — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DIMENSIONS.HAUTEUR.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DIMENSIONS.HAUTEUR.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.DIMENSIONS.HAUTEUR.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — bloc indenté — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DIMENSIONS.HAUTEUR.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DIMENSIONS.HAUTEUR.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR — Texte dont la présence est requise.
- `.FICHIER.DIMENSIONS.HAUTEUR.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — bloc indenté — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DIMENSIONS.HAUTEUR.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DIMENSIONS.HAUTEUR.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .HAUTEUR — Motif à rechercher.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS` — Syntaxe · `.NOMBRE_PIXELS:` (retrait de 12 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS — Nombre total de pixels.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS — Valeur exactement égale à celle indiquée.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS — Valeur différente de celle indiquée.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS — Valeur strictement supérieure au seuil.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS — Valeur supérieure ou égale au seuil.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS — Valeur strictement inférieure au seuil.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS — Valeur inférieure ou égale au seuil.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS — Texte attendu au début.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — bloc indenté — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — bloc indenté — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS — Texte dont la présence est requise.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 20 espaces) — bloc indenté — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 24 espaces) — type non précisé par le catalogue — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DIMENSIONS.NOMBRE_PIXELS.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 16 espaces) — entier — IMAGE > .FICHIER > .DIMENSIONS > .NOMBRE_PIXELS — Motif à rechercher.
- `.DESTINATION` — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — chemin d'un dossier entre guillemets — IMAGE — Dossier racine.
- `.CRITERES` — Syntaxe · `.CRITERES:` (retrait de 4 espaces) — bloc indenté (pas de valeur sur cette ligne) — IMAGE — Filtre les résultats. Placez exactement une CONDITION ou un groupe TOUTES, AU_MOINS_UNE ou NON sous ce bloc.
- `.CRITERES.CONDITION`[] — Syntaxe · `.CONDITION:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — IMAGE > .CRITERES — Choisissez un seul sélecteur. Avec CHAMPS, placez l’opérateur sous la propriété choisie. Avec CHAMP, placez un seul opérateur au même niveau.
- `.CRITERES.CONDITION.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION — Nom de la propriété à comparer dans la forme courte du test, par exemple FILENAME ou SIZE.
- `.CRITERES.CONDITION.CHAMPS` — Syntaxe · `.CHAMPS:` (retrait de 12 espaces) — bloc indenté (pas de valeur sur cette ligne) — IMAGE > .CRITERES > .CONDITION — Choisit la propriété à comparer : placez son opérateur sous le nom de la propriété.
- `.CRITERES.CONDITION.CHAMPS.TYPE` — Syntaxe · `.TYPE:` (retrait de 16 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER · bloc de comparaison indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS — Compare la catégorie détectée à partir du type de média du fichier : IMAGE, VIDEO ou FICHIER.
- `.CRITERES.CONDITION.CHAMPS.TYPE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.NOM` — Syntaxe · `.NOM:` (retrait de 16 espaces) — texte entre guillemets · bloc de comparaison indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS — Compare le nom complet du fichier, extension comprise (par exemple large.txt).
- `.CRITERES.CONDITION.CHAMPS.NOM.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — texte entre guillemets — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — texte entre guillemets — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — texte entre guillemets — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER:` (retrait de 16 espaces) — texte entre guillemets · bloc de comparaison indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS — Compare le nom du fichier sans son extension (par exemple large pour large.txt).
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — texte entre guillemets — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — texte entre guillemets — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — texte entre guillemets — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION` — Syntaxe · `.EXTENSION:` (retrait de 16 espaces) — extension, par exemple txt · bloc de comparaison indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS — Compare l’extension sans le point, par exemple txt. Les tests d’égalité ignorent la casse.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — extension, par exemple txt — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — extension, par exemple txt — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — extension, par exemple txt — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER:` (retrait de 16 espaces) — chemin d'un fichier entre guillemets · bloc de comparaison indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS — Compare le chemin complet du fichier.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.TAILLE` — Syntaxe · `.TAILLE:` (retrait de 16 espaces) — taille de fichier : entier en octets, par exemple 3 · bloc de comparaison indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS — Compare la taille du fichier. Un entier sans unité représente un nombre d'octets.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Vérifie le début du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Vérifie que le texte contient la valeur indiquée. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Compare le texte à une expression régulière. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION` — Syntaxe · `.DATE_CREATION:` (retrait de 16 espaces) — date de création · bloc de comparaison indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS — Compare la date de création du fichier lorsqu’elle est disponible, sous la forme textuelle ISO AAAA-MM-JJTHH:MM:SS.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — date de création — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — date de création — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — date de création — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS` — Syntaxe · `.DIMENSIONS:` (retrait de 16 espaces) — DIMENSIONS · bloc de comparaison indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS — Ouvre le groupe de mesures d'une image : largeur, hauteur ou nombre de pixels.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR` — Syntaxe · `.LARGEUR:` (retrait de 20 espaces) — entier · bloc de comparaison indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS — Compare la largeur de l'image en pixels.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR — Vérifie le début du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 28 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 32 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 28 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 32 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR — Vérifie que le texte contient la valeur indiquée. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 28 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 32 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.LARGEUR.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .LARGEUR — Compare le texte à une expression régulière. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR` — Syntaxe · `.HAUTEUR:` (retrait de 20 espaces) — entier · bloc de comparaison indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS — Compare la hauteur de l'image en pixels.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR — Vérifie le début du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 28 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 32 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 28 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 32 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR — Vérifie que le texte contient la valeur indiquée. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 28 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 32 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.HAUTEUR.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .HAUTEUR — Compare le texte à une expression régulière. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS` — Syntaxe · `.NOMBRE_PIXELS:` (retrait de 20 espaces) — entier · bloc de comparaison indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS — Compare le produit de la largeur et de la hauteur de l'image.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 24 espaces) — entier — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS — Vérifie le début du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 28 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 32 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 28 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 32 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS — Vérifie que le texte contient la valeur indiquée. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 28 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 32 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DIMENSIONS.NOMBRE_PIXELS.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 24 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION > .CHAMPS > .DIMENSIONS > .NOMBRE_PIXELS — Compare le texte à une expression régulière. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.VALEUR` — Syntaxe · `.VALEUR: valeur` (retrait de 12 espaces) — non accepté dans ce contexte — IMAGE > .CRITERES > .CONDITION — Valeur à comparer, littérale ou issue d’une variable %NOM. Ajoutez exactement un opérateur au même niveau. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CRITERES.CONDITION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION — Vérifie le début du texte.
- `.CRITERES.CONDITION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — IMAGE > .CRITERES > .CONDITION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — IMAGE > .CRITERES > .CONDITION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — IMAGE > .CRITERES > .CONDITION — Compare le texte à une expression régulière.
- `.CRITERES.TOUTES`[]… — Syntaxe · `.TOUTES:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — IMAGE > .CRITERES — Valide le groupe seulement si tous ses tests et sous-groupes réussissent. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.CRITERES.AU_MOINS_UNE`[]… — Syntaxe · `.AU_MOINS_UNE:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — IMAGE > .CRITERES — Valide le groupe dès qu'un de ses tests ou sous-groupes réussit. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.CRITERES.NON`[]… — Syntaxe · `.NON:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — IMAGE > .CRITERES — Inverse le résultat de l’unique condition ou groupe placé sous ce bloc. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — IMAGE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — IMAGE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`, `CONSOLE_ACTIF`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — IMAGE > .RETOUR — Nom à donner au résultat pour le réutiliser.
- `.RETOUR.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — IMAGE > .RETOUR — Champ à lire, FILEPATH par défaut.
- `.EXTENSION` — Syntaxe · `.EXTENSION: valeur` (retrait de 4 espaces) — extension, par exemple txt — IMAGE — Extension de fichier à retenir.
- `.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — IMAGE — Chemin de fichier.
- `.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER: valeur` (retrait de 4 espaces) — texte entre guillemets — IMAGE — Nom du fichier.

Effets · Parcourir les images du dossier choisi

JSON · `array[string]`

Pipeline · `— → array[string]`

## IMPORTER · experimental

Importer des fonctions et classes Python locales.

Script → `ANY`

Graphies · `IMPORTER`

### Syntaxe de script

```fauja
IMPORTER:
    .FICHIER_MODULE: valeur  # obligatoire
    .FONCTION: valeur
    .NOM: valeur
    .CLASSE: valeur
    .METHODES:
        .FONCTION: valeur
        .PARAMETRES:  # groupe récursif
    .PARAMETRES:  # groupe récursif
```

Attributs

- `.FICHIER_MODULE`* — Syntaxe · `.FICHIER_MODULE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — IMPORTER — Module Python local à importer.
- `.FONCTION` — Syntaxe · `.FONCTION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — IMPORTER — Nom de la fonction à importer.
- `.NOM` — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — IMPORTER — Nom à utiliser dans le script.
- `.CLASSE` — Syntaxe · `.CLASSE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — IMPORTER — Classe Python à instancier.
- `.METHODES` — Syntaxe · `.METHODES:` (retrait de 4 espaces) — bloc indenté — IMPORTER — Méthodes à rendre disponibles.
- `.METHODES.FONCTION` — Syntaxe · `.FONCTION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — IMPORTER > .METHODES — Nom de la fonction à importer.
- `.METHODES.PARAMETRES`… — Syntaxe · `.PARAMETRES:` (retrait de 8 espaces) — type non précisé par le catalogue — IMPORTER > .METHODES — Paramètres de la fonction.
- `.PARAMETRES`… — Syntaxe · `.PARAMETRES:` (retrait de 4 espaces) — type non précisé par le catalogue — IMPORTER — Paramètres de la fonction.

Effets · Charger du code Python local avec les droits du compte

## INSPECTER · experimental

Consulter les détails d’un résultat géographique.

Script → `ANY`

Graphies · `INSPECTER`

### Syntaxe de script

```fauja
INSPECTER:
    .SOURCE: valeur
    .DONNEES:
        .SUJET: valeur
        .VILLE: valeur
        .FORMAT: valeur
        .DEPARTEMENT: valeur
        .REGION: valeur
        .ANNEE: valeur
        .PAGE: valeur
        .PRODUCTEUR: valeur
        .LICENCE: valeur
        .ETIQUETTE: valeur
    .GEOJSON: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — INSPECTER — MapChecker · source.
- `.DONNEES` — Syntaxe · `.DONNEES:` (retrait de 4 espaces) — bloc indenté — INSPECTER — Graphies : `.DATA` — MapChecker · data.
- `.DONNEES.SUJET` — Syntaxe · `.SUJET: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .DONNEES — MapChecker · sujet.
- `.DONNEES.VILLE` — Syntaxe · `.VILLE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .DONNEES — MapChecker · ville.
- `.DONNEES.FORMAT` — Syntaxe · `.FORMAT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .DONNEES — MapChecker · format.
- `.DONNEES.DEPARTEMENT` — Syntaxe · `.DEPARTEMENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .DONNEES — MapChecker · departement.
- `.DONNEES.REGION` — Syntaxe · `.REGION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .DONNEES — MapChecker · region.
- `.DONNEES.ANNEE` — Syntaxe · `.ANNEE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .DONNEES — MapChecker · annee.
- `.DONNEES.PAGE` — Syntaxe · `.PAGE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .DONNEES — MapChecker · page.
- `.DONNEES.PRODUCTEUR` — Syntaxe · `.PRODUCTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .DONNEES — MapChecker · producteur.
- `.DONNEES.LICENCE` — Syntaxe · `.LICENCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .DONNEES — MapChecker · licence.
- `.DONNEES.ETIQUETTE` — Syntaxe · `.ETIQUETTE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .DONNEES — Graphies : `.TAG` — MapChecker · tag.
- `.GEOJSON` — Syntaxe · `.GEOJSON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — INSPECTER — MapChecker · geojson.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — INSPECTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — INSPECTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## ISOCHRONE · experimental

Calculer la zone accessible dans un temps donné.

Script → `ANY`

Graphies · `ISOCHRONE`

### Syntaxe de script

```fauja
ISOCHRONE:
    .DE:
        .NOM: valeur
        .LATITUDE: valeur
        .LONGITUDE: valeur
    .MODE: valeur
    .DUREE: valeur
    .CARTE:
        .SOURCE: valeur
        .MODE: valeur
        .ALLER: valeur
        .VUE: valeur
        .ALTITUDE: valeur
        .ORIENTATION: valeur
        .REVENIR: valeur
        .COUCHES: valeur
        .AJOUTER:
            .NOM: valeur
            .MODELE: valeur
        .NOM: valeur
        .COUCHE: valeur
        .MODELE: valeur
        .HAUTEUR: valeur
        .COULEUR: valeur
        .MASQUER: valeur
        .AFFICHER: valeur
        .ISOLER: valeur
        .RETIRER: valeur
        .VIDER: valeur
        .OPACITE: valeur
        .CACHE: valeur
        .PRECACHER: valeur
        .RAYON: valeur
        .PERMANENT: valeur
        .SURVOLER: valeur
        .VITESSE: valeur
        .ACTUALISER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.DE` — Syntaxe · `.DE:` (retrait de 4 espaces) — bloc indenté — ISOCHRONE — MapChecker · de.
- `.DE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .DE — MapChecker · nom.
- `.DE.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .DE — MapChecker · latitude.
- `.DE.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .DE — MapChecker · longitude.
- `.MODE` — Syntaxe · `.MODE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ISOCHRONE — MapChecker · mode.
- `.DUREE` — Syntaxe · `.DUREE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ISOCHRONE — MapChecker · duree.
- `.CARTE` — Syntaxe · `.CARTE:` (retrait de 4 espaces) — bloc indenté — ISOCHRONE — MapChecker · carte.
- `.CARTE.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · source.
- `.CARTE.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · mode.
- `.CARTE.ALLER` — Syntaxe · `.ALLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · aller.
- `.CARTE.VUE` — Syntaxe · `.VUE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · vue.
- `.CARTE.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · altitude.
- `.CARTE.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · orientation.
- `.CARTE.REVENIR` — Syntaxe · `.REVENIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · revenir.
- `.CARTE.COUCHES` — Syntaxe · `.COUCHES: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · couches.
- `.CARTE.AJOUTER` — Syntaxe · `.AJOUTER:` (retrait de 8 espaces) — bloc indenté — ISOCHRONE > .CARTE — MapChecker · ajouter.
- `.CARTE.AJOUTER.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE > .AJOUTER — MapChecker · nom.
- `.CARTE.AJOUTER.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE > .AJOUTER — MapChecker · modele.
- `.CARTE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · nom.
- `.CARTE.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · couche.
- `.CARTE.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · modele.
- `.CARTE.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · hauteur.
- `.CARTE.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · couleur.
- `.CARTE.MASQUER` — Syntaxe · `.MASQUER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · masquer.
- `.CARTE.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · afficher.
- `.CARTE.ISOLER` — Syntaxe · `.ISOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · isoler.
- `.CARTE.RETIRER` — Syntaxe · `.RETIRER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · retirer.
- `.CARTE.VIDER` — Syntaxe · `.VIDER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · vider.
- `.CARTE.OPACITE` — Syntaxe · `.OPACITE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · opacite.
- `.CARTE.CACHE` — Syntaxe · `.CACHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · cache.
- `.CARTE.PRECACHER` — Syntaxe · `.PRECACHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · precacher.
- `.CARTE.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · rayon.
- `.CARTE.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · permanent.
- `.CARTE.SURVOLER` — Syntaxe · `.SURVOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · survoler.
- `.CARTE.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · vitesse.
- `.CARTE.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .CARTE — MapChecker · actualiser.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — ISOCHRONE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ISOCHRONE > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## ITINERAIRE · experimental

Calculer un itinéraire entre plusieurs points.

Script → `ANY`

Graphies · `ITINERAIRE`

### Syntaxe de script

```fauja
ITINERAIRE:
    .DE:
        .NOM: valeur
        .LATITUDE: valeur
        .LONGITUDE: valeur
    .A:
        .NOM: valeur
        .LATITUDE: valeur
        .LONGITUDE: valeur
    .VIA:  # répétable selon le parent
        .NOM: valeur
        .LATITUDE: valeur
        .LONGITUDE: valeur
    .MODE: valeur
    .PROXIMITE:  # répétable selon le parent
        .TYPE: valeur
        .COUCHE: valeur
        .RAYON: valeur
    .CARTE:
        .SOURCE: valeur
        .MODE: valeur
        .ALLER: valeur
        .VUE: valeur
        .ALTITUDE: valeur
        .ORIENTATION: valeur
        .REVENIR: valeur
        .COUCHES: valeur
        .AJOUTER:
            .NOM: valeur
            .MODELE: valeur
        .NOM: valeur
        .COUCHE: valeur
        .MODELE: valeur
        .HAUTEUR: valeur
        .COULEUR: valeur
        .MASQUER: valeur
        .AFFICHER: valeur
        .ISOLER: valeur
        .RETIRER: valeur
        .VIDER: valeur
        .OPACITE: valeur
        .CACHE: valeur
        .PRECACHER: valeur
        .RAYON: valeur
        .PERMANENT: valeur
        .SURVOLER: valeur
        .VITESSE: valeur
        .ACTUALISER: valeur
    .EVITER:
        .OPTION: valeur  # répétable selon le parent
    .OPTIMISER: valeur
    .ALTERNATIVES: valeur
    .HEURE: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.DE` — Syntaxe · `.DE:` (retrait de 4 espaces) — bloc indenté — ITINERAIRE — MapChecker · de.
- `.DE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .DE — MapChecker · nom.
- `.DE.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .DE — MapChecker · latitude.
- `.DE.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .DE — MapChecker · longitude.
- `.A` — Syntaxe · `.A:` (retrait de 4 espaces) — bloc indenté — ITINERAIRE — MapChecker · a.
- `.A.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .A — MapChecker · nom.
- `.A.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .A — MapChecker · latitude.
- `.A.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .A — MapChecker · longitude.
- `.VIA`[] — Syntaxe · `.VIA:` (retrait de 4 espaces) — bloc indenté — ITINERAIRE — MapChecker · via.
- `.VIA.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .VIA — MapChecker · nom.
- `.VIA.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .VIA — MapChecker · latitude.
- `.VIA.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .VIA — MapChecker · longitude.
- `.MODE` — Syntaxe · `.MODE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ITINERAIRE — MapChecker · mode.
- `.PROXIMITE`[] — Syntaxe · `.PROXIMITE:` (retrait de 4 espaces) — bloc indenté — ITINERAIRE — MapChecker · proximite.
- `.PROXIMITE.TYPE` — Syntaxe · `.TYPE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .PROXIMITE — MapChecker · type.
- `.PROXIMITE.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .PROXIMITE — MapChecker · couche.
- `.PROXIMITE.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .PROXIMITE — MapChecker · rayon.
- `.CARTE` — Syntaxe · `.CARTE:` (retrait de 4 espaces) — bloc indenté — ITINERAIRE — MapChecker · carte.
- `.CARTE.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · source.
- `.CARTE.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · mode.
- `.CARTE.ALLER` — Syntaxe · `.ALLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · aller.
- `.CARTE.VUE` — Syntaxe · `.VUE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · vue.
- `.CARTE.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · altitude.
- `.CARTE.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · orientation.
- `.CARTE.REVENIR` — Syntaxe · `.REVENIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · revenir.
- `.CARTE.COUCHES` — Syntaxe · `.COUCHES: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · couches.
- `.CARTE.AJOUTER` — Syntaxe · `.AJOUTER:` (retrait de 8 espaces) — bloc indenté — ITINERAIRE > .CARTE — MapChecker · ajouter.
- `.CARTE.AJOUTER.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE > .AJOUTER — MapChecker · nom.
- `.CARTE.AJOUTER.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE > .AJOUTER — MapChecker · modele.
- `.CARTE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · nom.
- `.CARTE.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · couche.
- `.CARTE.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · modele.
- `.CARTE.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · hauteur.
- `.CARTE.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · couleur.
- `.CARTE.MASQUER` — Syntaxe · `.MASQUER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · masquer.
- `.CARTE.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · afficher.
- `.CARTE.ISOLER` — Syntaxe · `.ISOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · isoler.
- `.CARTE.RETIRER` — Syntaxe · `.RETIRER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · retirer.
- `.CARTE.VIDER` — Syntaxe · `.VIDER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · vider.
- `.CARTE.OPACITE` — Syntaxe · `.OPACITE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · opacite.
- `.CARTE.CACHE` — Syntaxe · `.CACHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · cache.
- `.CARTE.PRECACHER` — Syntaxe · `.PRECACHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · precacher.
- `.CARTE.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · rayon.
- `.CARTE.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · permanent.
- `.CARTE.SURVOLER` — Syntaxe · `.SURVOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · survoler.
- `.CARTE.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · vitesse.
- `.CARTE.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .CARTE — MapChecker · actualiser.
- `.EVITER` — Syntaxe · `.EVITER:` (retrait de 4 espaces) — bloc indenté — ITINERAIRE — MapChecker · eviter.
- `.EVITER.OPTION`[] — Syntaxe · `.OPTION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .EVITER — MapChecker · option.
- `.OPTIMISER` — Syntaxe · `.OPTIMISER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ITINERAIRE — MapChecker · optimiser.
- `.ALTERNATIVES` — Syntaxe · `.ALTERNATIVES: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ITINERAIRE — MapChecker · alternatives.
- `.HEURE` — Syntaxe · `.HEURE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ITINERAIRE — MapChecker · heure.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — ITINERAIRE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ITINERAIRE > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## LECTURE · experimental

Lire un texte ou préparer ses fichiers WAV.

Script · Commande courte et Modux → `ANY`

Graphies · `LECTURE`

### Syntaxe de script

```fauja
LECTURE:
    .VOIX: valeur
    .TEXTE_A_LIRE: valeur
    .LISTER_PHRASES: valeur
    .COUVERTURE: valeur
    .PHRASES: valeur
    .MODE: valeur
    .EXAGERATION: valeur
    .POIDS_CFG: valeur
    .LIMITE: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.VOIX` — Syntaxe · `.VOIX: valeur` (retrait de 4 espaces) — texte entre guillemets — LECTURE — Nom de la voix.
- `.TEXTE_A_LIRE` — Syntaxe · `.TEXTE_A_LIRE: valeur` (retrait de 4 espaces) — PATH — LECTURE — Fichier texte ou dossier pour PREPARER.
- `.LISTER_PHRASES` — Syntaxe · `.LISTER_PHRASES: valeur` (retrait de 4 espaces) — texte entre guillemets — LECTURE — Toutes, titre, phrase exacte ou motif avec astérisque.
- `.COUVERTURE` — Syntaxe · `.COUVERTURE: valeur` (retrait de 4 espaces) — texte entre guillemets — LECTURE — MODUX, INTEGRALE, TOUTES_LES_VOIX ou une voix.
- `.PHRASES` — Syntaxe · `.PHRASES: valeur` (retrait de 4 espaces) — ARRAY — LECTURE — Liste de textes transmise par LISTER.
- `.MODE` — Syntaxe · `.MODE: valeur` (retrait de 4 espaces) — texte entre guillemets — LECTURE (`JOUER`, `PREPARER`, `AUTO`, `BANQUE`) — Action de lecture.
- `.EXAGERATION` — Syntaxe · `.EXAGERATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — LECTURE — Nombre ou liste de nombres en mode AUTO.
- `.POIDS_CFG` — Syntaxe · `.POIDS_CFG: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — LECTURE — Nombre ou liste de nombres en mode AUTO.
- `.LIMITE` — Syntaxe · `.LIMITE: valeur` (retrait de 4 espaces) — entier — LECTURE — Nombre maximal de phrases en mode BANQUE.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — LECTURE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — LECTURE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — LECTURE > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Lire un document avec la voix choisie / Préparer les WAV sur demande

JSON · `any`

La lecture renvoie un message et la préparation une liste de chemins audio.

Pipeline · `array[string] → string`

## LEN · stable

Longueur d'un texte ou d'une liste.

Script · Commande courte et Modux → `INTEGER`

Graphies · `LEN`, `LONGUEUR`, `COMPTER`

### Syntaxe de script

```fauja
LEN:
    .VALEUR: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
LEN:
    .VALEUR: "abc"
```

Modux — `LEN VALEUR="abc"`

Attributs

- `.VALEUR`* — Syntaxe · `.VALEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — LEN — Texte ou liste à mesurer.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — LEN — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — LEN > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — LEN > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `integer`

Pipeline · `string / array[string] → integer`

## LISTER · experimental

Lister les phrases du catalogue audio.

Script · Commande courte et Modux → `ARRAY`

Graphies · `LISTER`

### Syntaxe de script

```fauja
LISTER:
    .TYPE: valeur  # obligatoire
    .VOIX: valeur
    .ETAT: valeur
    .LISTER_PHRASES: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.TYPE`* — Syntaxe · `.TYPE: valeur` (retrait de 4 espaces) — texte entre guillemets — LISTER (`PHRASES_AUDIO`, `VOIX`) — Type de contenu.
- `.VOIX` — Syntaxe · `.VOIX: valeur` (retrait de 4 espaces) — texte entre guillemets — LISTER — Filtrer par voix.
- `.ETAT` — Syntaxe · `.ETAT: valeur` (retrait de 4 espaces) — texte entre guillemets — LISTER — État technique des phrases.
- `.LISTER_PHRASES` — Syntaxe · `.LISTER_PHRASES: valeur` (retrait de 4 espaces) — texte entre guillemets — LISTER — Toutes, titre, phrase exacte ou motif avec astérisque.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — LISTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — LISTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — LISTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `array[string]`

Pipeline · `— → array[string]`

## CHARGER · experimental

Charger une image.

Catalogue → `ANY`

Graphies · `CHARGER`

### Syntaxe déclarée (catalogue)

```fauja
CHARGER:
    .CHEMIN_FICHIER: valeur  # obligatoire
    .ACTION: valeur
    .MODE: valeur
```

Non implémenté dans les scripts.

Attributs

- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — CHARGER — Chemin du fichier ciblé.
- `.ACTION` — Syntaxe · `.ACTION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CHARGER — Action à appliquer.
- `.MODE` — Syntaxe · `.MODE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CHARGER — Mode de traitement.

## BOUCLE · experimental

Répéter un bloc.

Catalogue → `ANY`

Graphies · `BOUCLE`

### Syntaxe déclarée (catalogue)

```fauja
BOUCLE:
    .LISTE: valeur  # obligatoire
    .NOM_ELEMENT: valeur  # obligatoire
    .DEBUT_BOUCLE: valeur  # obligatoire
    .FIN_BOUCLE: valeur
```

Non implémenté dans les scripts.

Attributs

- `.LISTE`* — Syntaxe · `.LISTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — BOUCLE — Liste des éléments à parcourir.
- `.NOM_ELEMENT`* — Syntaxe · `.NOM_ELEMENT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — BOUCLE — Nom donné à l'élément courant.
- `.DEBUT_BOUCLE`* — Syntaxe · `.DEBUT_BOUCLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — BOUCLE — Bloc répété pour chaque élément.
- `.FIN_BOUCLE` — Syntaxe · `.FIN_BOUCLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — BOUCLE — Fin de boucle.

## MINUSCULE · stable

Mettre en minuscules.

Script · Commande courte et Modux · Android → `STRING`

Graphies · `MINUSCULE`

### Syntaxe de script

```fauja
MINUSCULE:
    .TEXTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
MINUSCULE:
    .TEXTE: "Bonjour Ada"
```

Modux — `MINUSCULE TEXTE="Bonjour Ada"`

Attributs

- `.TEXTE`* — Syntaxe · `.TEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — MINUSCULE — Graphies : `.TEXTE_ATTR` — Texte à transformer.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — MINUSCULE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MINUSCULE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MINUSCULE > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `string`

Pipeline · `string → string`

## MAX · stable

Plus grand nombre.

Script · Commande courte et Modux → `NUMBER`

Graphies · `MAX`, `MAXIMUM`

### Syntaxe de script

```fauja
MAX:
    .LISTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
MAX:
    .LISTE: [1, 2, 3]
```

Modux — `MAX LISTE=[1, 2, 3]`

Attributs

- `.LISTE`* — Syntaxe · `.LISTE: valeur` (retrait de 4 espaces) — ARRAY — MAX — Liste de nombres.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — MAX — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MAX > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MAX > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `number`

Pipeline · `— → number`

## MICRO · experimental

Enregistrer le micro, éventuellement cloner et lire une phrase.

Script → `ANY`

Graphies · `MICRO`

### Syntaxe de script

```fauja
MICRO:
    .DUREE: valeur
    .NOM_VOIX: valeur
    .TEXTE_A_LIRE: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.DUREE` — Syntaxe · `.DUREE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MICRO — 1 à 120 secondes.
- `.NOM_VOIX` — Syntaxe · `.NOM_VOIX: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MICRO — Voix locale à créer ou remplacer.
- `.TEXTE_A_LIRE` — Syntaxe · `.TEXTE_A_LIRE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MICRO — Phrase à lire après le clonage.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — MICRO — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MICRO > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MICRO > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Enregistrer le microphone et, sur demande, remplacer une voix locale et lire un texte

## MIGRER · experimental

Proposer la migration d'un script sans modifier le fichier.

Script → `STRING`

Graphies · `MIGRER`

### Syntaxe de script

```fauja
MIGRER:
    .CHEMIN_FICHIER: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — MIGRER — Script FAUJA local.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — MIGRER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MIGRER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MIGRER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Proposer la migration d'un script sans modifier le fichier

## MIN · stable

Plus petit nombre.

Script · Commande courte et Modux → `NUMBER`

Graphies · `MIN`, `MINIMUM`

### Syntaxe de script

```fauja
MIN:
    .LISTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
MIN:
    .LISTE: [1, 2, 3]
```

Modux — `MIN LISTE=[1, 2, 3]`

Attributs

- `.LISTE`* — Syntaxe · `.LISTE: valeur` (retrait de 4 espaces) — ARRAY — MIN — Liste de nombres.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — MIN — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MIN > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MIN > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `number`

Pipeline · `— → number`

## MODIFIER · experimental

Modifier un texte ou une image et enregistrer le résultat.

Script · Commande courte et Modux → `STRING`

Graphies · `MODIFIER`

### Syntaxe de script

```fauja
MODIFIER:
    .TYPE: valeur  # obligatoire
    .CHEMIN_FICHIER: valeur  # obligatoire
    .SOURCE: valeur
    .ACTION:
        .FLOU:  # répétable selon le parent
            .RAYON: valeur
        .REDIMENSIONNER: valeur  # répétable selon le parent
        .CONVERTIR: valeur  # répétable selon le parent
        .POINTS_DE_REPERE: valeur  # répétable selon le parent
        .REMPLACER:  # répétable selon le parent
            .CHERCHER_TEXTE: valeur
            .TEXTE: valeur
        .NIVEAUX_GRIS: valeur  # répétable selon le parent
        .CONTOURS: valeur  # répétable selon le parent
        .TOURNER: valeur  # répétable selon le parent
        .ANNOTER: valeur  # répétable selon le parent
        .DEFINIR: valeur  # répétable selon le parent
        .AJOUTER: valeur  # répétable selon le parent
        .EXTRAIRE_AUDIO: valeur  # répétable selon le parent
    .TEXTE: valeur
    .CHERCHER_TEXTE: valeur
    .LARGEUR: valeur
    .HAUTEUR: valeur
    .COULEUR: valeur
    .RAYON: valeur
    .ANGLE: valeur
    .ANNOTATION: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.TYPE`* — Syntaxe · `.TYPE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MODIFIER (`TEXTE`, `IMAGE`, `VIDEO`) — Type du fichier.
- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — MODIFIER — Chemin de sortie.
- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — MODIFIER — Fichier source facultatif pour une copie.
- `.ACTION` — Syntaxe · `.ACTION:` (retrait de 4 espaces) — bloc indenté — MODIFIER — Actions ordonnées : .BLUR, .RESIZE, .CONVERT, .LANDMARKS….
- `.ACTION.FLOU`[] — Syntaxe · `.FLOU:` (retrait de 8 espaces) — bloc indenté — MODIFIER > .ACTION — Flou gaussien.
- `.ACTION.FLOU.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION > .FLOU — Rayon du flou.
- `.ACTION.REDIMENSIONNER`[] — Syntaxe · `.REDIMENSIONNER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION — Redimensionner : largeur,hauteur.
- `.ACTION.CONVERTIR`[] — Syntaxe · `.CONVERTIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION — Convertir l'espace colorimétrique : RGB2GRAY ou GRAY2RGB.
- `.ACTION.POINTS_DE_REPERE`[] — Syntaxe · `.POINTS_DE_REPERE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION — Graphies : `.LANDMARK` — Calque de landmarks fourni par BodyPoseReco.
- `.ACTION.REMPLACER`[] — Syntaxe · `.REMPLACER:` (retrait de 8 espaces) — bloc indenté — MODIFIER > .ACTION — Remplacer le texte cherché.
- `.ACTION.REMPLACER.CHERCHER_TEXTE` — Syntaxe · `.CHERCHER_TEXTE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION > .REMPLACER — Texte à rechercher.
- `.ACTION.REMPLACER.TEXTE` — Syntaxe · `.TEXTE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION > .REMPLACER — Graphies : `.TEXTE_ATTR` — Texte à traiter.
- `.ACTION.NIVEAUX_GRIS`[] — Syntaxe · `.NIVEAUX_GRIS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION — Convertir l’image en niveaux de gris.
- `.ACTION.CONTOURS`[] — Syntaxe · `.CONTOURS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION — Faire ressortir les contours de l’image.
- `.ACTION.TOURNER`[] — Syntaxe · `.TOURNER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION — Faire pivoter l’image.
- `.ACTION.ANNOTER`[] — Syntaxe · `.ANNOTER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION — Ajouter une annotation à l’image.
- `.ACTION.DEFINIR`[] — Syntaxe · `.DEFINIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION — Définir une valeur.
- `.ACTION.AJOUTER`[] — Syntaxe · `.AJOUTER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION — Ajouter à la fin du contenu.
- `.ACTION.EXTRAIRE_AUDIO`[] — Syntaxe · `.EXTRAIRE_AUDIO: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .ACTION — Extraire la piste audio d’une vidéo.
- `.TEXTE` — Syntaxe · `.TEXTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MODIFIER — Graphies : `.TEXTE_ATTR` — Texte à écrire ou à insérer.
- `.CHERCHER_TEXTE` — Syntaxe · `.CHERCHER_TEXTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MODIFIER — Texte recherché pour REPLACE.
- `.LARGEUR` — Syntaxe · `.LARGEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MODIFIER — Largeur en pixels.
- `.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MODIFIER — Hauteur en pixels.
- `.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MODIFIER — Couleur de fond.
- `.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MODIFIER — Rayon du flou.
- `.ANGLE` — Syntaxe · `.ANGLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MODIFIER — Angle en degrés.
- `.ANNOTATION` — Syntaxe · `.ANNOTATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MODIFIER — Objet JSON d'annotation FiP.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — MODIFIER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODIFIER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Enregistrer un fichier modifié

JSON · `string`

## MODUX.COMMANDE · experimental

Rejouer une commande locale exportée depuis Modux.

Script → `ANY`

Graphies · `MODUX.COMMANDE`

### Syntaxe de script

```fauja
MODUX.COMMANDE:
    .SOURCE: valeur  # obligatoire
    .DOSSIER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — texte entre guillemets — MODUX.COMMANDE — Commande ou pipe exporté depuis Modux.
- `.DOSSIER` — Syntaxe · `.DOSSIER: valeur` (retrait de 4 espaces) — chemin d'un dossier entre guillemets — MODUX.COMMANDE — Dossier de travail de la commande.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — MODUX.COMMANDE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODUX.COMMANDE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MODUX.COMMANDE > .RETOUR — Nom à donner au résultat pour le réutiliser.

## MOTEUR_REGLES · experimental

Déclarer moteur_regles pour les déductions FAUJA.

Script · Modux interactif · Android en mémoire → `ANY`

Graphies · `MOTEUR_REGLES`

### Syntaxe de script

```fauja
MOTEUR_REGLES:
    .NOM: valeur  # obligatoire
    .PROPRIETAIRE: valeur
    .DUREE_VALIDITE: valeur
    .CONTEXTE: valeur
    .VERSION_REGLE: valeur
    .VERSION_LOGICIEL: valeur
    .EVALUATION: valeur  # répétable selon le parent
    .COMPILATION: valeur  # répétable selon le parent
    .CACHE: valeur  # répétable selon le parent
    .OPTIMISATION: valeur  # répétable selon le parent
    .TRAITEMENT: valeur  # répétable selon le parent
    .PERFORMANCES: valeur  # répétable selon le parent
    .RACCOURCIS: valeur  # répétable selon le parent
    .MUTUALISATION: valeur  # répétable selon le parent
    .DECIDEUR: valeur  # répétable selon le parent
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — texte entre guillemets — MOTEUR_REGLES — Nom de la règle ou de la décision.
- `.PROPRIETAIRE` — Syntaxe · `.PROPRIETAIRE: valeur` (retrait de 4 espaces) — texte entre guillemets — MOTEUR_REGLES — Owner.
- `.DUREE_VALIDITE` — Syntaxe · `.DUREE_VALIDITE: valeur` (retrait de 4 espaces) — texte entre guillemets — MOTEUR_REGLES — Lifetime.
- `.CONTEXTE` — Syntaxe · `.CONTEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — MOTEUR_REGLES — Context.
- `.VERSION_REGLE` — Syntaxe · `.VERSION_REGLE: valeur` (retrait de 4 espaces) — texte entre guillemets — MOTEUR_REGLES — Version rule.
- `.VERSION_LOGICIEL` — Syntaxe · `.VERSION_LOGICIEL: valeur` (retrait de 4 espaces) — texte entre guillemets — MOTEUR_REGLES — Version software.
- `.EVALUATION`[] — Syntaxe · `.EVALUATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MOTEUR_REGLES — Evaluation.
- `.COMPILATION`[] — Syntaxe · `.COMPILATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MOTEUR_REGLES — Compilation.
- `.CACHE`[] — Syntaxe · `.CACHE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MOTEUR_REGLES — Cache.
- `.OPTIMISATION`[] — Syntaxe · `.OPTIMISATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MOTEUR_REGLES — Optimisation.
- `.TRAITEMENT`[] — Syntaxe · `.TRAITEMENT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MOTEUR_REGLES — Traitement.
- `.PERFORMANCES`[] — Syntaxe · `.PERFORMANCES: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MOTEUR_REGLES — Performances.
- `.RACCOURCIS`[] — Syntaxe · `.RACCOURCIS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MOTEUR_REGLES — Raccourcis.
- `.MUTUALISATION`[] — Syntaxe · `.MUTUALISATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MOTEUR_REGLES — Mutualisation.
- `.DECIDEUR`[] — Syntaxe · `.DECIDEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — MOTEUR_REGLES — Decision maker.

Effets · Enregistrer la définition selon sa durée de vie

## DEPLACER · stable

Déplacer un fichier ou un dossier sans écrasement.

Script · Commande courte et Modux → `PATH`

Graphies · `DEPLACER`

### Syntaxe de script

```fauja
DEPLACER:
    .SOURCE: valeur  # obligatoire
    .DESTINATION: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
DEPLACER:
    .SOURCE: "note.txt"
    .DESTINATION: "copie.txt"
```

Modux — `DEPLACER SOURCE="note.txt" DESTINATION="copie.txt"`

Attributs

- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — PATH — DEPLACER — Chemin existant.
- `.DESTINATION`* — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — PATH — DEPLACER — Nouveau chemin.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — DEPLACER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — DEPLACER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — DEPLACER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Déplacer un fichier ou dossier sans écraser la destination

JSON · `string`

## OUVRIR · experimental

Ouvrir un fichier.

Catalogue → `ANY`

Graphies · `OUVRIR`

### Syntaxe déclarée (catalogue)

```fauja
OUVRIR:
    .CHEMIN_FICHIER: valeur  # obligatoire
    .ACTION: valeur
```

Non implémenté dans les scripts.

Attributs

- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — OUVRIR — Chemin du fichier ciblé.
- `.ACTION` — Syntaxe · `.ACTION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — OUVRIR — Action à appliquer.

## OPTIMISER · experimental

Mutualiser les calculs purs après preuve Lean.

Script → `STRING`

Graphies · `OPTIMISER`

### Syntaxe de script

```fauja
OPTIMISER:
    .CHEMIN_FICHIER: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — OPTIMISER — Script FAUJA local.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — OPTIMISER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — OPTIMISER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — OPTIMISER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Mutualiser les calculs purs après preuve Lean

## PRECACHER · experimental

Mettre les données de la carte en cache pour les réutiliser.

Script → `ANY`

Graphies · `PRECACHER`

### Syntaxe de script

```fauja
PRECACHER:
    .SOURCE: valeur
    .LIEU:
        .TYPE: valeur
        .NOM: valeur
        .LATITUDE: valeur
        .LONGITUDE: valeur
        .AUTOUR:
            .NOM: valeur
            .LATITUDE: valeur
            .LONGITUDE: valeur
        .RAYON: valeur
    .RAYON: valeur
    .PERMANENT: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — PRECACHER — MapChecker · source.
- `.LIEU` — Syntaxe · `.LIEU:` (retrait de 4 espaces) — bloc indenté — PRECACHER — MapChecker · lieu.
- `.LIEU.TYPE` — Syntaxe · `.TYPE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PRECACHER > .LIEU — MapChecker · type.
- `.LIEU.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PRECACHER > .LIEU — MapChecker · nom.
- `.LIEU.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PRECACHER > .LIEU — MapChecker · latitude.
- `.LIEU.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PRECACHER > .LIEU — MapChecker · longitude.
- `.LIEU.AUTOUR` — Syntaxe · `.AUTOUR:` (retrait de 8 espaces) — bloc indenté — PRECACHER > .LIEU — MapChecker · autour.
- `.LIEU.AUTOUR.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — PRECACHER > .LIEU > .AUTOUR — MapChecker · nom.
- `.LIEU.AUTOUR.LATITUDE` — Syntaxe · `.LATITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — PRECACHER > .LIEU > .AUTOUR — MapChecker · latitude.
- `.LIEU.AUTOUR.LONGITUDE` — Syntaxe · `.LONGITUDE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — PRECACHER > .LIEU > .AUTOUR — MapChecker · longitude.
- `.LIEU.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PRECACHER > .LIEU — MapChecker · rayon.
- `.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — PRECACHER — MapChecker · rayon.
- `.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — PRECACHER — MapChecker · permanent.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — PRECACHER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PRECACHER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PRECACHER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## ANALYSER_PERFORMANCES · experimental

Exécuter réellement le script et mesurer les instructions, effets inclus.

Script → `STRING`

Graphies · `ANALYSER_PERFORMANCES`

### Syntaxe de script

```fauja
ANALYSER_PERFORMANCES:
    .CHEMIN_FICHIER: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — ANALYSER_PERFORMANCES — Script FAUJA local.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — ANALYSER_PERFORMANCES — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ANALYSER_PERFORMANCES > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ANALYSER_PERFORMANCES > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Exécuter réellement le script et mesurer les instructions, effets inclus

## PROXIMITE · experimental

Repérer les éléments à proximité.

Script → `ANY`

Graphies · `PROXIMITE`

### Syntaxe de script

```fauja
PROXIMITE:
    .SOURCE: valeur
    .TYPE: valeur
    .RAYON: valeur
    .CARTE:
        .SOURCE: valeur
        .MODE: valeur
        .ALLER: valeur
        .VUE: valeur
        .ALTITUDE: valeur
        .ORIENTATION: valeur
        .REVENIR: valeur
        .COUCHES: valeur
        .AJOUTER:
            .NOM: valeur
            .MODELE: valeur
        .NOM: valeur
        .COUCHE: valeur
        .MODELE: valeur
        .HAUTEUR: valeur
        .COULEUR: valeur
        .MASQUER: valeur
        .AFFICHER: valeur
        .ISOLER: valeur
        .RETIRER: valeur
        .VIDER: valeur
        .OPACITE: valeur
        .CACHE: valeur
        .PRECACHER: valeur
        .RAYON: valeur
        .PERMANENT: valeur
        .SURVOLER: valeur
        .VITESSE: valeur
        .ACTUALISER: valeur
    .COUCHE: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — PROXIMITE — MapChecker · source.
- `.TYPE` — Syntaxe · `.TYPE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — PROXIMITE — MapChecker · type.
- `.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — PROXIMITE — MapChecker · rayon.
- `.CARTE` — Syntaxe · `.CARTE:` (retrait de 4 espaces) — bloc indenté — PROXIMITE — MapChecker · carte.
- `.CARTE.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · source.
- `.CARTE.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · mode.
- `.CARTE.ALLER` — Syntaxe · `.ALLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · aller.
- `.CARTE.VUE` — Syntaxe · `.VUE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · vue.
- `.CARTE.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · altitude.
- `.CARTE.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · orientation.
- `.CARTE.REVENIR` — Syntaxe · `.REVENIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · revenir.
- `.CARTE.COUCHES` — Syntaxe · `.COUCHES: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · couches.
- `.CARTE.AJOUTER` — Syntaxe · `.AJOUTER:` (retrait de 8 espaces) — bloc indenté — PROXIMITE > .CARTE — MapChecker · ajouter.
- `.CARTE.AJOUTER.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE > .AJOUTER — MapChecker · nom.
- `.CARTE.AJOUTER.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE > .AJOUTER — MapChecker · modele.
- `.CARTE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · nom.
- `.CARTE.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · couche.
- `.CARTE.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · modele.
- `.CARTE.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · hauteur.
- `.CARTE.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · couleur.
- `.CARTE.MASQUER` — Syntaxe · `.MASQUER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · masquer.
- `.CARTE.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · afficher.
- `.CARTE.ISOLER` — Syntaxe · `.ISOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · isoler.
- `.CARTE.RETIRER` — Syntaxe · `.RETIRER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · retirer.
- `.CARTE.VIDER` — Syntaxe · `.VIDER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · vider.
- `.CARTE.OPACITE` — Syntaxe · `.OPACITE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · opacite.
- `.CARTE.CACHE` — Syntaxe · `.CACHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · cache.
- `.CARTE.PRECACHER` — Syntaxe · `.PRECACHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · precacher.
- `.CARTE.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · rayon.
- `.CARTE.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · permanent.
- `.CARTE.SURVOLER` — Syntaxe · `.SURVOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · survoler.
- `.CARTE.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · vitesse.
- `.CARTE.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .CARTE — MapChecker · actualiser.
- `.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — PROXIMITE — MapChecker · couche.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — PROXIMITE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PROXIMITE > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## PYTHON · experimental

Filtrer des images avec une fonction Python locale (garder par défaut).

Script · Modux interactif → `ARRAY`

Graphies · `PYTHON`

### Syntaxe de script

```fauja
PYTHON:
    .SCRIPT: valeur  # obligatoire
    .SOURCE: valeur  # obligatoire
    .FONCTION: valeur
    .ENVIRONNEMENT: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
        .CHAMP: valeur
```

### Filtrer la galerie dans Modux

`IMAGE DESTINATION="photos" FICHIER EXTENSION="jpg" | PYTHON SCRIPT="filtre_paysage.py"`

La commande fournit la liste des chemins. Dans un script FAUJA, utilisez `.SOURCE: %IMAGE` après la recherche. Confirmez uniquement les scripts de confiance.

```python
def garder(image):
    return image.width > image.height
```

La fonction reçoit une image Pillow à la fois. `True` conserve son chemin dans la galerie. `False` l’écarte. Ajoutez `| COMPTER` pour obtenir le nombre de correspondances.

Attributs

- `.SCRIPT`* — Syntaxe · `.SCRIPT: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — PYTHON — Script Python local de confiance (.py).
- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — ARRAY — PYTHON — Liste de chemins fournie par la recherche.
- `.FONCTION` — Syntaxe · `.FONCTION: valeur` (retrait de 4 espaces) — texte entre guillemets — PYTHON — Fonction recevant une image Pillow et renvoyant un booléen.
- `.ENVIRONNEMENT` — Syntaxe · `.ENVIRONNEMENT: valeur` (retrait de 4 espaces) — chemin d'un dossier entre guillemets — PYTHON — Dossier du venv Python avec Pillow.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — PYTHON — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PYTHON > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`, `CONSOLE_ACTIF`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PYTHON > .RETOUR — Nom à donner au résultat pour le réutiliser.
- `.RETOUR.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — PYTHON > .RETOUR — Champ à lire, FILEPATH par défaut.

Effets · Exécuter le filtre Python local avec les droits du compte

Pipeline · `array[string] → array[string]`

## QUAND · experimental

Déclarer quand pour les déductions FAUJA.

Script · Modux interactif · Android en mémoire → `ANY`

Graphies · `QUAND`

### Syntaxe de script

```fauja
QUAND:
    .NOM: valeur  # obligatoire
    .PROPRIETAIRE: valeur
    .DUREE_VALIDITE: valeur
    .CONTEXTE: valeur
    .VERSION_REGLE: valeur
    .VERSION_LOGICIEL: valeur
    .ALORS: valeur  # répétable selon le parent
    .DECLENCHEMENT: valeur  # répétable selon le parent
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — texte entre guillemets — QUAND — Nom de la règle ou de la décision.
- `.PROPRIETAIRE` — Syntaxe · `.PROPRIETAIRE: valeur` (retrait de 4 espaces) — texte entre guillemets — QUAND — Owner.
- `.DUREE_VALIDITE` — Syntaxe · `.DUREE_VALIDITE: valeur` (retrait de 4 espaces) — texte entre guillemets — QUAND — Lifetime.
- `.CONTEXTE` — Syntaxe · `.CONTEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — QUAND — Context.
- `.VERSION_REGLE` — Syntaxe · `.VERSION_REGLE: valeur` (retrait de 4 espaces) — texte entre guillemets — QUAND — Version rule.
- `.VERSION_LOGICIEL` — Syntaxe · `.VERSION_LOGICIEL: valeur` (retrait de 4 espaces) — texte entre guillemets — QUAND — Version software.
- `.ALORS`[] — Syntaxe · `.ALORS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — QUAND — Alors.
- `.DECLENCHEMENT`[] — Syntaxe · `.DECLENCHEMENT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — QUAND — Declenchement.

Effets · Enregistrer la définition selon sa durée de vie

## LIRE · experimental

Lire un fichier texte.

Script · Commande courte et Modux → `STRING`

Graphies · `LIRE`

### Syntaxe de script

```fauja
LIRE:
    .CHEMIN_FICHIER: valeur  # obligatoire
    .ENCODAGE: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — LIRE — Chemin du fichier texte.
- `.ENCODAGE` — Syntaxe · `.ENCODAGE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — LIRE — Encodage du texte à lire.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — LIRE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — LIRE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — LIRE > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Lire un fichier texte

JSON · `string`

Pipeline · `— → string`

## REGEX · experimental

Chercher des motifs dans du texte.

Script · Commande courte et Modux → `ANY`

Graphies · `REGEX`

### Syntaxe de script

```fauja
REGEX:
    .MOTIF:  # obligatoire
        .NOM: valeur
        .TYPE: valeur
        .COMMENCE_PAR: valeur
        .CONTIENT: valeur
        .TERMINE_PAR: valeur
        .ENREGISTRER: valeur
    .SOURCE:
        .FICHIER: valeur
        .DOSSIER: valeur
        .RECURSIF: valeur
        .SITE: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.MOTIF`* — Syntaxe · `.MOTIF:` (retrait de 4 espaces) — bloc indenté — REGEX — Nom d’un motif ou expression régulière.
- `.MOTIF.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — texte entre guillemets — REGEX > .MOTIF — Motif prédéfini ou enregistré.
- `.MOTIF.TYPE` — Syntaxe · `.TYPE: valeur` (retrait de 8 espaces) — texte entre guillemets — REGEX > .MOTIF — Expression régulière du bloc.
- `.MOTIF.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: valeur` (retrait de 8 espaces) — texte entre guillemets — REGEX > .MOTIF — Texte attendu au début.
- `.MOTIF.CONTIENT` — Syntaxe · `.CONTIENT: valeur` (retrait de 8 espaces) — texte entre guillemets — REGEX > .MOTIF — Texte dont la présence est requise.
- `.MOTIF.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: valeur` (retrait de 8 espaces) — texte entre guillemets — REGEX > .MOTIF — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.MOTIF.ENREGISTRER` — Syntaxe · `.ENREGISTRER: valeur` (retrait de 8 espaces) — texte entre guillemets — REGEX > .MOTIF — Graphies : `.SAUVER` — Fichier où enregistrer la référence.
- `.SOURCE` — Syntaxe · `.SOURCE:` (retrait de 4 espaces) — bloc indenté — REGEX — Fichier, dossier ou page web à lire.
- `.SOURCE.FICHIER` — Syntaxe · `.FICHIER: valeur` (retrait de 8 espaces) — chemin d'un fichier entre guillemets — REGEX > .SOURCE — Fichier texte à lire.
- `.SOURCE.DOSSIER` — Syntaxe · `.DOSSIER: valeur` (retrait de 8 espaces) — chemin d'un dossier entre guillemets — REGEX > .SOURCE — Dossier des fichiers texte.
- `.SOURCE.RECURSIF` — Syntaxe · `.RECURSIF: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — REGEX > .SOURCE (`VRAI`, `FAUX`) — Inclure les fichiers des sous-dossiers.
- `.SOURCE.SITE` — Syntaxe · `.SITE: valeur` (retrait de 8 espaces) — texte entre guillemets — REGEX > .SOURCE — Adresse HTTP ou HTTPS de la page.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — REGEX — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — REGEX > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — REGEX > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Lire un fichier, un dossier ou une page web / Enregistrer un motif si SAUVER est renseigné

Permissions · network.external

JSON · `any`

Une recherche renvoie les correspondances. Enregistrer un motif renvoie son nom.

## REGLE · experimental

Déclarer regle pour les déductions FAUJA.

Script · Modux interactif · Android en mémoire → `ANY`

Graphies · `REGLE`

### Syntaxe de script

```fauja
REGLE:
    .NOM: valeur  # obligatoire
    .PROPRIETAIRE: valeur
    .DUREE_VALIDITE: valeur
    .CONTEXTE: valeur
    .VERSION_REGLE: valeur
    .VERSION_LOGICIEL: valeur
    .SI: valeur
    .ET: valeur  # répétable selon le parent
    .ET_NON: valeur  # répétable selon le parent
    .OU: valeur  # répétable selon le parent
    .CONTINU: valeur  # répétable selon le parent
    .PUIS: valeur  # répétable selon le parent
    .PENDANT: valeur  # répétable selon le parent
    .DANS: valeur  # répétable selon le parent
    .ACTIF: valeur  # répétable selon le parent
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — texte entre guillemets — REGLE — Nom de la règle ou de la décision.
- `.PROPRIETAIRE` — Syntaxe · `.PROPRIETAIRE: valeur` (retrait de 4 espaces) — texte entre guillemets — REGLE — Owner.
- `.DUREE_VALIDITE` — Syntaxe · `.DUREE_VALIDITE: valeur` (retrait de 4 espaces) — texte entre guillemets — REGLE — Lifetime.
- `.CONTEXTE` — Syntaxe · `.CONTEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — REGLE — Context.
- `.VERSION_REGLE` — Syntaxe · `.VERSION_REGLE: valeur` (retrait de 4 espaces) — texte entre guillemets — REGLE — Version rule.
- `.VERSION_LOGICIEL` — Syntaxe · `.VERSION_LOGICIEL: valeur` (retrait de 4 espaces) — texte entre guillemets — REGLE — Version software.
- `.SI` — Syntaxe · `.SI: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — REGLE — Si.
- `.ET`[] — Syntaxe · `.ET: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — REGLE — Et.
- `.ET_NON`[] — Syntaxe · `.ET_NON: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — REGLE — Et non.
- `.OU`[] — Syntaxe · `.OU: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — REGLE — Ou.
- `.CONTINU`[] — Syntaxe · `.CONTINU: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — REGLE — Continu.
- `.PUIS`[] — Syntaxe · `.PUIS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — REGLE — Puis.
- `.PENDANT`[] — Syntaxe · `.PENDANT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — REGLE — Pendant.
- `.DANS`[] — Syntaxe · `.DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — REGLE — Dans.
- `.ACTIF`[] — Syntaxe · `.ACTIF: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — REGLE — Actif.

Effets · Enregistrer la définition selon sa durée de vie

## RESEAU.ANALYSER_CAPTURE · experimental

Analyser un fichier de capture.

Catalogue → `OBJECT`

Graphies · `RESEAU.ANALYSER_CAPTURE`

### Syntaxe déclarée (catalogue)

```fauja
RESEAU.ANALYSER_CAPTURE:
    .FICHIER: valeur  # obligatoire
    .FILTRE: valeur
    .VUE: valeur
    .LIMITE: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Non implémenté dans les scripts.

Attributs

- `.FICHIER`* — Syntaxe · `.FICHIER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.ANALYSER_CAPTURE — Chemin du fichier de capture à analyser.
- `.FILTRE` — Syntaxe · `.FILTRE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.ANALYSER_CAPTURE — Expression de filtrage de la capture.
- `.VUE` — Syntaxe · `.VUE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.ANALYSER_CAPTURE (`RESUME`, `PROTOCOLES`, `CONVERSATIONS`, `RETRANSMISSIONS`, `PAQUETS`) — Type de résultat attendu pour l’analyse de capture.
- `.LIMITE` — Syntaxe · `.LIMITE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.ANALYSER_CAPTURE — Nombre maximal de lignes à retourner.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.ANALYSER_CAPTURE (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.ANALYSER_CAPTURE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.ANALYSER_CAPTURE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.ANALYSER_CAPTURE > .RETOUR — Nom à donner au résultat pour le réutiliser.

## RESEAU.CAPTURER · experimental

Démarrer, lister ou terminer une capture.

Script → `OBJECT`

Graphies · `RESEAU.CAPTURER`

### Syntaxe de script

```fauja
RESEAU.CAPTURER:
    .INTERFACE: valeur
    .DESTINATION: valeur
    .FILTRE: valeur
    .DUREE: valeur
    .TAILLE_MAX_MIO: valeur
    .AFFICHER: valeur
    .LISTER: valeur
    .TERMINER: valeur
    .AFFICHER_DANS: valeur
    .ECRIRE_SQLITE:
        .DESTINATION: valeur  # obligatoire
        .GARDER_PCAP: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.INTERFACE` — Syntaxe · `.INTERFACE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER — Nom ou indice de l’interface réseau.
- `.DESTINATION` — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER — Destination du diagnostic ou fichier de la capture.
- `.FILTRE` — Syntaxe · `.FILTRE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER — Expression de filtrage de la capture.
- `.DUREE` — Syntaxe · `.DUREE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER — Durée maximale en secondes. Omission : arrêt manuel.
- `.TAILLE_MAX_MIO` — Syntaxe · `.TAILLE_MAX_MIO: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER — Taille maximale du fichier en mébioctets.
- `.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER (`DIRECT`) — Diffuser les résultats de la capture en direct.
- `.LISTER` — Syntaxe · `.LISTER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER (`ACTIVES`) — Retourner les captures actives de l’utilisateur.
- `.TERMINER` — Syntaxe · `.TERMINER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER — Identifiant FAUJA de la capture à finaliser.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.ECRIRE_SQLITE` — Syntaxe · `.ECRIRE_SQLITE:` (retrait de 4 espaces) — bloc indenté — RESEAU.CAPTURER — Convertir la capture finalisée en SQLite.
- `.ECRIRE_SQLITE.DESTINATION`* — Syntaxe · `.DESTINATION: valeur` (retrait de 8 espaces) — chemin d'un fichier entre guillemets — RESEAU.CAPTURER > .ECRIRE_SQLITE — Chemin ou dossier de destination.
- `.ECRIRE_SQLITE.GARDER_PCAP` — Syntaxe · `.GARDER_PCAP: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER > .ECRIRE_SQLITE (`OUI`, `NON`) — Conserver la capture, OUI par défaut.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.CAPTURER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.CAPTURER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## RESEAU.NSLOOKUP · experimental

Résoudre un nom ou une adresse.

Script → `OBJECT`

Graphies · `RESEAU.NSLOOKUP`

### Syntaxe de script

```fauja
RESEAU.NSLOOKUP:
    .NOM: valeur  # obligatoire
    .TYPE: valeur
    .SERVEUR: valeur
    .DELAI: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.NSLOOKUP — Nom DNS ou adresse à résoudre.
- `.TYPE` — Syntaxe · `.TYPE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.NSLOOKUP (`AUTO`, `A`, `AAAA`, `PTR`, `MX`, `TXT`, `CNAME`, `NS`, `SRV`) — Type d’enregistrement DNS recherché.
- `.SERVEUR` — Syntaxe · `.SERVEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.NSLOOKUP — Adresse du résolveur DNS à interroger.
- `.DELAI` — Syntaxe · `.DELAI: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.NSLOOKUP — Délai maximal en secondes.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.NSLOOKUP (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.NSLOOKUP — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.NSLOOKUP > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.NSLOOKUP > .RETOUR — Nom à donner au résultat pour le réutiliser.

## FTP.CONNECTER · experimental

Ouvrir une session FTP ou FTPS par IP ou profil.

Script · Modux interactif → `OBJECT`

Graphies · `FTP.CONNECTER`, `FTP`

### Syntaxe de script

```fauja
FTP.CONNECTER:
    .IP: valeur
    .PORT: valeur
    .MODE: valeur
    .PROFIL: valeur
    .DELAI: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Modux — `FTP IP="192.168.1.20"`

Après connexion, choisissez 1 pour enregistrer le profil. Saisissez ensuite son numéro dans `@FTP`. En script, utilisez .IP pour une connexion anonyme ou .PROFIL pour un compte enregistré.

`@FTP` puis Ctrl+Entrée ouvre le menu numéroté. Modux utilise la session active si vous omettez SESSION.

Attributs

- `.IP` — Syntaxe · `.IP: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.CONNECTER — Adresse IP ou nom du serveur FTP.
- `.PORT` — Syntaxe · `.PORT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.CONNECTER — Numéro du port TCP.
- `.MODE` — Syntaxe · `.MODE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.CONNECTER (`FTPS`, `FTP`) — FTPS explicite ou FTP sans chiffrement.
- `.PROFIL` — Syntaxe · `.PROFIL: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.CONNECTER — Nom ou identifiant du profil à utiliser.
- `.DELAI` — Syntaxe · `.DELAI: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.CONNECTER — Délai maximal en secondes.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — FTP.CONNECTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.CONNECTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.CONNECTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## FTP.CREER_DOSSIER · experimental

Créer un dossier FTP.

Script · Modux interactif → `OBJECT`

Graphies · `FTP.CREER_DOSSIER`

### Syntaxe de script

```fauja
FTP.CREER_DOSSIER:
    .SESSION: valeur  # obligatoire
    .DISTANT: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

`@FTP` puis Ctrl+Entrée ouvre le menu numéroté. Modux utilise la session active si vous omettez SESSION.

Attributs

- `.SESSION`* — Syntaxe · `.SESSION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.CREER_DOSSIER — Identifiant ou résultat d’ouverture de session FTP.
- `.DISTANT`* — Syntaxe · `.DISTANT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.CREER_DOSSIER — Chemin sur le serveur FTP.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — FTP.CREER_DOSSIER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.CREER_DOSSIER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.CREER_DOSSIER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## FTP.DECONNECTER · experimental

Fermer une session FTP.

Script · Modux interactif → `OBJECT`

Graphies · `FTP.DECONNECTER`

### Syntaxe de script

```fauja
FTP.DECONNECTER:
    .SESSION: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

`@FTP` puis Ctrl+Entrée ouvre le menu numéroté. Modux utilise la session active si vous omettez SESSION.

Attributs

- `.SESSION`* — Syntaxe · `.SESSION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.DECONNECTER — Identifiant ou résultat d’ouverture de session FTP.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — FTP.DECONNECTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.DECONNECTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.DECONNECTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## FTP.ENVOYER · experimental

Envoyer un fichier FTP.

Script · Modux interactif → `OBJECT`

Graphies · `FTP.ENVOYER`

### Syntaxe de script

```fauja
FTP.ENVOYER:
    .SESSION: valeur  # obligatoire
    .LOCAL: valeur  # obligatoire
    .DISTANT: valeur  # obligatoire
    .ECRASER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

`@FTP` puis Ctrl+Entrée ouvre le menu numéroté. Modux utilise la session active si vous omettez SESSION.

Attributs

- `.SESSION`* — Syntaxe · `.SESSION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.ENVOYER — Identifiant ou résultat d’ouverture de session FTP.
- `.LOCAL`* — Syntaxe · `.LOCAL: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.ENVOYER — Chemin du fichier sur le poste.
- `.DISTANT`* — Syntaxe · `.DISTANT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.ENVOYER — Chemin sur le serveur FTP.
- `.ECRASER` — Syntaxe · `.ECRASER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.ENVOYER (`OUI`, `NON`) — Autoriser le remplacement de la cible, NON par défaut.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — FTP.ENVOYER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.ENVOYER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.ENVOYER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## FTP.ETAT · experimental

Consulter l’état d’une session FTP.

Script · Modux interactif → `OBJECT`

Graphies · `FTP.ETAT`

### Syntaxe de script

```fauja
FTP.ETAT:
    .SESSION: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

`@FTP` puis Ctrl+Entrée ouvre le menu numéroté. Modux utilise la session active si vous omettez SESSION.

Attributs

- `.SESSION`* — Syntaxe · `.SESSION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.ETAT — Identifiant ou résultat d’ouverture de session FTP.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — FTP.ETAT — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.ETAT > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.ETAT > .RETOUR — Nom à donner au résultat pour le réutiliser.

## FTP.LISTER · experimental

Lister un répertoire FTP.

Script · Modux interactif → `OBJECT`

Graphies · `FTP.LISTER`

### Syntaxe de script

```fauja
FTP.LISTER:
    .SESSION: valeur  # obligatoire
    .DISTANT: valeur
    .EXTENSION: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

`@FTP` puis Ctrl+Entrée ouvre le menu numéroté. Modux utilise la session active si vous omettez SESSION.

Modux — `FTP.LISTER EXT="jpg,png"`

Attributs

- `.SESSION`* — Syntaxe · `.SESSION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.LISTER — Identifiant ou résultat d’ouverture de session FTP.
- `.DISTANT` — Syntaxe · `.DISTANT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.LISTER — Chemin sur le serveur FTP.
- `.EXTENSION` — Syntaxe · `.EXTENSION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.LISTER — Extensions des fichiers à lister, séparées par une virgule, par exemple jpg,png.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — FTP.LISTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.LISTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.LISTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## FTP.RENOMMER · experimental

Renommer un chemin FTP.

Script · Modux interactif → `OBJECT`

Graphies · `FTP.RENOMMER`

### Syntaxe de script

```fauja
FTP.RENOMMER:
    .SESSION: valeur  # obligatoire
    .DISTANT: valeur  # obligatoire
    .NOUVEAU_CHEMIN: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

`@FTP` puis Ctrl+Entrée ouvre le menu numéroté. Modux utilise la session active si vous omettez SESSION.

Attributs

- `.SESSION`* — Syntaxe · `.SESSION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.RENOMMER — Identifiant ou résultat d’ouverture de session FTP.
- `.DISTANT`* — Syntaxe · `.DISTANT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.RENOMMER — Chemin sur le serveur FTP.
- `.NOUVEAU_CHEMIN`* — Syntaxe · `.NOUVEAU_CHEMIN: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.RENOMMER — Chemin de destination du renommage distant.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — FTP.RENOMMER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.RENOMMER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.RENOMMER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## FTP.SUPPRIMER · experimental

Supprimer un fichier FTP ou un dossier vide.

Script · Modux interactif → `OBJECT`

Graphies · `FTP.SUPPRIMER`

### Syntaxe de script

```fauja
FTP.SUPPRIMER:
    .SESSION: valeur  # obligatoire
    .DISTANT: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

`@FTP` puis Ctrl+Entrée ouvre le menu numéroté. Modux utilise la session active si vous omettez SESSION.

Attributs

- `.SESSION`* — Syntaxe · `.SESSION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.SUPPRIMER — Identifiant ou résultat d’ouverture de session FTP.
- `.DISTANT`* — Syntaxe · `.DISTANT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.SUPPRIMER — Chemin sur le serveur FTP.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — FTP.SUPPRIMER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.SUPPRIMER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.SUPPRIMER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## FTP.TELECHARGER · experimental

Télécharger un fichier FTP.

Script · Modux interactif → `OBJECT`

Graphies · `FTP.TELECHARGER`

### Syntaxe de script

```fauja
FTP.TELECHARGER:
    .SESSION: valeur  # obligatoire
    .DISTANT: valeur  # obligatoire
    .LOCAL: valeur  # obligatoire
    .ECRASER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

`@FTP` puis Ctrl+Entrée ouvre le menu numéroté. Modux utilise la session active si vous omettez SESSION.

Attributs

- `.SESSION`* — Syntaxe · `.SESSION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.TELECHARGER — Identifiant ou résultat d’ouverture de session FTP.
- `.DISTANT`* — Syntaxe · `.DISTANT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.TELECHARGER — Chemin sur le serveur FTP.
- `.LOCAL`* — Syntaxe · `.LOCAL: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.TELECHARGER — Chemin du fichier sur le poste.
- `.ECRASER` — Syntaxe · `.ECRASER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — FTP.TELECHARGER (`OUI`, `NON`) — Autoriser le remplacement de la cible, NON par défaut.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — FTP.TELECHARGER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.TELECHARGER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — FTP.TELECHARGER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## RESEAU.HTTP_TEST · experimental

Vérifier la réponse d’une URL.

Script → `OBJECT`

Graphies · `RESEAU.HTTP_TEST`

### Syntaxe de script

```fauja
RESEAU.HTTP_TEST:
    .URL: valeur  # obligatoire
    .METHODE: valeur
    .STATUT_ATTENDU: valeur
    .SUIVRE_REDIRECTIONS: valeur
    .DELAI: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.URL`* — Syntaxe · `.URL: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.HTTP_TEST — Adresse HTTP ou HTTPS du service à tester.
- `.METHODE` — Syntaxe · `.METHODE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.HTTP_TEST (`GET`, `HEAD`) — Méthode de requête HTTP, HEAD par défaut.
- `.STATUT_ATTENDU` — Syntaxe · `.STATUT_ATTENDU: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.HTTP_TEST — Code de réponse HTTP attendu.
- `.SUIVRE_REDIRECTIONS` — Syntaxe · `.SUIVRE_REDIRECTIONS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.HTTP_TEST (`OUI`, `NON`) — Suivre les redirections HTTP, OUI par défaut.
- `.DELAI` — Syntaxe · `.DELAI: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.HTTP_TEST — Délai maximal en secondes.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.HTTP_TEST (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.HTTP_TEST — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.HTTP_TEST > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.HTTP_TEST > .RETOUR — Nom à donner au résultat pour le réutiliser.

## RESEAU.IPCONFIG · experimental

Lire les paramètres des interfaces.

Script · Commande courte et Modux → `OBJECT`

Graphies · `RESEAU.IPCONFIG`

### Syntaxe de script

```fauja
RESEAU.IPCONFIG:
    .INTERFACE: valeur
    .FAMILLE: valeur
    .INCLURE_INACTIVES: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.INTERFACE` — Syntaxe · `.INTERFACE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.IPCONFIG — Nom ou indice de l’interface réseau.
- `.FAMILLE` — Syntaxe · `.FAMILLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.IPCONFIG (`AUTO`, `IPV4`, `IPV6`) — Famille d’adresses IP, AUTO par défaut.
- `.INCLURE_INACTIVES` — Syntaxe · `.INCLURE_INACTIVES: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.IPCONFIG (`OUI`, `NON`) — Inclure les interfaces inactives.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.IPCONFIG (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.IPCONFIG — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.IPCONFIG > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.IPCONFIG > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `object`

## RESEAU.NETSTAT · experimental

Lister les connexions et ports locaux.

Script · Commande courte et Modux → `OBJECT`

Graphies · `RESEAU.NETSTAT`

### Syntaxe de script

```fauja
RESEAU.NETSTAT:
    .PROTOCOLE: valeur
    .ETAT: valeur
    .PORT_LOCAL: valeur
    .PROCESSUS: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.PROTOCOLE` — Syntaxe · `.PROTOCOLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.NETSTAT (`TCP`, `UDP`, `TOUS`) — Protocole des connexions à lister.
- `.ETAT` — Syntaxe · `.ETAT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.NETSTAT — Filtrer les résultats par état.
- `.PORT_LOCAL` — Syntaxe · `.PORT_LOCAL: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.NETSTAT — Port local à rechercher dans les connexions.
- `.PROCESSUS` — Syntaxe · `.PROCESSUS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.NETSTAT (`OUI`, `NON`) — Afficher l’identifiant et le nom du processus associé.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.NETSTAT (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.NETSTAT — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.NETSTAT > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.NETSTAT > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `object`

## RESEAU.PING · experimental

Mesurer la latence et les pertes.

Script · Commande courte et Modux → `OBJECT`

Graphies · `RESEAU.PING`

### Syntaxe de script

```fauja
RESEAU.PING:
    .HOTE: valeur  # obligatoire
    .NOMBRE: valeur
    .DELAI: valeur
    .INTERVALLE: valeur
    .FAMILLE: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.HOTE`* — Syntaxe · `.HOTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.PING — Nom ou adresse IP de la machine cible.
- `.NOMBRE` — Syntaxe · `.NOMBRE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.PING — Nombre de sondes, 4 par défaut.
- `.DELAI` — Syntaxe · `.DELAI: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.PING — Délai maximal en secondes.
- `.INTERVALLE` — Syntaxe · `.INTERVALLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.PING — Intervalle entre les sondes en secondes, 1 par défaut pour PING.
- `.FAMILLE` — Syntaxe · `.FAMILLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.PING (`AUTO`, `IPV4`, `IPV6`) — Famille d’adresses IP, AUTO par défaut.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.PING (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.PING — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.PING > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.PING > .RETOUR — Nom à donner au résultat pour le réutiliser.

Permissions · network.external

JSON · `object`

## RESEAU.ROUTES · experimental

Lire les routes réseau.

Script · Commande courte et Modux → `OBJECT`

Graphies · `RESEAU.ROUTES`

### Syntaxe de script

```fauja
RESEAU.ROUTES:
    .DESTINATION: valeur
    .INTERFACE: valeur
    .FAMILLE: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.DESTINATION` — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.ROUTES — Destination du diagnostic ou fichier de la capture.
- `.INTERFACE` — Syntaxe · `.INTERFACE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.ROUTES — Nom ou indice de l’interface réseau.
- `.FAMILLE` — Syntaxe · `.FAMILLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.ROUTES (`AUTO`, `IPV4`, `IPV6`) — Famille d’adresses IP, AUTO par défaut.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.ROUTES (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.ROUTES — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.ROUTES > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.ROUTES > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `object`

## RESEAU.SCAN_PORTS · experimental

Vérifier les ports TCP déclarés d’un hôte.

Script → `OBJECT`

Graphies · `RESEAU.SCAN_PORTS`

### Syntaxe de script

```fauja
RESEAU.SCAN_PORTS:
    .HOTE: valeur  # obligatoire
    .PORTS: valeur  # obligatoire
    .DELAI: valeur
    .FAMILLE: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.HOTE`* — Syntaxe · `.HOTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.SCAN_PORTS — Nom ou adresse IP de la machine cible.
- `.PORTS`* — Syntaxe · `.PORTS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.SCAN_PORTS — Liste explicite de ports TCP, dans l’ordre attendu pour les résultats.
- `.DELAI` — Syntaxe · `.DELAI: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.SCAN_PORTS — Délai maximal en secondes.
- `.FAMILLE` — Syntaxe · `.FAMILLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.SCAN_PORTS (`AUTO`, `IPV4`, `IPV6`) — Famille d’adresses IP, AUTO par défaut.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.SCAN_PORTS (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.SCAN_PORTS — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.SCAN_PORTS > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.SCAN_PORTS > .RETOUR — Nom à donner au résultat pour le réutiliser.

## RESEAU.TEST_PORT · experimental

Tester la connexion TCP à un port.

Script → `OBJECT`

Graphies · `RESEAU.TEST_PORT`

### Syntaxe de script

```fauja
RESEAU.TEST_PORT:
    .HOTE: valeur  # obligatoire
    .PORT: valeur  # obligatoire
    .DELAI: valeur
    .FAMILLE: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.HOTE`* — Syntaxe · `.HOTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TEST_PORT — Nom ou adresse IP de la machine cible.
- `.PORT`* — Syntaxe · `.PORT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TEST_PORT — Numéro du port TCP.
- `.DELAI` — Syntaxe · `.DELAI: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TEST_PORT — Délai maximal en secondes.
- `.FAMILLE` — Syntaxe · `.FAMILLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TEST_PORT (`AUTO`, `IPV4`, `IPV6`) — Famille d’adresses IP, AUTO par défaut.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TEST_PORT (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.TEST_PORT — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.TEST_PORT > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.TEST_PORT > .RETOUR — Nom à donner au résultat pour le réutiliser.

## RESEAU.TLS_CERTIFICAT · experimental

Vérifier un certificat serveur.

Script → `OBJECT`

Graphies · `RESEAU.TLS_CERTIFICAT`

### Syntaxe de script

```fauja
RESEAU.TLS_CERTIFICAT:
    .HOTE: valeur  # obligatoire
    .PORT: valeur
    .NOM_SERVEUR: valeur
    .DELAI: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.HOTE`* — Syntaxe · `.HOTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TLS_CERTIFICAT — Nom ou adresse IP de la machine cible.
- `.PORT` — Syntaxe · `.PORT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TLS_CERTIFICAT — Numéro du port TCP.
- `.NOM_SERVEUR` — Syntaxe · `.NOM_SERVEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TLS_CERTIFICAT — Nom du serveur à vérifier dans le certificat TLS.
- `.DELAI` — Syntaxe · `.DELAI: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TLS_CERTIFICAT — Délai maximal en secondes.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TLS_CERTIFICAT (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.TLS_CERTIFICAT — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.TLS_CERTIFICAT > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.TLS_CERTIFICAT > .RETOUR — Nom à donner au résultat pour le réutiliser.

## RESEAU.TRACERT · experimental

Lister les sauts réseau.

Script → `OBJECT`

Graphies · `RESEAU.TRACERT`

### Syntaxe de script

```fauja
RESEAU.TRACERT:
    .HOTE: valeur  # obligatoire
    .SAUTS_MAX: valeur
    .ESSAIS_PAR_SAUT: valeur
    .DELAI: valeur
    .FAMILLE: valeur
    .RESOUDRE_NOMS: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.HOTE`* — Syntaxe · `.HOTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TRACERT — Nom ou adresse IP de la machine cible.
- `.SAUTS_MAX` — Syntaxe · `.SAUTS_MAX: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TRACERT — Nombre maximal de sauts, 30 par défaut.
- `.ESSAIS_PAR_SAUT` — Syntaxe · `.ESSAIS_PAR_SAUT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TRACERT — Nombre de sondes par saut, 3 par défaut.
- `.DELAI` — Syntaxe · `.DELAI: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TRACERT — Délai maximal en secondes.
- `.FAMILLE` — Syntaxe · `.FAMILLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TRACERT (`AUTO`, `IPV4`, `IPV6`) — Famille d’adresses IP, AUTO par défaut.
- `.RESOUDRE_NOMS` — Syntaxe · `.RESOUDRE_NOMS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TRACERT (`OUI`, `NON`) — Résoudre les noms des routeurs rencontrés.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.TRACERT (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.TRACERT — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.TRACERT > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.TRACERT > .RETOUR — Nom à donner au résultat pour le réutiliser.

## RESEAU.VOISINS · experimental

Lire le cache des voisins.

Script · Commande courte et Modux → `OBJECT`

Graphies · `RESEAU.VOISINS`

### Syntaxe de script

```fauja
RESEAU.VOISINS:
    .INTERFACE: valeur
    .FAMILLE: valeur
    .ETAT: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.INTERFACE` — Syntaxe · `.INTERFACE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VOISINS — Nom ou indice de l’interface réseau.
- `.FAMILLE` — Syntaxe · `.FAMILLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VOISINS (`AUTO`, `IPV4`, `IPV6`) — Famille d’adresses IP, AUTO par défaut.
- `.ETAT` — Syntaxe · `.ETAT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VOISINS — Filtrer les résultats par état.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VOISINS (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.VOISINS — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.VOISINS > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.VOISINS > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `object`

## RESEAU.VPN_CONNECTER · experimental

Connecter un profil VPN.

Script → `OBJECT`

Graphies · `RESEAU.VPN_CONNECTER`

### Syntaxe de script

```fauja
RESEAU.VPN_CONNECTER:
    .PROFIL: valeur  # obligatoire
    .FOURNISSEUR: valeur
    .DELAI: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.PROFIL`* — Syntaxe · `.PROFIL: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_CONNECTER — Nom ou identifiant du profil à utiliser.
- `.FOURNISSEUR` — Syntaxe · `.FOURNISSEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_CONNECTER — Client à choisir parmi les fournisseurs VPN disponibles.
- `.DELAI` — Syntaxe · `.DELAI: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_CONNECTER — Délai maximal en secondes.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_CONNECTER (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.VPN_CONNECTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.VPN_CONNECTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.VPN_CONNECTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## RESEAU.VPN_DECONNECTER · experimental

Déconnecter un profil VPN.

Script → `OBJECT`

Graphies · `RESEAU.VPN_DECONNECTER`

### Syntaxe de script

```fauja
RESEAU.VPN_DECONNECTER:
    .PROFIL: valeur  # obligatoire
    .FOURNISSEUR: valeur
    .DELAI: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.PROFIL`* — Syntaxe · `.PROFIL: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_DECONNECTER — Nom ou identifiant du profil à utiliser.
- `.FOURNISSEUR` — Syntaxe · `.FOURNISSEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_DECONNECTER — Client à choisir parmi les fournisseurs VPN disponibles.
- `.DELAI` — Syntaxe · `.DELAI: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_DECONNECTER — Délai maximal en secondes.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_DECONNECTER (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.VPN_DECONNECTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.VPN_DECONNECTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.VPN_DECONNECTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

## RESEAU.VPN_ETAT · experimental

Lire l’état d’un profil VPN.

Script → `OBJECT`

Graphies · `RESEAU.VPN_ETAT`

### Syntaxe de script

```fauja
RESEAU.VPN_ETAT:
    .PROFIL: valeur  # obligatoire
    .FOURNISSEUR: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.PROFIL`* — Syntaxe · `.PROFIL: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_ETAT — Nom ou identifiant du profil à utiliser.
- `.FOURNISSEUR` — Syntaxe · `.FOURNISSEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_ETAT — Client à choisir parmi les fournisseurs VPN disponibles.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_ETAT (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.VPN_ETAT — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.VPN_ETAT > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.VPN_ETAT > .RETOUR — Nom à donner au résultat pour le réutiliser.

## RESEAU.VPN_LISTER · experimental

Lister les profils VPN.

Script · Commande courte et Modux → `OBJECT`

Graphies · `RESEAU.VPN_LISTER`

### Syntaxe de script

```fauja
RESEAU.VPN_LISTER:
    .FOURNISSEUR: valeur
    .ETAT: valeur
    .AFFICHER_DANS: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.FOURNISSEUR` — Syntaxe · `.FOURNISSEUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_LISTER — Client à choisir parmi les fournisseurs VPN disponibles.
- `.ETAT` — Syntaxe · `.ETAT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_LISTER (`TOUS`, `CONNECTES`, `DECONNECTES`) — Filtrer les résultats par état.
- `.AFFICHER_DANS` — Syntaxe · `.AFFICHER_DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RESEAU.VPN_LISTER (`CONSOLE`, `DEBUG_IDE`, `SPIC`, `SVLC`) — Surface de présentation du résultat réseau.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — RESEAU.VPN_LISTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.VPN_LISTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — RESEAU.VPN_LISTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `object`

## RETOUR · experimental

Lire une propriété du résultat sélectionné.

Script → `ANY`

Graphies · `RETOUR`, `RETOURNER`

### Syntaxe de script

```fauja
RETOUR:
    .MODE: valeur  # obligatoire
    .CHAMP: valeur
    .DANS: valeur
```

Attributs

- `.MODE`* — Syntaxe · `.MODE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RETOUR (`CONSOLE_ACTIF`) — Attend la sélection d’un résultat dans la console ou l’éditeur.
- `.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RETOUR — Champ à lire, FILEPATH par défaut.
- `.DANS` — Syntaxe · `.DANS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — RETOUR — Nom facultatif de la variable.

## CHERCHER · stable

Chercher des fichiers.

Script · Commande courte et Modux → `ARRAY`

Graphies · `CHERCHER`, `RECHERCHER`, `TROUVER`

### Syntaxe de script

```fauja
CHERCHER:
    .FICHIER:
        .EXTENSION: valeur
        .CHEMIN_FICHIER: valeur
        .NOM_FICHIER: valeur
        .TYPE:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .NOM:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .TAILLE:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .DATE_CREATION:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
    .CODE:
        .TYPE: valeur  # obligatoire
        .NOM: valeur
        .DOCSTRING: valeur
        .TYPE_RETOUR: valeur
        .ARGUMENT:  # répétable selon le parent
            .NOM: valeur
            .TYPE_ARGUMENT: valeur
        .METHODE:  # répétable selon le parent
            .NOM: valeur
            .DOCSTRING: valeur
            .TYPE_RETOUR: valeur
            .ARGUMENT:  # répétable selon le parent
                .NOM: valeur
                .TYPE_ARGUMENT: valeur
    .DESTINATION: valeur
    .NUDENET:
        .CLASSE: valeur
        .BROUILLER: valeur
    .CRITERES:
        .CONDITION:  # répétable selon le parent
            .CHAMP: valeur
            .CHAMPS:
                .TYPE:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .NOM:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .NOM_FICHIER:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .EXTENSION:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .CHEMIN_FICHIER:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .TAILLE:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .SUPERIEUR_A: valeur
                    .SUPERIEUR_OU_EGAL: valeur
                    .INFERIEUR_A: valeur
                    .INFERIEUR_OU_EGAL: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
                .DATE_CREATION:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR: "texte"
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR: "texte"
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT: "texte"
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .TOUTES:  # répétable selon le parent, groupe récursif
        .AU_MOINS_UNE:  # répétable selon le parent, groupe récursif
        .NON:  # répétable selon le parent, groupe récursif
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
        .CHAMP: valeur
```

### Syntaxe d’une condition sur une propriété du fichier

```fauja
CHERCHER:
    .DESTINATION: "dossier"
    .CRITERES:
        .CONDITION:
            .CHAMPS:
                .TAILLE:
                    .SUPERIEUR_A: <nombre d’octets>
```

CHAMPS reçoit la propriété suivie de son opérateur indenté. La forme courte utilise CHAMP et un opérateur au même niveau. CRITERES contient un test ou un seul groupe de tests. Les opérateurs numériques sont réservés aux propriétés numériques.

### Exemple à exécuter

```fauja
CHERCHER:
    .DESTINATION: "."
    .CRITERES:
        .CONDITION:
            .CHAMPS:
                .TAILLE:
                    .SUPERIEUR_A: 3
```

Modux — `CHERCHER FICHIER.EXT="txt" DESTINATION="."`

### Filtrer des images avec NudeNet

```fauja
CHERCHER:
    .DESTINATION: "photos"
    .NUDENET:
        .CLASSE: [FACE_FEMALE, FACE_MALE]
        .BROUILLER: VRAI
    .FICHIER:
        .EXTENSION: [JPG, PNG]
```

Modux / Modux 3D

`CHERCHER destination="photos" NUDENET CLASSE=[FACE_FEMALE, FACE_MALE] BROUILLER=VRAI FICHIER EXTENSION=[JPG, PNG]`

Chaque critère s’applique à une image. Dans un script, écrivez par exemple `.CLASSE: FACE_FEMALE ET FACE_MALE`.

- `CLASSE=FACE_FEMALE ET FACE_MALE` exige les deux classes.
- `CLASSE=FACE_FEMALE OU FACE_MALE` accepte l’une, l’autre ou les deux, comme la liste ci-dessus.
- `CLASSE=FACE_FEMALE XOR FACE_MALE XOR FEET_COVERED` exige exactement une des trois classes. Les raccourcis de `OU EXCLUSIF` sont `XOR`, `OUX`, `XOU`, `OUEX` et `OU EX`.
- `CLASSE=SANS FACE_MALE` exclut FACE_MALE et garde les images analysées sans détection.
- `CLASSE=FACE_FEMALE SANS FACE_MALE` exige FACE_FEMALE et exclut FACE_MALE.

`ET` et `SANS` ont priorité sur `XOR`, qui a priorité sur `OU`. Pour exclure les deux classes, utilisez `SANS (FACE_FEMALE OU FACE_MALE)` ou `SANS [FACE_FEMALE, FACE_MALE]`.

Sans `CLASSE`, il faut au moins une détection. `FICHIER` est facultatif. Sans flou, la galerie renvoie les originaux.

`FACE_FEMALE`, `FACE_MALE`, `BELLY_COVERED`, `BELLY_EXPOSED`, `ARMPITS_COVERED`, `ARMPITS_EXPOSED`, `FEET_COVERED`, `FEET_EXPOSED`, `BUTTOCKS_COVERED`, `BUTTOCKS_EXPOSED`, `ANUS_COVERED`, `ANUS_EXPOSED`, `FEMALE_BREAST_COVERED`, `FEMALE_BREAST_EXPOSED`, `MALE_BREAST_EXPOSED`, `FEMALE_GENITALIA_COVERED`, `FEMALE_GENITALIA_EXPOSED`, `MALE_GENITALIA_EXPOSED`

Attributs

- `.FICHIER` — Syntaxe · `.FICHIER:` (retrait de 4 espaces) — bloc indenté — CHERCHER — Critères de fichier.
- `.FICHIER.EXTENSION` — Syntaxe · `.EXTENSION: valeur` (retrait de 8 espaces) — extension, par exemple txt — CHERCHER > .FICHIER — Extension de fichier à retenir.
- `.FICHIER.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 8 espaces) — chemin d'un fichier entre guillemets — CHERCHER > .FICHIER — Chemin de fichier.
- `.FICHIER.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER: valeur` (retrait de 8 espaces) — texte entre guillemets — CHERCHER > .FICHIER — Nom du fichier.
- `.FICHIER.TYPE` — Syntaxe · `.TYPE:` (retrait de 8 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .FICHIER — Type de la déclaration ou du contenu.
- `.FICHIER.TYPE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .FICHIER > .TYPE — Valeur exactement égale à celle indiquée.
- `.FICHIER.TYPE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .FICHIER > .TYPE — Valeur différente de celle indiquée.
- `.FICHIER.TYPE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .FICHIER > .TYPE — Valeur strictement supérieure au seuil.
- `.FICHIER.TYPE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .FICHIER > .TYPE — Valeur supérieure ou égale au seuil.
- `.FICHIER.TYPE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .FICHIER > .TYPE — Valeur strictement inférieure au seuil.
- `.FICHIER.TYPE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .FICHIER > .TYPE — Valeur inférieure ou égale au seuil.
- `.FICHIER.TYPE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .FICHIER > .TYPE — Texte attendu au début.
- `.FICHIER.TYPE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .TYPE > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .TYPE > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .FICHIER > .TYPE — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.TYPE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .TYPE > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .TYPE > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .FICHIER > .TYPE — Texte dont la présence est requise.
- `.FICHIER.TYPE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .TYPE > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .TYPE > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .FICHIER > .TYPE — Motif à rechercher.
- `.FICHIER.NOM` — Syntaxe · `.NOM:` (retrait de 8 espaces) — texte entre guillemets — CHERCHER > .FICHIER — Nom à utiliser dans le script.
- `.FICHIER.NOM.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .FICHIER > .NOM — Valeur exactement égale à celle indiquée.
- `.FICHIER.NOM.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .FICHIER > .NOM — Valeur différente de celle indiquée.
- `.FICHIER.NOM.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .FICHIER > .NOM — Valeur strictement supérieure au seuil.
- `.FICHIER.NOM.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .FICHIER > .NOM — Valeur supérieure ou égale au seuil.
- `.FICHIER.NOM.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .FICHIER > .NOM — Valeur strictement inférieure au seuil.
- `.FICHIER.NOM.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .FICHIER > .NOM — Valeur inférieure ou égale au seuil.
- `.FICHIER.NOM.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .FICHIER > .NOM — Texte attendu au début.
- `.FICHIER.NOM.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .NOM > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .NOM > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .FICHIER > .NOM — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.NOM.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .NOM > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .NOM > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .FICHIER > .NOM — Texte dont la présence est requise.
- `.FICHIER.NOM.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .NOM > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .NOM > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .FICHIER > .NOM — Motif à rechercher.
- `.FICHIER.TAILLE` — Syntaxe · `.TAILLE:` (retrait de 8 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .FICHIER — Taille du fichier.
- `.FICHIER.TAILLE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .FICHIER > .TAILLE — Valeur exactement égale à celle indiquée.
- `.FICHIER.TAILLE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .FICHIER > .TAILLE — Valeur différente de celle indiquée.
- `.FICHIER.TAILLE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .FICHIER > .TAILLE — Valeur strictement supérieure au seuil.
- `.FICHIER.TAILLE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .FICHIER > .TAILLE — Valeur supérieure ou égale au seuil.
- `.FICHIER.TAILLE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .FICHIER > .TAILLE — Valeur strictement inférieure au seuil.
- `.FICHIER.TAILLE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .FICHIER > .TAILLE — Valeur inférieure ou égale au seuil.
- `.FICHIER.TAILLE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .FICHIER > .TAILLE — Texte attendu au début.
- `.FICHIER.TAILLE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .TAILLE > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .TAILLE > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .FICHIER > .TAILLE — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.TAILLE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .TAILLE > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .TAILLE > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .FICHIER > .TAILLE — Texte dont la présence est requise.
- `.FICHIER.TAILLE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .TAILLE > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .TAILLE > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .FICHIER > .TAILLE — Motif à rechercher.
- `.FICHIER.DATE_CREATION` — Syntaxe · `.DATE_CREATION:` (retrait de 8 espaces) — date de création — CHERCHER > .FICHIER — Date et heure de création.
- `.FICHIER.DATE_CREATION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — date de création — CHERCHER > .FICHIER > .DATE_CREATION — Valeur exactement égale à celle indiquée.
- `.FICHIER.DATE_CREATION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — date de création — CHERCHER > .FICHIER > .DATE_CREATION — Valeur différente de celle indiquée.
- `.FICHIER.DATE_CREATION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — date de création — CHERCHER > .FICHIER > .DATE_CREATION — Valeur strictement supérieure au seuil.
- `.FICHIER.DATE_CREATION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — date de création — CHERCHER > .FICHIER > .DATE_CREATION — Valeur supérieure ou égale au seuil.
- `.FICHIER.DATE_CREATION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — date de création — CHERCHER > .FICHIER > .DATE_CREATION — Valeur strictement inférieure au seuil.
- `.FICHIER.DATE_CREATION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — date de création — CHERCHER > .FICHIER > .DATE_CREATION — Valeur inférieure ou égale au seuil.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — date de création — CHERCHER > .FICHIER > .DATE_CREATION — Texte attendu au début.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .DATE_CREATION > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .DATE_CREATION > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — date de création — CHERCHER > .FICHIER > .DATE_CREATION — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.DATE_CREATION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .DATE_CREATION > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .DATE_CREATION > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — date de création — CHERCHER > .FICHIER > .DATE_CREATION — Texte dont la présence est requise.
- `.FICHIER.DATE_CREATION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .FICHIER > .DATE_CREATION > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .FICHIER > .DATE_CREATION > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — date de création — CHERCHER > .FICHIER > .DATE_CREATION — Motif à rechercher.
- `.CODE` — Syntaxe · `.CODE:` (retrait de 4 espaces) — OBJECT — CHERCHER — Déclarations Python analysées par AST.
- `.CODE.TYPE`* — Syntaxe · `.TYPE: valeur` (retrait de 8 espaces) — texte entre guillemets — CHERCHER > .CODE (`FONCTION`, `CLASSE`, `MODULE`) — Type de la déclaration ou du contenu.
- `.CODE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — texte entre guillemets — CHERCHER > .CODE — Nom à utiliser dans le script.
- `.CODE.DOCSTRING` — Syntaxe · `.DOCSTRING: valeur` (retrait de 8 espaces) — texte entre guillemets — CHERCHER > .CODE — Documentation de la déclaration.
- `.CODE.TYPE_RETOUR` — Syntaxe · `.TYPE_RETOUR: valeur` (retrait de 8 espaces) — texte entre guillemets — CHERCHER > .CODE — Type de la valeur renvoyée.
- `.CODE.ARGUMENT`[] — Syntaxe · `.ARGUMENT:` (retrait de 8 espaces) — bloc indenté — CHERCHER > .CODE — Argument de la fonction.
- `.CODE.ARGUMENT.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .CODE > .ARGUMENT — Nom à utiliser dans le script.
- `.CODE.ARGUMENT.TYPE_ARGUMENT` — Syntaxe · `.TYPE_ARGUMENT: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .CODE > .ARGUMENT — Type de l’argument.
- `.CODE.METHODE`[] — Syntaxe · `.METHODE:` (retrait de 8 espaces) — bloc indenté — CHERCHER > .CODE — Méthode à utiliser.
- `.CODE.METHODE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .CODE > .METHODE — Nom à utiliser dans le script.
- `.CODE.METHODE.DOCSTRING` — Syntaxe · `.DOCSTRING: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .CODE > .METHODE — Documentation de la déclaration.
- `.CODE.METHODE.TYPE_RETOUR` — Syntaxe · `.TYPE_RETOUR: valeur` (retrait de 12 espaces) — texte entre guillemets — CHERCHER > .CODE > .METHODE — Type de la valeur renvoyée.
- `.CODE.METHODE.ARGUMENT`[] — Syntaxe · `.ARGUMENT:` (retrait de 12 espaces) — bloc indenté — CHERCHER > .CODE > .METHODE — Argument de la fonction.
- `.CODE.METHODE.ARGUMENT.NOM` — Syntaxe · `.NOM: valeur` (retrait de 16 espaces) — texte entre guillemets — CHERCHER > .CODE > .METHODE > .ARGUMENT — Nom à utiliser dans le script.
- `.CODE.METHODE.ARGUMENT.TYPE_ARGUMENT` — Syntaxe · `.TYPE_ARGUMENT: valeur` (retrait de 16 espaces) — texte entre guillemets — CHERCHER > .CODE > .METHODE > .ARGUMENT — Type de l’argument.
- `.DESTINATION` — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — chemin d'un dossier entre guillemets — CHERCHER — Dossier racine.
- `.NUDENET` — Syntaxe · `.NUDENET:` (retrait de 4 espaces) — bloc indenté — CHERCHER — Analyser les images de DESTINATION et de ses sous-dossiers avec NudeNet en local.
- `.NUDENET.CLASSE` — Syntaxe · `.CLASSE: valeur` (retrait de 8 espaces) — NUDENET_CLASS — CHERCHER > .NUDENET (`VISAGE_FEMININ`, `VISAGE_MASCULIN`, `VENTRE_COUVERT`, `VENTRE_DECOUVERT`, `AISSELLES_COUVERTES`, `AISSELLES_DECOUVERTES`, `PIEDS_COUVERTS`, `PIEDS_DECOUVERTS`, `FESSES_COUVERTES`, `FESSES_DECOUVERTES`, `ANUS_COUVERT`, `ANUS_DECOUVERT`, `POITRINE_FEMININE_COUVERTE`, `POITRINE_FEMININE_DECOUVERTE`, `POITRINE_MASCULINE_DECOUVERTE`, `PARTIES_GENITALES_FEMININES_COUVERTES`, `PARTIES_GENITALES_FEMININES_DECOUVERTES`, `PARTIES_GENITALES_MASCULINES_DECOUVERTES`) — Classes par image ou par vidéo entière. ET exige toutes les classes, OU au moins une, XOR exactement une. SANS exclut. Une liste vaut OU.
- `.NUDENET.BROUILLER` — Syntaxe · `.BROUILLER: valeur` (retrait de 8 espaces) — booléen : VRAI ou FAUX — CHERCHER > .NUDENET — Graphies : `.FLOU` — Brouiller les zones retenues sur des copies.
- `.CRITERES` — Syntaxe · `.CRITERES:` (retrait de 4 espaces) — bloc indenté (pas de valeur sur cette ligne) — CHERCHER — Filtre les résultats. Placez exactement une CONDITION ou un groupe TOUTES, AU_MOINS_UNE ou NON sous ce bloc.
- `.CRITERES.CONDITION`[] — Syntaxe · `.CONDITION:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — CHERCHER > .CRITERES — Choisissez un seul sélecteur. Avec CHAMPS, placez l’opérateur sous la propriété choisie. Avec CHAMP, placez un seul opérateur au même niveau.
- `.CRITERES.CONDITION.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION — Nom de la propriété à comparer dans la forme courte du test, par exemple FILENAME ou SIZE.
- `.CRITERES.CONDITION.CHAMPS` — Syntaxe · `.CHAMPS:` (retrait de 12 espaces) — bloc indenté (pas de valeur sur cette ligne) — CHERCHER > .CRITERES > .CONDITION — Choisit la propriété à comparer : placez son opérateur sous le nom de la propriété.
- `.CRITERES.CONDITION.CHAMPS.TYPE` — Syntaxe · `.TYPE:` (retrait de 16 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER · bloc de comparaison indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS — Compare la catégorie détectée à partir du type de média du fichier : IMAGE, VIDEO ou FICHIER.
- `.CRITERES.CONDITION.CHAMPS.TYPE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.NOM` — Syntaxe · `.NOM:` (retrait de 16 espaces) — texte entre guillemets · bloc de comparaison indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS — Compare le nom complet du fichier, extension comprise (par exemple large.txt).
- `.CRITERES.CONDITION.CHAMPS.NOM.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — texte entre guillemets — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — texte entre guillemets — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — texte entre guillemets — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER:` (retrait de 16 espaces) — texte entre guillemets · bloc de comparaison indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS — Compare le nom du fichier sans son extension (par exemple large pour large.txt).
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — texte entre guillemets — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — texte entre guillemets — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — texte entre guillemets — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION` — Syntaxe · `.EXTENSION:` (retrait de 16 espaces) — extension, par exemple txt · bloc de comparaison indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS — Compare l’extension sans le point, par exemple txt. Les tests d’égalité ignorent la casse.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — extension, par exemple txt — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — extension, par exemple txt — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — extension, par exemple txt — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER:` (retrait de 16 espaces) — chemin d'un fichier entre guillemets · bloc de comparaison indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS — Compare le chemin complet du fichier.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.TAILLE` — Syntaxe · `.TAILLE:` (retrait de 16 espaces) — taille de fichier : entier en octets, par exemple 3 · bloc de comparaison indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS — Compare la taille du fichier. Un entier sans unité représente un nombre d'octets.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Vérifie le début du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Vérifie que le texte contient la valeur indiquée. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Compare le texte à une expression régulière. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION` — Syntaxe · `.DATE_CREATION:` (retrait de 16 espaces) — date de création · bloc de comparaison indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS — Compare la date de création du fichier lorsqu’elle est disponible, sous la forme textuelle ISO AAAA-MM-JJTHH:MM:SS.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — date de création — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — date de création — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — date de création — CHERCHER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.VALEUR` — Syntaxe · `.VALEUR: valeur` (retrait de 12 espaces) — non accepté dans ce contexte — CHERCHER > .CRITERES > .CONDITION — Valeur à comparer, littérale ou issue d’une variable %NOM. Ajoutez exactement un opérateur au même niveau. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CRITERES.CONDITION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION — Vérifie le début du texte.
- `.CRITERES.CONDITION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — CHERCHER > .CRITERES > .CONDITION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — CHERCHER > .CRITERES > .CONDITION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — CHERCHER > .CRITERES > .CONDITION — Compare le texte à une expression régulière.
- `.CRITERES.TOUTES`[]… — Syntaxe · `.TOUTES:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — CHERCHER > .CRITERES — Valide le groupe seulement si tous ses tests et sous-groupes réussissent. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.CRITERES.AU_MOINS_UNE`[]… — Syntaxe · `.AU_MOINS_UNE:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — CHERCHER > .CRITERES — Valide le groupe dès qu'un de ses tests ou sous-groupes réussit. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.CRITERES.NON`[]… — Syntaxe · `.NON:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — CHERCHER > .CRITERES — Inverse le résultat de l’unique condition ou groupe placé sous ce bloc. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — CHERCHER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHERCHER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`, `CONSOLE_ACTIF`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHERCHER > .RETOUR — Nom à donner au résultat pour le réutiliser.
- `.RETOUR.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — CHERCHER > .RETOUR — Champ à lire, FILEPATH par défaut.

Effets · Parcourir les fichiers du dossier choisi

JSON · `array[string]`

Pipeline · `— → array[string]`

## SELECTIONNER · experimental

Filtrer une liste de fichiers.

Script · Commande courte et Modux → `ARRAY`

Graphies · `SELECTIONNER`

### Syntaxe de script

```fauja
SELECTIONNER:
    .SOURCE: valeur  # obligatoire
    .CRITERES:
        .CONDITION:  # répétable selon le parent
            .CHAMP: valeur
            .CHAMPS:
                .TYPE:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .NOM:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .NOM_FICHIER:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .EXTENSION:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .CHEMIN_FICHIER:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .TAILLE:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .SUPERIEUR_A: valeur
                    .SUPERIEUR_OU_EGAL: valeur
                    .INFERIEUR_A: valeur
                    .INFERIEUR_OU_EGAL: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
                .DATE_CREATION:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR: "texte"
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR: "texte"
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT: "texte"
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .TOUTES:  # répétable selon le parent, groupe récursif
        .AU_MOINS_UNE:  # répétable selon le parent, groupe récursif
        .NON:  # répétable selon le parent, groupe récursif
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
        .CHAMP: valeur
```

Attributs

- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — ARRAY — SELECTIONNER — Liste de fichiers à filtrer.
- `.CRITERES` — Syntaxe · `.CRITERES:` (retrait de 4 espaces) — bloc indenté (pas de valeur sur cette ligne) — SELECTIONNER — Filtre les résultats. Placez exactement une CONDITION ou un groupe TOUTES, AU_MOINS_UNE ou NON sous ce bloc.
- `.CRITERES.CONDITION`[] — Syntaxe · `.CONDITION:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — SELECTIONNER > .CRITERES — Choisissez un seul sélecteur. Avec CHAMPS, placez l’opérateur sous la propriété choisie. Avec CHAMP, placez un seul opérateur au même niveau.
- `.CRITERES.CONDITION.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION — Nom de la propriété à comparer dans la forme courte du test, par exemple FILENAME ou SIZE.
- `.CRITERES.CONDITION.CHAMPS` — Syntaxe · `.CHAMPS:` (retrait de 12 espaces) — bloc indenté (pas de valeur sur cette ligne) — SELECTIONNER > .CRITERES > .CONDITION — Choisit la propriété à comparer : placez son opérateur sous le nom de la propriété.
- `.CRITERES.CONDITION.CHAMPS.TYPE` — Syntaxe · `.TYPE:` (retrait de 16 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER · bloc de comparaison indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS — Compare la catégorie détectée à partir du type de média du fichier : IMAGE, VIDEO ou FICHIER.
- `.CRITERES.CONDITION.CHAMPS.TYPE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.NOM` — Syntaxe · `.NOM:` (retrait de 16 espaces) — texte entre guillemets · bloc de comparaison indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS — Compare le nom complet du fichier, extension comprise (par exemple large.txt).
- `.CRITERES.CONDITION.CHAMPS.NOM.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — texte entre guillemets — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — texte entre guillemets — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — texte entre guillemets — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER:` (retrait de 16 espaces) — texte entre guillemets · bloc de comparaison indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS — Compare le nom du fichier sans son extension (par exemple large pour large.txt).
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — texte entre guillemets — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — texte entre guillemets — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — texte entre guillemets — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION` — Syntaxe · `.EXTENSION:` (retrait de 16 espaces) — extension, par exemple txt · bloc de comparaison indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS — Compare l’extension sans le point, par exemple txt. Les tests d’égalité ignorent la casse.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — extension, par exemple txt — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — extension, par exemple txt — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — extension, par exemple txt — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER:` (retrait de 16 espaces) — chemin d'un fichier entre guillemets · bloc de comparaison indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS — Compare le chemin complet du fichier.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.TAILLE` — Syntaxe · `.TAILLE:` (retrait de 16 espaces) — taille de fichier : entier en octets, par exemple 3 · bloc de comparaison indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS — Compare la taille du fichier. Un entier sans unité représente un nombre d'octets.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Vérifie le début du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Vérifie que le texte contient la valeur indiquée. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Compare le texte à une expression régulière. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION` — Syntaxe · `.DATE_CREATION:` (retrait de 16 espaces) — date de création · bloc de comparaison indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS — Compare la date de création du fichier lorsqu’elle est disponible, sous la forme textuelle ISO AAAA-MM-JJTHH:MM:SS.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — date de création — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — date de création — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — date de création — SELECTIONNER > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.VALEUR` — Syntaxe · `.VALEUR: valeur` (retrait de 12 espaces) — non accepté dans ce contexte — SELECTIONNER > .CRITERES > .CONDITION — Valeur à comparer, littérale ou issue d’une variable %NOM. Ajoutez exactement un opérateur au même niveau. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CRITERES.CONDITION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION — Vérifie le début du texte.
- `.CRITERES.CONDITION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — SELECTIONNER > .CRITERES > .CONDITION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — SELECTIONNER > .CRITERES > .CONDITION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — SELECTIONNER > .CRITERES > .CONDITION — Compare le texte à une expression régulière.
- `.CRITERES.TOUTES`[]… — Syntaxe · `.TOUTES:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — SELECTIONNER > .CRITERES — Valide le groupe seulement si tous ses tests et sous-groupes réussissent. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.CRITERES.AU_MOINS_UNE`[]… — Syntaxe · `.AU_MOINS_UNE:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — SELECTIONNER > .CRITERES — Valide le groupe dès qu'un de ses tests ou sous-groupes réussit. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.CRITERES.NON`[]… — Syntaxe · `.NON:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — SELECTIONNER > .CRITERES — Inverse le résultat de l’unique condition ou groupe placé sous ce bloc. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — SELECTIONNER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SELECTIONNER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`, `CONSOLE_ACTIF`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SELECTIONNER > .RETOUR — Nom à donner au résultat pour le réutiliser.
- `.RETOUR.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SELECTIONNER > .RETOUR — Champ à lire, FILEPATH par défaut.

JSON · `array[string]`

## DEFINIR · stable

Définir un alias.

Script → `ANY`

Graphies · `DEFINIR`, `CREER_VERBE`

### Syntaxe de script

```fauja
DEFINIR:
    .TYPE: valeur
    .NOM: valeur
    .BASE_SUR: valeur
    .RESUME: valeur
    .ALIAS_FR: valeur
    .ALIAS_EN: valeur
    .ATTRIBUTS_CACHES: valeur
    .ATTRIBUTS_REMPLISSABLES: valeur
    .ARGUMENTS: valeur
    .PARAMETRES: valeur
    .TYPE_RETOUR: valeur
    .CORPS: valeur
```

```fauja
DEFINIR:
    .TYPE: "ALIAS"
    .NOM: "SALUT"
    .BASE_SUR: "UPPER"
```

Attributs

- `.TYPE` — Syntaxe · `.TYPE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEFINIR (`ALIAS`, `FONCTION`) — Type de la déclaration ou du contenu.
- `.NOM` — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEFINIR — Nom à utiliser dans le script.
- `.BASE_SUR` — Syntaxe · `.BASE_SUR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEFINIR — Verbe de base de l’alias.
- `.RESUME` — Syntaxe · `.RESUME: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEFINIR — Description affichée dans les suggestions.
- `.ALIAS_FR` — Syntaxe · `.ALIAS_FR: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEFINIR — Graphies françaises de l’alias.
- `.ALIAS_EN` — Syntaxe · `.ALIAS_EN: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEFINIR — Graphies anglaises de l’alias.
- `.ATTRIBUTS_CACHES` — Syntaxe · `.ATTRIBUTS_CACHES: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEFINIR — Graphies : `.CACHES` — Valeurs fixées par la déclaration.
- `.ATTRIBUTS_REMPLISSABLES` — Syntaxe · `.ATTRIBUTS_REMPLISSABLES: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEFINIR — Graphies : `.REMPLISSABLES` — Attributs modifiables à l’appel.
- `.ARGUMENTS` — Syntaxe · `.ARGUMENTS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEFINIR — Arguments de la déclaration.
- `.PARAMETRES` — Syntaxe · `.PARAMETRES: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEFINIR — Paramètres de la fonction.
- `.TYPE_RETOUR` — Syntaxe · `.TYPE_RETOUR: valeur` (retrait de 4 espaces) — texte entre guillemets — DEFINIR — Type du résultat de la fonction.
- `.CORPS` — Syntaxe · `.CORPS: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEFINIR — Instructions exécutées à chaque appel.

Pour une fonction, `.TYPE_RETOUR` contrôle la dernière valeur produite.

`ANY` · `STRING` · `NUMBER` · `INTEGER` · `BOOLEAN` · `ARRAY` · `OBJECT`

## SNCF · experimental

Consulter les données ferroviaires de la SNCF.

Script → `ANY`

Graphies · `SNCF`

### Syntaxe de script

```fauja
SNCF:
    .LISTE: valeur
    .STRUCTURE: valeur
    .CHAMP: valeur
    .JEU: valeur
    .RECHERCHE: valeur
    .VILLE: valeur
    .LIGNE: valeur
    .UIC: valeur
    .NUMERO: valeur
    .LIMITE: valeur
    .SEGMENT: valeur
    .MOTIF: valeur
    .EXACT: valeur
    .CARTE:
        .SOURCE: valeur
        .MODE: valeur
        .ALLER: valeur
        .VUE: valeur
        .ALTITUDE: valeur
        .ORIENTATION: valeur
        .REVENIR: valeur
        .COUCHES: valeur
        .AJOUTER:
            .NOM: valeur
            .MODELE: valeur
        .NOM: valeur
        .COUCHE: valeur
        .MODELE: valeur
        .HAUTEUR: valeur
        .COULEUR: valeur
        .MASQUER: valeur
        .AFFICHER: valeur
        .ISOLER: valeur
        .RETIRER: valeur
        .VIDER: valeur
        .OPACITE: valeur
        .CACHE: valeur
        .PRECACHER: valeur
        .RAYON: valeur
        .PERMANENT: valeur
        .SURVOLER: valeur
        .VITESSE: valeur
        .ACTUALISER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.LISTE` — Syntaxe · `.LISTE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · liste.
- `.STRUCTURE` — Syntaxe · `.STRUCTURE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · structure.
- `.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · champ.
- `.JEU` — Syntaxe · `.JEU: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · jeu.
- `.RECHERCHE` — Syntaxe · `.RECHERCHE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · recherche.
- `.VILLE` — Syntaxe · `.VILLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · ville.
- `.LIGNE` — Syntaxe · `.LIGNE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · ligne.
- `.UIC` — Syntaxe · `.UIC: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · uic.
- `.NUMERO` — Syntaxe · `.NUMERO: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · numero.
- `.LIMITE` — Syntaxe · `.LIMITE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · limite.
- `.SEGMENT` — Syntaxe · `.SEGMENT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · segment.
- `.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · motif.
- `.EXACT` — Syntaxe · `.EXACT: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SNCF — MapChecker · exact.
- `.CARTE` — Syntaxe · `.CARTE:` (retrait de 4 espaces) — bloc indenté — SNCF — MapChecker · carte.
- `.CARTE.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · source.
- `.CARTE.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · mode.
- `.CARTE.ALLER` — Syntaxe · `.ALLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · aller.
- `.CARTE.VUE` — Syntaxe · `.VUE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · vue.
- `.CARTE.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · altitude.
- `.CARTE.ORIENTATION` — Syntaxe · `.ORIENTATION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · orientation.
- `.CARTE.REVENIR` — Syntaxe · `.REVENIR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · revenir.
- `.CARTE.COUCHES` — Syntaxe · `.COUCHES: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · couches.
- `.CARTE.AJOUTER` — Syntaxe · `.AJOUTER:` (retrait de 8 espaces) — bloc indenté — SNCF > .CARTE — MapChecker · ajouter.
- `.CARTE.AJOUTER.NOM` — Syntaxe · `.NOM: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — SNCF > .CARTE > .AJOUTER — MapChecker · nom.
- `.CARTE.AJOUTER.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — SNCF > .CARTE > .AJOUTER — MapChecker · modele.
- `.CARTE.NOM` — Syntaxe · `.NOM: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · nom.
- `.CARTE.COUCHE` — Syntaxe · `.COUCHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · couche.
- `.CARTE.MODELE` — Syntaxe · `.MODELE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · modele.
- `.CARTE.HAUTEUR` — Syntaxe · `.HAUTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · hauteur.
- `.CARTE.COULEUR` — Syntaxe · `.COULEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · couleur.
- `.CARTE.MASQUER` — Syntaxe · `.MASQUER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · masquer.
- `.CARTE.AFFICHER` — Syntaxe · `.AFFICHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · afficher.
- `.CARTE.ISOLER` — Syntaxe · `.ISOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · isoler.
- `.CARTE.RETIRER` — Syntaxe · `.RETIRER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · retirer.
- `.CARTE.VIDER` — Syntaxe · `.VIDER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · vider.
- `.CARTE.OPACITE` — Syntaxe · `.OPACITE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · opacite.
- `.CARTE.CACHE` — Syntaxe · `.CACHE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · cache.
- `.CARTE.PRECACHER` — Syntaxe · `.PRECACHER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · precacher.
- `.CARTE.RAYON` — Syntaxe · `.RAYON: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · rayon.
- `.CARTE.PERMANENT` — Syntaxe · `.PERMANENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · permanent.
- `.CARTE.SURVOLER` — Syntaxe · `.SURVOLER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · survoler.
- `.CARTE.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · vitesse.
- `.CARTE.ACTUALISER` — Syntaxe · `.ACTUALISER: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .CARTE — MapChecker · actualiser.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — SNCF — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SNCF > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## SOFTHUB.COMMANDE · experimental

Exécuter une action publiée et exportée depuis Modux.

Script → `ANY`

Graphies · `SOFTHUB.COMMANDE`

### Syntaxe de script

```fauja
SOFTHUB.COMMANDE:
    .SOURCE: valeur  # obligatoire
    .EMPREINTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — texte entre guillemets — SOFTHUB.COMMANDE — Commande exportée depuis Modux.
- `.EMPREINTE`* — Syntaxe · `.EMPREINTE: valeur` (retrait de 4 espaces) — texte entre guillemets — SOFTHUB.COMMANDE — Empreinte des signatures exportée par Modux.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — SOFTHUB.COMMANDE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SOFTHUB.COMMANDE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SOFTHUB.COMMANDE > .RETOUR — Nom à donner au résultat pour le réutiliser.

## SOFTHUB.LISTER · experimental

Lister une catégorie de ressources SoftHUB.

Script → `ANY`

Graphies · `SOFTHUB.LISTER`

### Syntaxe de script

```fauja
SOFTHUB.LISTER:
    .OBJET: valeur  # obligatoire
    .CIBLE: valeur
    .FILTRE: valeur
```

Attributs

- `.OBJET`* — Syntaxe · `.OBJET: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SOFTHUB.LISTER (`LOGICIELS`, `WIDGETS`, `ZONES`, `COMMANDES`, `ACTIONS`, `LOGS`) — Catégorie à lister.
- `.CIBLE` — Syntaxe · `.CIBLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SOFTHUB.LISTER — Logiciel ou * pour les actions.
- `.FILTRE` — Syntaxe · `.FILTRE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SOFTHUB.LISTER — Mots-clés des actions.

## SOFTHUB.LANCER · experimental

Verbe de lancement de logiciel appartenant à SoftHUB.

Script → `ANY`

Graphies · `SOFTHUB.LANCER`

### Syntaxe de script

```fauja
SOFTHUB.LANCER:
    .CIBLE: valeur  # obligatoire
```

Attributs

- `.CIBLE`* — Syntaxe · `.CIBLE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SOFTHUB.LANCER — Logiciel cible à lancer.

Effets · Demander le lancement d'un logiciel à SoftHUB

## SUIVRE · experimental

Suivre un itinéraire sur la carte.

Script → `ANY`

Graphies · `SUIVRE`

### Syntaxe de script

```fauja
SUIVRE:
    .SOURCE: valeur
    .VITESSE: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SUIVRE — MapChecker · source.
- `.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SUIVRE — MapChecker · vitesse.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — SUIVRE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SUIVRE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SUIVRE > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## SOMMER · stable

Somme de nombres.

Script · Commande courte et Modux → `NUMBER`

Graphies · `SOMMER`, `SOMME`

### Syntaxe de script

```fauja
SOMMER:
    .LISTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
SOMMER:
    .LISTE: [1, 2, 3]
```

Modux — `SOMMER LISTE=[1, 2, 3]`

Attributs

- `.LISTE`* — Syntaxe · `.LISTE: valeur` (retrait de 4 espaces) — ARRAY — SOMMER — Liste de nombres.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — SOMMER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SOMMER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SOMMER > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `number`

Pipeline · `— → number`

## SURVOLER · experimental

Survoler un itinéraire à l’altitude choisie.

Script → `ANY`

Graphies · `SURVOLER`

### Syntaxe de script

```fauja
SURVOLER:
    .SOURCE: valeur
    .VITESSE: valeur
    .ALTITUDE: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SURVOLER — MapChecker · source.
- `.VITESSE` — Syntaxe · `.VITESSE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SURVOLER — MapChecker · vitesse.
- `.ALTITUDE` — Syntaxe · `.ALTITUDE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — SURVOLER — MapChecker · altitude.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — SURVOLER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SURVOLER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — SURVOLER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## TELECHARGER · experimental

Télécharger les données sélectionnées.

Script → `ANY`

Graphies · `TELECHARGER`

### Syntaxe de script

```fauja
TELECHARGER:
    .DONNEES:
        .SUJET: valeur
        .VILLE: valeur
        .FORMAT: valeur
        .DEPARTEMENT: valeur
        .REGION: valeur
        .ANNEE: valeur
        .PAGE: valeur
        .PRODUCTEUR: valeur
        .LICENCE: valeur
        .ETIQUETTE: valeur
    .SOURCE: valeur
    .FICHIER: valeur
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.DONNEES` — Syntaxe · `.DONNEES:` (retrait de 4 espaces) — bloc indenté — TELECHARGER — Graphies : `.DATA` — MapChecker · data.
- `.DONNEES.SUJET` — Syntaxe · `.SUJET: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .DONNEES — MapChecker · sujet.
- `.DONNEES.VILLE` — Syntaxe · `.VILLE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .DONNEES — MapChecker · ville.
- `.DONNEES.FORMAT` — Syntaxe · `.FORMAT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .DONNEES — MapChecker · format.
- `.DONNEES.DEPARTEMENT` — Syntaxe · `.DEPARTEMENT: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .DONNEES — MapChecker · departement.
- `.DONNEES.REGION` — Syntaxe · `.REGION: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .DONNEES — MapChecker · region.
- `.DONNEES.ANNEE` — Syntaxe · `.ANNEE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .DONNEES — MapChecker · annee.
- `.DONNEES.PAGE` — Syntaxe · `.PAGE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .DONNEES — MapChecker · page.
- `.DONNEES.PRODUCTEUR` — Syntaxe · `.PRODUCTEUR: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .DONNEES — MapChecker · producteur.
- `.DONNEES.LICENCE` — Syntaxe · `.LICENCE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .DONNEES — MapChecker · licence.
- `.DONNEES.ETIQUETTE` — Syntaxe · `.ETIQUETTE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .DONNEES — Graphies : `.TAG` — MapChecker · tag.
- `.SOURCE` — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — TELECHARGER — MapChecker · source.
- `.FICHIER` — Syntaxe · `.FICHIER: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — TELECHARGER — MapChecker · fichier.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — TELECHARGER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TELECHARGER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · MapChecker

Permissions · network.external

## TESTER · experimental

Générer et vérifier les cas de validation sans exécuter les actions.

Script → `STRING`

Graphies · `TESTER`

### Syntaxe de script

```fauja
TESTER:
    .CHEMIN_FICHIER: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Attributs

- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — TESTER — Script FAUJA local.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — TESTER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TESTER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TESTER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Générer et vérifier les cas de validation sans exécuter les actions

## TEXTE · experimental

Définir un texte.

Catalogue → `ANY`

Graphies · `TEXTE`

### Syntaxe déclarée (catalogue)

```fauja
TEXTE:
    .TEXTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

Non implémenté dans les scripts.

Attributs

- `.TEXTE`* — Syntaxe · `.TEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — TEXTE — Graphies : `.TEXTE_ATTR` — Texte à transformer.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — TEXTE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TEXTE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — TEXTE > .RETOUR — Nom à donner au résultat pour le réutiliser.

## CHRONOMETRER · experimental

Démarrer une mesure de durée.

Script → `ANY`

Graphies · `CHRONOMETRER`

### Syntaxe de script

```fauja
CHRONOMETRER:
    .NOM: valeur  # obligatoire
```

Attributs

- `.NOM`* — Syntaxe · `.NOM: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — CHRONOMETRER — Variable qui recevra la durée.

## TRIER_EXTRAITS · experimental

Ouvrir le tri individuel des extraits d’une vidéo.

Modux interactif → `ANY`

Graphies · `TRIER_EXTRAITS`

### Syntaxe déclarée (catalogue)

```fauja
TRIER_EXTRAITS:
    .URL: valeur  # obligatoire
```

Non implémenté dans les scripts.

Attributs

- `.URL`* — Syntaxe · `.URL: valeur` (retrait de 4 espaces) — texte entre guillemets — TRIER_EXTRAITS — URL de la vidéo.

## DEZIPPER · stable

Extraire une archive ZIP.

Script · Commande courte et Modux → `ARRAY`

Graphies · `DEZIPPER`, `DESARCHIVER`

### Syntaxe de script

```fauja
DEZIPPER:
    .SOURCE: valeur  # obligatoire
    .DESTINATION: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
DEZIPPER:
    .SOURCE: "notes.zip"
    .DESTINATION: "notes"
```

Modux — `DEZIPPER SOURCE="notes.zip" DESTINATION="notes"`

Attributs

- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEZIPPER — Fichier ou fichiers source.
- `.DESTINATION`* — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — DEZIPPER — Chemin de sortie.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — DEZIPPER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — DEZIPPER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — DEZIPPER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Extraire dans un nouveau dossier

JSON · `array[string]`

## MAJUSCULE · stable

Mettre en majuscules.

Script · Commande courte et Modux · Android → `STRING`

Graphies · `MAJUSCULE`

### Syntaxe de script

```fauja
MAJUSCULE:
    .TEXTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
MAJUSCULE:
    .TEXTE: "Bonjour Ada"
```

Modux — `MAJUSCULE TEXTE="Bonjour Ada"`

Attributs

- `.TEXTE`* — Syntaxe · `.TEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — MAJUSCULE — Graphies : `.TEXTE_ATTR` — Texte à transformer.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — MAJUSCULE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MAJUSCULE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — MAJUSCULE > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `string`

Pipeline · `string → string`

## VIDEO · experimental

Chercher des vidéos.

Script · Commande courte et Modux → `ARRAY`

Graphies · `VIDEO`

### Syntaxe de script

```fauja
VIDEO:
    .FICHIER:
        .EXTENSION: valeur
        .CHEMIN_FICHIER: valeur
        .NOM_FICHIER: valeur
        .TYPE:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .NOM:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .TAILLE:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .DATE_CREATION:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .DUREE:
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR:
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT:
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
    .DESTINATION: valeur
    .NUDENET:
        .CLASSE: valeur
        .INTERVALLE: valeur
    .CRITERES:
        .CONDITION:  # répétable selon le parent
            .CHAMP: valeur
            .CHAMPS:
                .TYPE:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .NOM:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .NOM_FICHIER:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .EXTENSION:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .CHEMIN_FICHIER:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .TAILLE:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .SUPERIEUR_A: valeur
                    .SUPERIEUR_OU_EGAL: valeur
                    .INFERIEUR_A: valeur
                    .INFERIEUR_OU_EGAL: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
                .DATE_CREATION:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .COMMENCE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .TERMINE_PAR: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CONTIENT: "texte"
                        .REGEX:
                            .MOTIF: valeur
                    .CORRESPOND: valeur
                .DUREE:
                    .EGAL_A: valeur
                    .DIFFERENT_DE: valeur
                    .SUPERIEUR_A: valeur
                    .SUPERIEUR_OU_EGAL: valeur
                    .INFERIEUR_A: valeur
                    .INFERIEUR_OU_EGAL: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
                        .REGEX:
                            .MOTIF: valeur
            .EGAL_A: valeur
            .DIFFERENT_DE: valeur
            .SUPERIEUR_A: valeur
            .SUPERIEUR_OU_EGAL: valeur
            .INFERIEUR_A: valeur
            .INFERIEUR_OU_EGAL: valeur
            .COMMENCE_PAR: "texte"
                .REGEX:
                    .MOTIF: valeur
            .TERMINE_PAR: "texte"
                .REGEX:
                    .MOTIF: valeur
            .CONTIENT: "texte"
                .REGEX:
                    .MOTIF: valeur
            .CORRESPOND: valeur
        .TOUTES:  # répétable selon le parent, groupe récursif
        .AU_MOINS_UNE:  # répétable selon le parent, groupe récursif
        .NON:  # répétable selon le parent, groupe récursif
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
        .CHAMP: valeur
    .EXTENSION: valeur
    .CHEMIN_FICHIER: valeur
    .NOM_FICHIER: valeur
```

### Filtrer des vidéos avec NudeNet

```fauja
VIDEO:
    .DESTINATION: "videos"
    .NUDENET:
        .CLASSE: FACE_FEMALE ET FACE_MALE
        .INTERVALLE: 2
```

Modux / Modux 3D

`VIDEO DESTINATION="videos" NUDENET CLASSE=FACE_FEMALE ET FACE_MALE INTERVALLE=2`

Sans `NUDENET`, la commande liste les vidéos. `FICHIER` permet de restreindre les fichiers à analyser.

`ET`, `OU`, `SANS` et `XOR` portent sur toutes les classes observées dans la vidéo, même à des instants différents. `XOR` exige exactement une classe parmi les choix.

Par défaut, le modèle analyse une image toutes les deux secondes, dès le début. Un événement bref peut échapper à cet échantillonnage. `INTERVALLE` accepte un nombre positif de secondes ou `NORMAL` pour analyser chaque image.

Dans Modux 3D, F8 bascule les flèches entre commande et résultats. F6 suspend ou reprend la lecture. F7 active ou coupe le son du centre.

Attributs

- `.FICHIER` — Syntaxe · `.FICHIER:` (retrait de 4 espaces) — bloc indenté — VIDEO — Critères de vidéo.
- `.FICHIER.EXTENSION` — Syntaxe · `.EXTENSION: valeur` (retrait de 8 espaces) — extension, par exemple txt — VIDEO > .FICHIER — Extension de fichier à retenir.
- `.FICHIER.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 8 espaces) — chemin d'un fichier entre guillemets — VIDEO > .FICHIER — Chemin de fichier.
- `.FICHIER.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER: valeur` (retrait de 8 espaces) — texte entre guillemets — VIDEO > .FICHIER — Nom du fichier.
- `.FICHIER.TYPE` — Syntaxe · `.TYPE:` (retrait de 8 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .FICHIER — Type de la déclaration ou du contenu.
- `.FICHIER.TYPE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .FICHIER > .TYPE — Valeur exactement égale à celle indiquée.
- `.FICHIER.TYPE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .FICHIER > .TYPE — Valeur différente de celle indiquée.
- `.FICHIER.TYPE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .FICHIER > .TYPE — Valeur strictement supérieure au seuil.
- `.FICHIER.TYPE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .FICHIER > .TYPE — Valeur supérieure ou égale au seuil.
- `.FICHIER.TYPE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .FICHIER > .TYPE — Valeur strictement inférieure au seuil.
- `.FICHIER.TYPE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .FICHIER > .TYPE — Valeur inférieure ou égale au seuil.
- `.FICHIER.TYPE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .FICHIER > .TYPE — Texte attendu au début.
- `.FICHIER.TYPE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .TYPE > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .TYPE > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .FICHIER > .TYPE — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.TYPE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .TYPE > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .TYPE > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .FICHIER > .TYPE — Texte dont la présence est requise.
- `.FICHIER.TYPE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .TYPE > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TYPE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .TYPE > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TYPE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .FICHIER > .TYPE — Motif à rechercher.
- `.FICHIER.NOM` — Syntaxe · `.NOM:` (retrait de 8 espaces) — texte entre guillemets — VIDEO > .FICHIER — Nom à utiliser dans le script.
- `.FICHIER.NOM.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — texte entre guillemets — VIDEO > .FICHIER > .NOM — Valeur exactement égale à celle indiquée.
- `.FICHIER.NOM.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — texte entre guillemets — VIDEO > .FICHIER > .NOM — Valeur différente de celle indiquée.
- `.FICHIER.NOM.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — texte entre guillemets — VIDEO > .FICHIER > .NOM — Valeur strictement supérieure au seuil.
- `.FICHIER.NOM.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — texte entre guillemets — VIDEO > .FICHIER > .NOM — Valeur supérieure ou égale au seuil.
- `.FICHIER.NOM.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — texte entre guillemets — VIDEO > .FICHIER > .NOM — Valeur strictement inférieure au seuil.
- `.FICHIER.NOM.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — texte entre guillemets — VIDEO > .FICHIER > .NOM — Valeur inférieure ou égale au seuil.
- `.FICHIER.NOM.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — texte entre guillemets — VIDEO > .FICHIER > .NOM — Texte attendu au début.
- `.FICHIER.NOM.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .NOM > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .NOM > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — texte entre guillemets — VIDEO > .FICHIER > .NOM — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.NOM.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .NOM > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .NOM > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — texte entre guillemets — VIDEO > .FICHIER > .NOM — Texte dont la présence est requise.
- `.FICHIER.NOM.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .NOM > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.NOM.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .NOM > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.NOM.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — texte entre guillemets — VIDEO > .FICHIER > .NOM — Motif à rechercher.
- `.FICHIER.TAILLE` — Syntaxe · `.TAILLE:` (retrait de 8 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .FICHIER — Taille du fichier.
- `.FICHIER.TAILLE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .FICHIER > .TAILLE — Valeur exactement égale à celle indiquée.
- `.FICHIER.TAILLE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .FICHIER > .TAILLE — Valeur différente de celle indiquée.
- `.FICHIER.TAILLE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .FICHIER > .TAILLE — Valeur strictement supérieure au seuil.
- `.FICHIER.TAILLE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .FICHIER > .TAILLE — Valeur supérieure ou égale au seuil.
- `.FICHIER.TAILLE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .FICHIER > .TAILLE — Valeur strictement inférieure au seuil.
- `.FICHIER.TAILLE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .FICHIER > .TAILLE — Valeur inférieure ou égale au seuil.
- `.FICHIER.TAILLE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .FICHIER > .TAILLE — Texte attendu au début.
- `.FICHIER.TAILLE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .TAILLE > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .TAILLE > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .FICHIER > .TAILLE — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.TAILLE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .TAILLE > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .TAILLE > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .FICHIER > .TAILLE — Texte dont la présence est requise.
- `.FICHIER.TAILLE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .TAILLE > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.TAILLE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .TAILLE > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.TAILLE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .FICHIER > .TAILLE — Motif à rechercher.
- `.FICHIER.DATE_CREATION` — Syntaxe · `.DATE_CREATION:` (retrait de 8 espaces) — date de création — VIDEO > .FICHIER — Date et heure de création.
- `.FICHIER.DATE_CREATION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — date de création — VIDEO > .FICHIER > .DATE_CREATION — Valeur exactement égale à celle indiquée.
- `.FICHIER.DATE_CREATION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — date de création — VIDEO > .FICHIER > .DATE_CREATION — Valeur différente de celle indiquée.
- `.FICHIER.DATE_CREATION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — date de création — VIDEO > .FICHIER > .DATE_CREATION — Valeur strictement supérieure au seuil.
- `.FICHIER.DATE_CREATION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — date de création — VIDEO > .FICHIER > .DATE_CREATION — Valeur supérieure ou égale au seuil.
- `.FICHIER.DATE_CREATION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — date de création — VIDEO > .FICHIER > .DATE_CREATION — Valeur strictement inférieure au seuil.
- `.FICHIER.DATE_CREATION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — date de création — VIDEO > .FICHIER > .DATE_CREATION — Valeur inférieure ou égale au seuil.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — date de création — VIDEO > .FICHIER > .DATE_CREATION — Texte attendu au début.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .DATE_CREATION > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .DATE_CREATION > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — date de création — VIDEO > .FICHIER > .DATE_CREATION — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.DATE_CREATION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .DATE_CREATION > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .DATE_CREATION > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — date de création — VIDEO > .FICHIER > .DATE_CREATION — Texte dont la présence est requise.
- `.FICHIER.DATE_CREATION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .DATE_CREATION > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DATE_CREATION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .DATE_CREATION > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DATE_CREATION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — date de création — VIDEO > .FICHIER > .DATE_CREATION — Motif à rechercher.
- `.FICHIER.DUREE` — Syntaxe · `.DUREE:` (retrait de 8 espaces) — nombre — VIDEO > .FICHIER — Durée en secondes.
- `.FICHIER.DUREE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — nombre — VIDEO > .FICHIER > .DUREE — Valeur exactement égale à celle indiquée.
- `.FICHIER.DUREE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — nombre — VIDEO > .FICHIER > .DUREE — Valeur différente de celle indiquée.
- `.FICHIER.DUREE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — nombre — VIDEO > .FICHIER > .DUREE — Valeur strictement supérieure au seuil.
- `.FICHIER.DUREE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — nombre — VIDEO > .FICHIER > .DUREE — Valeur supérieure ou égale au seuil.
- `.FICHIER.DUREE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — nombre — VIDEO > .FICHIER > .DUREE — Valeur strictement inférieure au seuil.
- `.FICHIER.DUREE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — nombre — VIDEO > .FICHIER > .DUREE — Valeur inférieure ou égale au seuil.
- `.FICHIER.DUREE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR:` (retrait de 12 espaces) — nombre — VIDEO > .FICHIER > .DUREE — Texte attendu au début.
- `.FICHIER.DUREE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .DUREE > .COMMENCE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DUREE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .DUREE > .COMMENCE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DUREE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR:` (retrait de 12 espaces) — nombre — VIDEO > .FICHIER > .DUREE — Graphies : `.FINIT_PAR` — Texte attendu à la fin.
- `.FICHIER.DUREE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .DUREE > .TERMINE_PAR — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DUREE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .DUREE > .TERMINE_PAR > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DUREE.CONTIENT` — Syntaxe · `.CONTIENT:` (retrait de 12 espaces) — nombre — VIDEO > .FICHIER > .DUREE — Texte dont la présence est requise.
- `.FICHIER.DUREE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .FICHIER > .DUREE > .CONTIENT — Filtrer à l’aide d’une expression régulière.
- `.FICHIER.DUREE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .FICHIER > .DUREE > .CONTIENT > .REGEX — Nom d’un motif ou expression régulière.
- `.FICHIER.DUREE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — nombre — VIDEO > .FICHIER > .DUREE — Motif à rechercher.
- `.DESTINATION` — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — chemin d'un dossier entre guillemets — VIDEO — Dossier racine.
- `.NUDENET` — Syntaxe · `.NUDENET:` (retrait de 4 espaces) — bloc indenté — VIDEO — Cumuler les classes détectées sur toute la vidéo, même à des instants différents.
- `.NUDENET.CLASSE` — Syntaxe · `.CLASSE: valeur` (retrait de 8 espaces) — NUDENET_CLASS — VIDEO > .NUDENET (`VISAGE_FEMININ`, `VISAGE_MASCULIN`, `VENTRE_COUVERT`, `VENTRE_DECOUVERT`, `AISSELLES_COUVERTES`, `AISSELLES_DECOUVERTES`, `PIEDS_COUVERTS`, `PIEDS_DECOUVERTS`, `FESSES_COUVERTES`, `FESSES_DECOUVERTES`, `ANUS_COUVERT`, `ANUS_DECOUVERT`, `POITRINE_FEMININE_COUVERTE`, `POITRINE_FEMININE_DECOUVERTE`, `POITRINE_MASCULINE_DECOUVERTE`, `PARTIES_GENITALES_FEMININES_COUVERTES`, `PARTIES_GENITALES_FEMININES_DECOUVERTES`, `PARTIES_GENITALES_MASCULINES_DECOUVERTES`) — Classes par image ou par vidéo entière. ET exige toutes les classes, OU au moins une, XOR exactement une. SANS exclut. Une liste vaut OU.
- `.NUDENET.INTERVALLE` — Syntaxe · `.INTERVALLE: valeur` (retrait de 8 espaces) — NUDENET_INTERVAL — VIDEO > .NUDENET — Secondes entre deux analyses (2 par défaut). NORMAL analyse chaque image.
- `.CRITERES` — Syntaxe · `.CRITERES:` (retrait de 4 espaces) — bloc indenté (pas de valeur sur cette ligne) — VIDEO — Filtre les résultats. Placez exactement une CONDITION ou un groupe TOUTES, AU_MOINS_UNE ou NON sous ce bloc.
- `.CRITERES.CONDITION`[] — Syntaxe · `.CONDITION:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — VIDEO > .CRITERES — Choisissez un seul sélecteur. Avec CHAMPS, placez l’opérateur sous la propriété choisie. Avec CHAMP, placez un seul opérateur au même niveau.
- `.CRITERES.CONDITION.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION — Nom de la propriété à comparer dans la forme courte du test, par exemple FILENAME ou SIZE.
- `.CRITERES.CONDITION.CHAMPS` — Syntaxe · `.CHAMPS:` (retrait de 12 espaces) — bloc indenté (pas de valeur sur cette ligne) — VIDEO > .CRITERES > .CONDITION — Choisit la propriété à comparer : placez son opérateur sous le nom de la propriété.
- `.CRITERES.CONDITION.CHAMPS.TYPE` — Syntaxe · `.TYPE:` (retrait de 16 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER · bloc de comparaison indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS — Compare la catégorie détectée à partir du type de média du fichier : IMAGE, VIDEO ou FICHIER.
- `.CRITERES.CONDITION.CHAMPS.TYPE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TYPE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — catégorie de fichier IMAGE, VIDEO ou FICHIER — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TYPE — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.NOM` — Syntaxe · `.NOM:` (retrait de 16 espaces) — texte entre guillemets · bloc de comparaison indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS — Compare le nom complet du fichier, extension comprise (par exemple large.txt).
- `.CRITERES.CONDITION.CHAMPS.NOM.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — texte entre guillemets — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — texte entre guillemets — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — texte entre guillemets — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER:` (retrait de 16 espaces) — texte entre guillemets · bloc de comparaison indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS — Compare le nom du fichier sans son extension (par exemple large pour large.txt).
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — texte entre guillemets — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — texte entre guillemets — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.NOM_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — texte entre guillemets — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .NOM_FICHIER — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION` — Syntaxe · `.EXTENSION:` (retrait de 16 espaces) — extension, par exemple txt · bloc de comparaison indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS — Compare l’extension sans le point, par exemple txt. Les tests d’égalité ignorent la casse.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — extension, par exemple txt — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — extension, par exemple txt — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.EXTENSION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — extension, par exemple txt — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .EXTENSION — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER:` (retrait de 16 espaces) — chemin d'un fichier entre guillemets · bloc de comparaison indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS — Compare le chemin complet du fichier.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.CHEMIN_FICHIER.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — chemin d'un fichier entre guillemets — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .CHEMIN_FICHIER — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.TAILLE` — Syntaxe · `.TAILLE:` (retrait de 16 espaces) — taille de fichier : entier en octets, par exemple 3 · bloc de comparaison indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS — Compare la taille du fichier. Un entier sans unité représente un nombre d'octets.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — taille de fichier : entier en octets, par exemple 3 — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Vérifie le début du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Vérifie que le texte contient la valeur indiquée. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.TAILLE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .TAILLE — Compare le texte à une expression régulière. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION` — Syntaxe · `.DATE_CREATION:` (retrait de 16 espaces) — date de création · bloc de comparaison indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS — Compare la date de création du fichier lorsqu’elle est disponible, sous la forme textuelle ISO AAAA-MM-JJTHH:MM:SS.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — date de création — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — date de création — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement supérieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs supérieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient uniquement les valeurs strictement inférieures au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Retient les valeurs inférieures ou égales au seuil. — Forme refusée : comparaison numérique incompatible avec le champ texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie le début du texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DATE_CREATION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — date de création — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DATE_CREATION — Compare le texte à une expression régulière.
- `.CRITERES.CONDITION.CHAMPS.DUREE` — Syntaxe · `.DUREE:` (retrait de 16 espaces) — nombre · bloc de comparaison indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS — Compare la durée de la vidéo en secondes.
- `.CRITERES.CONDITION.CHAMPS.DUREE.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 20 espaces) — nombre — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DUREE.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 20 espaces) — nombre — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.CHAMPS.DUREE.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 20 espaces) — nombre — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.DUREE.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — nombre — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.DUREE.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 20 espaces) — nombre — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.CHAMPS.DUREE.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 20 espaces) — nombre — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.CHAMPS.DUREE.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE — Vérifie le début du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DUREE.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DUREE.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DUREE.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE — Graphies : `.FINIT_PAR` — Vérifie la fin du texte. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DUREE.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DUREE.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DUREE.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE — Vérifie que le texte contient la valeur indiquée. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.CHAMPS.DUREE.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 24 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CHAMPS.DUREE.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 28 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CHAMPS.DUREE.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 20 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION > .CHAMPS > .DUREE — Compare le texte à une expression régulière. — Forme refusée : opérateur textuel incompatible avec le champ numérique.
- `.CRITERES.CONDITION.VALEUR` — Syntaxe · `.VALEUR: valeur` (retrait de 12 espaces) — non accepté dans ce contexte — VIDEO > .CRITERES > .CONDITION — Valeur à comparer, littérale ou issue d’une variable %NOM. Ajoutez exactement un opérateur au même niveau. — Forme refusée : champ réservé à un autre contexte de condition.
- `.CRITERES.CONDITION.EGAL_A` — Syntaxe · `.EGAL_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION — Accepte les valeurs égales à celle indiquée.
- `.CRITERES.CONDITION.DIFFERENT_DE` — Syntaxe · `.DIFFERENT_DE: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION — Accepte les valeurs différentes de celle indiquée.
- `.CRITERES.CONDITION.SUPERIEUR_A` — Syntaxe · `.SUPERIEUR_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION — Retient uniquement les valeurs strictement supérieures au seuil.
- `.CRITERES.CONDITION.SUPERIEUR_OU_EGAL` — Syntaxe · `.SUPERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION — Retient les valeurs supérieures ou égales au seuil.
- `.CRITERES.CONDITION.INFERIEUR_A` — Syntaxe · `.INFERIEUR_A: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION — Retient uniquement les valeurs strictement inférieures au seuil.
- `.CRITERES.CONDITION.INFERIEUR_OU_EGAL` — Syntaxe · `.INFERIEUR_OU_EGAL: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION — Retient les valeurs inférieures ou égales au seuil.
- `.CRITERES.CONDITION.COMMENCE_PAR` — Syntaxe · `.COMMENCE_PAR: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION — Vérifie le début du texte.
- `.CRITERES.CONDITION.COMMENCE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .COMMENCE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.COMMENCE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .COMMENCE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.TERMINE_PAR` — Syntaxe · `.TERMINE_PAR: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION — Graphies : `.FINIT_PAR` — Vérifie la fin du texte.
- `.CRITERES.CONDITION.TERMINE_PAR.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .TERMINE_PAR — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.TERMINE_PAR.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .TERMINE_PAR > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CONTIENT` — Syntaxe · `.CONTIENT: "texte"` (retrait de 12 espaces) — texte ou bloc REGEX > MOTIF — VIDEO > .CRITERES > .CONDITION — Vérifie que le texte contient la valeur indiquée.
- `.CRITERES.CONDITION.CONTIENT.REGEX` — Syntaxe · `.REGEX:` (retrait de 16 espaces) — bloc indenté — VIDEO > .CRITERES > .CONDITION > .CONTIENT — Remplace la comparaison littérale par un motif.
- `.CRITERES.CONDITION.CONTIENT.REGEX.MOTIF` — Syntaxe · `.MOTIF: valeur` (retrait de 20 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION > .CONTIENT > .REGEX — Indique le nom du motif ou l'expression régulière à utiliser.
- `.CRITERES.CONDITION.CORRESPOND` — Syntaxe · `.CORRESPOND: valeur` (retrait de 12 espaces) — type non précisé par le catalogue — VIDEO > .CRITERES > .CONDITION — Compare le texte à une expression régulière.
- `.CRITERES.TOUTES`[]… — Syntaxe · `.TOUTES:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — VIDEO > .CRITERES — Valide le groupe seulement si tous ses tests et sous-groupes réussissent. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.CRITERES.AU_MOINS_UNE`[]… — Syntaxe · `.AU_MOINS_UNE:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — VIDEO > .CRITERES — Valide le groupe dès qu'un de ses tests ou sous-groupes réussit. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.CRITERES.NON`[]… — Syntaxe · `.NON:` (retrait de 8 espaces) — bloc indenté (pas de valeur sur cette ligne) — VIDEO > .CRITERES — Inverse le résultat de l’unique condition ou groupe placé sous ce bloc. Les sous-groupes reprennent CONDITION, TOUTES, AU_MOINS_UNE et NON.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — VIDEO — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — VIDEO > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`, `CONSOLE_ACTIF`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — VIDEO > .RETOUR — Nom à donner au résultat pour le réutiliser.
- `.RETOUR.CHAMP` — Syntaxe · `.CHAMP: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — VIDEO > .RETOUR — Champ à lire, FILEPATH par défaut.
- `.EXTENSION` — Syntaxe · `.EXTENSION: valeur` (retrait de 4 espaces) — extension, par exemple txt — VIDEO — Extension de fichier à retenir.
- `.CHEMIN_FICHIER` — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — VIDEO — Chemin de fichier.
- `.NOM_FICHIER` — Syntaxe · `.NOM_FICHIER: valeur` (retrait de 4 espaces) — texte entre guillemets — VIDEO — Nom du fichier.

Effets · Parcourir les vidéos du dossier choisi

JSON · `array[string]`

Pipeline · `— → array[string]`

## ATTENDRE · stable

Attendre une durée en secondes, avec annulation.

Script · Commande courte et Modux → `NUMBER`

Graphies · `ATTENDRE`

### Syntaxe de script

```fauja
ATTENDRE:
    .DUREE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
ATTENDRE:
    .DUREE: 0.01
```

Modux — `ATTENDRE DUREE=0.01`

Attributs

- `.DUREE`* — Syntaxe · `.DUREE: valeur` (retrait de 4 espaces) — nombre — ATTENDRE — Secondes à attendre.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — ATTENDRE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ATTENDRE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ATTENDRE > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Attendre la durée demandée

JSON · `number`

## NOMBRE_MOTS · stable

Compter les mots.

Script · Commande courte et Modux · Android → `INTEGER`

Graphies · `NOMBRE_MOTS`

### Syntaxe de script

```fauja
NOMBRE_MOTS:
    .TEXTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
NOMBRE_MOTS:
    .TEXTE: "Bonjour Ada"
```

Modux — `NOMBRE_MOTS TEXTE="Bonjour Ada"`

Attributs

- `.TEXTE`* — Syntaxe · `.TEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — NOMBRE_MOTS — Graphies : `.TEXTE_ATTR` — Texte à transformer.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — NOMBRE_MOTS — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — NOMBRE_MOTS > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — NOMBRE_MOTS > .RETOUR — Nom à donner au résultat pour le réutiliser.

JSON · `integer`

Pipeline · `string → integer`

## ECRIRE · stable

Créer un fichier texte UTF-8 sans écrasement.

Script · Commande courte et Modux → `FILEPATH`

Graphies · `ECRIRE`

### Syntaxe de script

```fauja
ECRIRE:
    .CHEMIN_FICHIER: valeur  # obligatoire
    .TEXTE: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
ECRIRE:
    .CHEMIN_FICHIER: "note.txt"
    .TEXTE: "OK"
```

Modux — `ECRIRE CHEMIN_FICHIER="note.txt" TEXTE="OK"`

Attributs

- `.CHEMIN_FICHIER`* — Syntaxe · `.CHEMIN_FICHIER: valeur` (retrait de 4 espaces) — chemin d'un fichier entre guillemets — ECRIRE — Nouveau fichier.
- `.TEXTE`* — Syntaxe · `.TEXTE: valeur` (retrait de 4 espaces) — texte entre guillemets — ECRIRE — Graphies : `.TEXTE_ATTR` — Texte à écrire.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — ECRIRE — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ECRIRE > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ECRIRE > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Créer un fichier sans écraser la cible

JSON · `string`

## ZIPPER · stable

Créer une archive ZIP.

Script · Commande courte et Modux → `STRING`

Graphies · `ZIPPER`, `ARCHIVER`

### Syntaxe de script

```fauja
ZIPPER:
    .SOURCE: valeur  # obligatoire
    .DESTINATION: valeur  # obligatoire
    .RETOUR:
        .MODE: valeur
        .DANS: valeur
```

```fauja
ZIPPER:
    .SOURCE: "note.txt"
    .DESTINATION: "notes.zip"
```

Modux — `ZIPPER SOURCE="note.txt" DESTINATION="notes.zip"`

Attributs

- `.SOURCE`* — Syntaxe · `.SOURCE: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ZIPPER — Fichier ou fichiers source.
- `.DESTINATION`* — Syntaxe · `.DESTINATION: valeur` (retrait de 4 espaces) — type non précisé par le catalogue — ZIPPER — Chemin de sortie.
- `.RETOUR` — Syntaxe · `.RETOUR:` (retrait de 4 espaces) — bloc indenté — ZIPPER — Graphies : `.RETOURNER` — Restitution du résultat.
- `.RETOUR.MODE` — Syntaxe · `.MODE: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ZIPPER > .RETOUR (`NORMAL`, `STOCKER`, `RETOURNER_ET_STOCKER`) — Mode de traitement.
- `.RETOUR.DANS` — Syntaxe · `.DANS: valeur` (retrait de 8 espaces) — type non précisé par le catalogue — ZIPPER > .RETOUR — Nom à donner au résultat pour le réutiliser.

Effets · Créer une archive ZIP

JSON · `string`
