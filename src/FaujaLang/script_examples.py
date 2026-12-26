# SPDX-License-Identifier: MPL-2.0
"""Exemples FAUJA complets affichés par le créateur visuel."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ScriptExample:
    title: str
    files: tuple[tuple[str, str], ...]


def _single_file(title, source):
    return ScriptExample(title, (("main.fja", source.strip() + "\n"),))


_EXAMPLES = {
    "RESEAU.FTP.CONNECTER": (
        _single_file("Ouvrir un profil de test", 'RESEAU.FTP.CONNECTER:\n    .PROFIL: "Exemple"'),
        _single_file("Ouvrir le profil des archives", 'RESEAU.FTP.CONNECTER:\n    .PROFIL: "Archives"'),
    ),
    "GEO.CHERCHER": (
        _single_file("Trouver une ville", 'GEO.CHERCHER:\n    .LIEU: "Lyon"'),
        _single_file("Trouver une gare", 'GEO.CHERCHER:\n    .LIEU: "Gare de Nantes"'),
    ),
    "ITINERAIRE": (
        _single_file("Relier deux villes", 'ITINERAIRE:\n    .DE: "Nantes"\n    .A: "Rennes"'),
        _single_file("Tracer une ligne directe", 'ITINERAIRE:\n    .DE: "Lyon"\n    .A: "Paris"\n    .MODE: DIRECT'),
    ),
    "GEO.IMPORTER": tuple(
        ScriptExample("Importer " + name, (
            ("main.fja", f'GEO.IMPORTER:\n    .GEOJSON: "{name}.geojson"\n    .NOM: "{name}"\n'),
            (name + ".geojson", '{"type":"FeatureCollection","features":['
             '{"type":"Feature","properties":{},"geometry":{"type":"Point","coordinates":'
             + coords + '}}]}\n'),
        )) for name, coords in (("Lyon", "[4.84,45.76]"), ("Nantes", "[-1.55,47.22]"))),
    "CHOISIR": (
        _single_file("Premier résultat", "CHOISIR:\n    .NUMERO: 1"),
        _single_file("Deuxième résultat", "CHOISIR:\n    .NUMERO: 2"),
    ),
    "CROISER": (
        _single_file("Arrêts proches des parcs", 'CROISER:\n    .SOURCE: "Arrets"\n    .AVEC: "Parcs"\n    .RAYON: 200m'),
        _single_file("Gares proches des musées", 'CROISER:\n    .SOURCE: "Gares"\n    .AVEC: "Musees"\n    .RAYON: 1km'),
    ),
    "ISOCHRONE": (
        _single_file("Dix minutes depuis Nantes", 'ISOCHRONE:\n    .DE: "Nantes"\n    .DUREE: 10min'),
        _single_file("Vingt minutes depuis Rennes", 'ISOCHRONE:\n    .DE: "Rennes"\n    .DUREE: 20min'),
    ),
    "RESEAU.PING": (
        _single_file("Vérifier la boucle locale IPv4", '''\
# Envoie une sonde au poste sur lequel le script s’exécute.
RESEAU.PING:
    .HOTE: "127.0.0.1"
    .NOMBRE: 1
    .FAMILLE: IPV4'''),
        _single_file("Vérifier la boucle locale IPv6", '''\
RESEAU.PING:
    .HOTE: "::1"
    .NOMBRE: 1
    .FAMILLE: IPV6'''),
    ),
    "RESEAU.NETSTAT": (
        _single_file("Lister les ports TCP locaux en écoute", '''\
RESEAU.NETSTAT:
    .PROTOCOLE: TCP
    .ETAT: Listen
    .PROCESSUS: NON'''),
        _single_file("Lister les points d’écoute UDP locaux", '''\
RESEAU.NETSTAT:
    .PROTOCOLE: UDP
    .PROCESSUS: NON'''),
    ),
    "RESEAU.IPCONFIG": (
        _single_file("Lire les interfaces IPv4 actives", '''\
# Vérifiez les adresses des interfaces actives du poste Windows.
RESEAU.IPCONFIG:
    .FAMILLE: IPV4
    .INCLURE_INACTIVES: NON'''),
        _single_file("Inventorier aussi les interfaces IPv6 inactives", '''\
RESEAU.IPCONFIG:
    .FAMILLE: IPV6
    .INCLURE_INACTIVES: OUI'''),
    ),
    "RESEAU.ROUTES": (
        _single_file("Lire la table de routage IPv4", '''\
RESEAU.ROUTES:
    .FAMILLE: IPV4'''),
        _single_file("Trouver la route de la boucle locale IPv6", '''\
# Consulte le choix de Windows pour ::1, sans envoyer de paquet.
RESEAU.ROUTES:
    .FAMILLE: IPV6
    .DESTINATION: "::1"'''),
    ),
    "RESEAU.VOISINS": (
        _single_file("Lire les voisins IPv4 en cache", '''\
# Interroge le cache local, sans sonder les autres machines.
RESEAU.VOISINS:
    .FAMILLE: IPV4'''),
        _single_file("Lire les voisins IPv6 en cache", '''\
RESEAU.VOISINS:
    .FAMILLE: IPV6'''),
    ),
    "RESEAU.VPN_LISTER": (
        _single_file("Inventorier les profils VPN Windows", '''\
RESEAU.VPN_LISTER:
    .FOURNISSEUR: WINDOWS
    .ETAT: TOUS'''),
        _single_file("Vérifier quels VPN sont connectés", '''\
# La liste peut être vide si aucun VPN Windows n’est connecté.
RESEAU.VPN_LISTER:
    .FOURNISSEUR: WINDOWS
    .ETAT: CONNECTES'''),
    ),
    "RESEAU.CAPTURER": (
        _single_file("Capturer et convertir en SQLite", '''\
RESEAU.CAPTURER:
    .INTERFACE: 1
    .DESTINATION: "diagnostic.pcapng"
    .DUREE: 30
    .ECRIRE_SQLITE:
        .DESTINATION: "reseau.db"'''),
        _single_file("Lister les captures actives", '''\
RESEAU.CAPTURER:
    .LISTER: ACTIVES'''),
    ),
    "REGEX": (
        ScriptExample("Extraire les adresses électroniques d’un fichier", (
            ("main.fja", '''REGEX:
    .MOTIF: EMAIL
    .SOURCE:
        .FICHIER: "contacts.txt"
'''),
            ("contacts.txt", "Contact : bonjour@example.org\n"),
        )),
        ScriptExample("Chercher des références de facture", (
            ("main.fja", '''CHERCHER:
    .REGEX:
        .MOTIF: "FAC-[0-9]+"
        .SOURCE:
            .DOSSIER: "factures"
            .RECURSIF: VRAI
'''),
            ("factures/novembre/index.txt", "Facture FAC-12345\n"),
        )),
    ),
    "MICRO": (
        _single_file("Enregistrer vingt secondes", '''\
MICRO:
    .DUREE: 20s'''),
        _single_file("Créer une voix et lire une phrase", '''\
MICRO:
    .DUREE: 20s
    .NOM_VOIX: DEMO
    .TEXTE_A_LIRE: "Bienvenue dans Modux."'''),
    ),
    "EXTRAIRE": (
        _single_file("Identifier les visages extraits", '''\
EXTRAIRE:
    .TYPE: VISAGES
    .SOURCE: "photo.jpg"
    .IDENTIFIER: OUI'''),
        _single_file("Changer le fond de la première personne", '''\
EXTRAIRE:
    .TYPE: PERSONNE
    .SOURCE: "photo.jpg"
    .INDEX: 1
    .DOSSIER: "fonds"
    .ARRIERE_PLAN: "canal.jpg"'''),
    ),
    "IDENTIFIER": (
        _single_file("Identifier une photo avec Reco", '''\
IDENTIFIER:
    .TYPE: VISAGE
    .REFERENCE:
        .FICHIER: "D:/Photos/personne.jpg"'''),
        _single_file("Conserver le résultat de reconnaissance", '''\
IDENTIFIER:
    .TYPE: VISAGE
    .REFERENCE:
        .FICHIER: "D:/Photos/personne.png"
    .RETURN:
        .MODE: STORE
        .AS: PERSONNE
DISPLAY:
    .TEXT: %PERSONNE'''),
    ),
    "SOFTHUB.RUN": (
        _single_file("Ouvrir un logiciel", '''\
SOFTHUB.RUN:
    .TARGET: "VideoMaker"'''),
        _single_file("Ouvrir FAUJA", '''\
SOFTHUB.RUN:
    .TARGET: "FAUJA"'''),
    ),
    "SOFTHUB.LIST": (
        _single_file("Voir les logiciels", '''\
SOFTHUB.LIST:
    .OBJECT: LOGICIELS'''),
        _single_file("Voir les commandes", '''\
SOFTHUB.LIST:
    .OBJECT: COMMANDES'''),
        _single_file("Voir les journaux", '''\
SOFTHUB.LIST:
    .OBJECT: LOGS'''),
    ),
    "SOFTHUB.COMMAND": (
        _single_file("Lister les entrées audio", '''\
SOFTHUB.COMMANDE:
    .SOURCE: audiomaker INPUT_DEVICES
    .EMPREINTE: 8303bad9f2cc17c0c4e8196e62597cbb2a9d5eaf43181e6a969634e9adf15317'''),
        _single_file("Lister les modules FaujaOS", '''\
SOFTHUB.COMMANDE:
    .SOURCE: faujaos MODULES
    .EMPREINTE: 8b02905a4eb92ae2b18aba55f70d83711dc93e6e3ad275d2c6b43fe942124c17'''),
    ),
    "MODUX.COMMAND": (
        _single_file("Transformer un texte", '''\
MODUX.COMMANDE:
    .SOURCE: MAJUSCULE TEXTE="bonjour"'''),
        _single_file("Relancer un pipe", '''\
MODUX.COMMANDE:
    .SOURCE: MAJUSCULE TEXTE="bonjour" | MINUSCULE'''),
    ),
    "UPPER": (
        _single_file("Une phrase", '''\
UPPER:
    .TEXT: "Bonjour, le monde !"'''),
        _single_file("Des accents", '''\
UPPER:
    .TEXT: "déjà prêt pour l'été"'''),
        _single_file("Garder le résultat", '''\
UPPER:
    .TEXT: "fauja simplifie les scripts"
    .RETURN:
        .MODE: STORE
        .AS: TITRE
DISPLAY:
    .TEXT: %TITRE'''),
    ),
    "LOWER": (
        _single_file("Un titre", '''\
LOWER:
    .TEXT: "LES OISEAUX REVIENNENT"
    .RETURN:
        .MODE: STOCKER
        .AS: TEXTE_MIN
DISPLAY:
    .TEXT: %TEXTE_MIN'''),
        _single_file("Une adresse", '''\
LOWER:
    .TEXT: "CONTACT@EXEMPLE.FR"'''),
    ),
    "CAPITALIZE": (
        _single_file("Une phrase", '''\
CAPITALIZE:
    .TEXT: "demain, nous partons."
    .RETURN:
        .MODE: RETURN_STORE
        .AS: PHRASE
DISPLAY:
    .TEXT: %PHRASE'''),
        _single_file("Un nom propre", '''\
CAPITALIZE:
    .TEXT: "marie curie"'''),
    ),
    "WORDCOUNT": (
        _single_file("Compter une phrase", '''\
WORDCOUNT:
    .TEXT: "FAUJA transforme des idées en actions."
    .RETURN:
        .MODE: NORMAL'''),
        _single_file("Compter plusieurs lignes", '''\
WORDCOUNT:
    .TEXT: "Un script, deux actions et trois résultats."'''),
    ),
    "CONCATENATE_WAV": (
        _single_file("Assembler deux prises WAV", '''\
# Placez les deux fichiers PCM dans le dossier du script.
CONCATENER_WAV:
    .SOURCE: ["prise-1.wav", "prise-2.wav"]
    .DESTINATION: "assemblage.wav"'''),
        _single_file("Assembler trois prises dans leur ordre", '''\
# Placez trois WAV de même fréquence, résolution et nombre de canaux dans prises/.
CONCATENER_WAV:
    .SOURCE: ["prises/introduction.wav", "prises/interview.wav", "prises/conclusion.wav"]
    .DESTINATION: "entretien.wav"'''),
    ),
    "CHATGPT": (
        _single_file("Résumer une note de réunion", '''\
CHATGPT:
    .TEXTE: "Résume en deux phrases cette note : la réunion est déplacée à jeudi. Le compte rendu doit être commenté vendredi."'''),
        _single_file("Préciser un résumé avec une question de suivi", '''\
CHATGPT:
    .TEXTE: "Résume cette note : Nora prépare le compte rendu jeudi. Sami relit le document vendredi."
CHATGPT:
    .MODE: SUIVI
    .TEXTE: "Donne maintenant seulement les personnes, leurs actions et les échéances."'''),
    ),
    "RETURN": (
        ScriptExample("Afficher le nom du fichier sélectionné", (
            ("main.fja", '''MODUX.COMMANDE:
    .SOURCE: SEARCH FILE.EXT=txt
RETOUR:
    .MODE: CONSOLE_ACTIF
    .CHAMP: FILENAME
    .DANS: NOM_CHOISI
AFFICHER:
    .TEXTE: %NOM_CHOISI
'''),
            ("exemple.txt", "Texte de démonstration\n"),
            ("autre.txt", "Autre texte de démonstration\n"),
        )),
        _single_file("Réutiliser la largeur de l’image sélectionnée", '''\
# Sélectionner une image dans les résultats quand le script le demande.
RETOUR:
    .MODE: CONSOLE_ACTIF
    .CHAMP: LARGEUR
    .DANS: LARGEUR_CHOISIE
AFFICHER:
    .TEXTE: %LARGEUR_CHOISIE'''),
    ),
    "DISPLAY": (
        _single_file("Afficher un message", '''\
DISPLAY:
    .TEXT: "Bienvenue dans FAUJA !"'''),
        _single_file("Afficher une consigne", '''\
DISPLAY:
    .TEXT: "Vérifiez les fichiers avant de continuer."'''),
        ScriptExample("Afficher le contenu d'un fichier", (
            ("main.fja", '''DISPLAY:
    .FILEPATH: "message.txt"
    .RETURN:
        .MODE: RETOURNER_ET_STOCKER
        .AS: CONTENU
WORDCOUNT:
    .TEXT: %CONTENU
    .RETURN:
        .MODE: NORMAL
'''),
            ("message.txt", "Bienvenue dans le guide FAUJA.\n"),
        )),
    ),
    "READ": (
        ScriptExample("Lire puis afficher une note", (
            ("main.fja", '''READ:
    .FILEPATH: "notes.txt"
    .ENCODING: utf-8
    .RETURN:
        .MODE: STORE
        .AS: NOTE
DISPLAY:
    .TEXT: %NOTE
'''),
            ("notes.txt", "Pensez à enregistrer votre travail.\n"),
        )),
        ScriptExample("Lire un petit fichier", (
            ("main.fja", '''READ:
    .FILEPATH: "bonjour.txt"
    .ENCODING: utf-8
'''),
            ("bonjour.txt", "Bonjour !\n"),
        )),
    ),
    "CONFIGURE": (
        _single_file("Choisir le venv du script", '''\
# Remplacer ce chemin par la racine d’un venv existant.
CONFIGURER:
    .ENVIRONNEMENT: "C:/projet/.venv"'''),
        ScriptExample("Importer une fonction avec le venv choisi", (
            ("main.fja", '''# Remplacer ce chemin par la racine d’un venv existant.
CONFIGURER:
    .ENVIRONNEMENT: "C:/projet/.venv"
IMPORTER:
    .MODULE: "message.py"
    .FONCTION: saluer
    .NOM: SALUER
SALUER:
    .NOM: "FAUJA"
'''),
            ("message.py", '''def saluer(nom):
    return f"Bonjour {nom} depuis Python"
'''),
        )),
    ),
    "IMPORT": (
        ScriptExample("Importer une fonction", (
            ("main.fja", 'IMPORT:\n    .MODULE: "tools.py"\n'
             '    .FUNCTION: greet\n    .NAME: GREET\n'),
            ("tools.py", 'def greet(name: str) -> str:\n    return f"Bonjour {name}"\n'),
        )),
        ScriptExample("Importer un calcul", (
            ("main.fja", 'IMPORT:\n    .MODULE: "math_tools.py"\n'
             '    .FUNCTION: double\n    .NAME: DOUBLE\n'),
            ("math_tools.py", 'def double(value: int) -> int:\n    return value * 2\n'),
        )),
    ),
    "SEARCH": (
        ScriptExample("Retrouver les notes de réunion dans les sous-dossiers", (
            ("main.fja", 'CHERCHER:\n    .FICHIER:\n        .EXTENSION: txt\n'
                         '    .DESTINATION: "reunions"\n'),
            ("reunions/lundi/decisions.txt", "Valider les couleurs avec l’équipe.\n"),
            ("reunions/jeudi/suivi.txt", "Relire les décisions du lundi.\n"),
            ("reunions/agenda.csv", "jour,sujet\nlundi,identité visuelle\n"),
        )),
        ScriptExample("Isoler les relevés de factures d’un dossier", (
            ("main.fja", 'CHERCHER:\n    .FICHIER:\n        .NOM_FICHIER: "facture"\n'
                         '        .EXTENSION: csv\n    .DESTINATION: "comptabilite"\n'),
            ("comptabilite/factures-novembre.csv", "reference,montant\nF-22,120.00\n"),
            ("comptabilite/paiements.csv", "reference,montant\nP-16,120.00\n"),
            ("comptabilite/brouillon-facture.txt", "Montant à vérifier.\n"),
        )),
        ScriptExample("Identifier les journaux de plus de 80 octets", (
            ("main.fja", 'SEARCH:\n    .FILE:\n        .EXT: txt\n'
                         '        .SIZE:\n            .GREATER_THAN: 80\n    .DESTINATION: "journaux"\n'),
            ("journaux/demarrage.txt", "09:00 Démarrage terminé.\n"),
            ("journaux/traitement.txt", "09:15 Chargement des documents du service.\n"
                                      "09:18 Vérification des noms et des dates.\n"
                                      "09:22 Rapport de contrôle prêt pour la relecture.\n"),
        )),
        _single_file("Brouiller les visages détectés sur des copies", """\
CHERCHER:
    .DESTINATION: "photos"
    .NUDENET:
        .CLASSE: [FACE_FEMALE, FACE_MALE]
        .BROUILLER: VRAI
    .FICHIER:
        .EXTENSION: [JPG, PNG]"""),
    ),
    "IMAGE": (
        _single_file("Images d'un dossier", '''\
IMAGE:
    .FILE:
        .EXT: png
    .DESTINATION: "C:/Photos"'''),
        _single_file("Images JPEG", '''\
IMAGE:
    .FILE:
        .EXT: jpg
    .DESTINATION: "C:/Vacances"'''),
    ),
    "VIDEO": (
        _single_file("Deux classes détectées sur la vidéo", '''\
VIDEO:
    .DESTINATION: "C:/Vidéos"
    .NUDENET:
        .CLASSE: FACE_FEMALE ET FACE_MALE
        .INTERVALLE: 2'''),
        _single_file("Vidéos MP4", '''\
VIDEO:
    .FILE:
        .EXT: mp4
    .DESTINATION: "C:/Vidéos"'''),
        _single_file("Vidéos d'un projet", '''\
VIDEO:
    .FILE:
        .FILENAME: "montage"
    .DESTINATION: "C:/Projets"'''),
        _single_file("Vidéos de plus de dix secondes", '''\
VIDEO:
    .FILE:
        .EXT: mp4
        .DUREE:
            .SUPERIEUR_A: 10
    .DESTINATION: "C:/Vidéos"'''),
    ),
    "LECTURE": (
        ScriptExample("Écouter un texte", (("main.fja", '''\
LECTURE:
    .MODE: JOUER
    .VOIX: "PAR_DEFAUT"
    .TEXTE_A_LIRE: "texte.txt"
'''), ("texte.txt", "Bonjour. Voici un exemple de lecture dans FAUJA.\n"))),
        ScriptExample("Préparer les fichiers WAV", (("main.fja", '''\
LECTURE:
    .MODE: PREPARER
    .VOIX: "PAR_DEFAUT"
    .TEXTE_A_LIRE: "texte.txt"
'''), ("texte.txt", "Première phrase. Voici la deuxième phrase.\n"))),
    ),
    "DOCUMENT": (
        _single_file("Documents PDF", '''\
DOCUMENT:
    .FILE:
        .EXT: pdf
    .DESTINATION: "C:/Documents"'''),
        _single_file("Documents nommés rapport", '''\
DOCUMENT:
    .FILE:
        .FILENAME: "rapport"
    .DESTINATION: "C:/Travail"'''),
    ),
    "SELECT": (
        _single_file("Garder les gros fichiers", '''\
SEARCH:
    .FILE:
        .EXT: pdf
    .DESTINATION: "C:/Documents"
    .RETURN:
        .MODE: STORE
        .AS: PDF_TROUVES
SELECT:
    .SOURCE: %PDF_TROUVES
    .WHERE:
        .TEST:
            .FIELD: SIZE
            .GREATER_THAN: 1048576'''),
        _single_file("Garder les images PNG", '''\
SEARCH:
    .FILE:
        .EXT: png
    .DESTINATION: "C:/Photos"
    .RETURN:
        .MODE: STORE
        .AS: IMAGES
SELECT:
    .SOURCE: %IMAGES
    .WHERE:
        .TEST:
            .FIELD: FILENAME
            .CONTAINS: "vacances"'''),
    ),
    "IF": (
        ScriptExample("Selon le contenu", (
            ("main.fja", '''IF:
    .TEST:
        .VALUE: "urgent"
        .CONTAINS: "urgent"
    .THEN: SCRIPT.PRIORITAIRE
    .ELSE: SCRIPT.COURANT
'''),
            ("PRIORITAIRE.fja", '''DISPLAY:
    .TEXT: "Ce message passe en priorité."
'''),
            ("COURANT.fja", '''DISPLAY:
    .TEXT: "Ce message reste dans la file normale."
'''),
        )),
        ScriptExample("Selon un nombre", (
            ("main.fja", '''IF:
    .TEST:
        .VALUE: 42
        .GREATER_THAN: 40
    .THEN: SCRIPT.MAJEUR
    .ELSE: SCRIPT.MINEUR
'''),
            ("MAJEUR.fja", '''DISPLAY:
    .TEXT: "Le seuil est dépassé."
'''),
            ("MINEUR.fja", '''DISPLAY:
    .TEXT: "Le seuil n'est pas dépassé."
'''),
        )),
    ),
    "SET": (
        _single_file("Créer un alias français", '''\
SET:
    .NAME: SALUER
    .BASED_ON: DISPLAY
    .ALIASES_FR: [DIRE_BONJOUR]
    .SUMMARY: "Afficher un message de bienvenue"'''),
        _single_file("Créer un alias de transformation", '''\
SET:
    .NAME: TITRER
    .BASED_ON: UPPER
    .ALIASES_FR: [METTRE_EN_TITRE]
    .SUMMARY: "Mettre un texte en majuscules"'''),
    ),
    "CONCATENATE": (
        _single_file("Assembler deux morceaux", '''\
CONCATENATE:
    .TYPE: TEXT
    .TEXT1: "Bonjour"
    .TEXT2: "Ada"
    .SEPARATEUR: ", "
    .GESTION_GUILLEMETS: LAISSER'''),
        _single_file("Assembler une liste", '''\
CONCATENATE:
    .LIST: ["rapport", "2026", ".pdf"]
    .SEPARATEUR: "-"
    .GESTION_GUILLEMETS: ENGLOBER_RESULTAT_ENTRE'''),
        _single_file("Ajouter un troisième morceau", '''\
CONCATENATE:
    .TEXT1: "C:/Photos/"
    .TEXT2: "vacances"
    .TEXT3: ".jpg"'''),
    ),
    "SUM": (
        _single_file("Additionner des nombres", 'SUM:\n    .LIST: [1, 2, 3]'),
        _single_file("Additionner une liste vide", 'SUM:\n    .LIST: []'),
    ),
    "AVG": (
        _single_file("Calculer une moyenne", 'AVG:\n    .LIST: [10, 12, 14]'),
        _single_file("Moyenne avec décimales", 'AVG:\n    .LIST: [1.5, 2.5]'),
    ),
    "MIN": (
        _single_file("Trouver le minimum", 'MIN:\n    .LIST: [9, 2, 7]'),
        _single_file("Minimum avec négatifs", 'MIN:\n    .LIST: [-4, 0, 5]'),
    ),
    "MAX": (
        _single_file("Trouver le maximum", 'MAX:\n    .LIST: [9, 2, 7]'),
        _single_file("Maximum avec décimales", 'MAX:\n    .LIST: [1.5, 2.5]'),
    ),
    "ZIP": (
        ScriptExample("Archiver deux fichiers", (
            ("main.fja", 'ZIP:\n    .SOURCE: ["a.txt", "b.txt"]\n'
                         '    .DESTINATION: "bundle.zip"\n'),
            ("a.txt", "Premier fichier.\n"), ("b.txt", "Second fichier.\n"),
        )),
        ScriptExample("Archiver une note", (
            ("main.fja", 'ZIP:\n    .SOURCE: "note.txt"\n'
                         '    .DESTINATION: "notes.zip"\n'),
            ("note.txt", "À conserver.\n"),
        )),
    ),
    "UNZIP": (
        ScriptExample("Créer puis extraire une archive", (
            ("main.fja", 'ZIP:\n    .SOURCE: "note.txt"\n'
                         '    .DESTINATION: "notes.zip"\n'
                         'UNZIP:\n    .SOURCE: "notes.zip"\n'
                         '    .DESTINATION: "extrait"\n'),
            ("note.txt", "Une note.\n"),
        )),
        ScriptExample("Extraire deux fichiers", (
            ("main.fja", 'ZIP:\n    .SOURCE: ["a.txt", "b.txt"]\n'
                         '    .DESTINATION: "bundle.zip"\n'
                         'UNZIP:\n    .SOURCE: "bundle.zip"\n'
                         '    .DESTINATION: "sortie"\n'),
            ("a.txt", "A\n"), ("b.txt", "B\n"),
        )),
    ),
    "COMPRESS": (
        ScriptExample("Compresser un texte", (
            ("main.fja", 'COMPRESS:\n    .SOURCE: "note.txt"\n'
                         '    .DESTINATION: "note.txt.gz"\n'),
            ("note.txt", "Texte à compresser.\n"),
        )),
        ScriptExample("Compresser un journal", (
            ("main.fja", 'COMPRESS:\n    .SOURCE: "journal.txt"\n'
                         '    .DESTINATION: "journal.txt.gz"\n'),
            ("journal.txt", "Une entrée de journal.\n"),
        )),
    ),
    "DECOMPRESS": (
        ScriptExample("Compresser puis restaurer un texte", (
            ("main.fja", 'COMPRESS:\n    .SOURCE: "note.txt"\n'
                         '    .DESTINATION: "note.txt.gz"\n'
                         'DECOMPRESS:\n    .SOURCE: "note.txt.gz"\n'
                         '    .DESTINATION: "copie.txt"\n'),
            ("note.txt", "Texte d'origine.\n"),
        )),
        ScriptExample("Restaurer un journal", (
            ("main.fja", 'COMPRESS:\n    .SOURCE: "journal.txt"\n'
                         '    .DESTINATION: "journal.txt.gz"\n'
                         'DECOMPRESS:\n    .SOURCE: "journal.txt.gz"\n'
                         '    .DESTINATION: "journal-restaure.txt"\n'),
            ("journal.txt", "Journal à restaurer.\n"),
        )),
    ),
    "LEN": (
        _single_file("Compter les caractères", 'LEN:\n    .VALUE: "Bonjour"'),
        _single_file("Compter des éléments", 'LEN:\n    .VALUE: ["rouge", "vert", "bleu"]'),
    ),
    "WRITE": (
        _single_file("Créer une note", 'WRITE:\n    .FILEPATH: "note.txt"\n'
                     '    .TEXT: "Bonjour depuis FAUJA"'),
        _single_file("Écrire puis lire", 'WRITE:\n    .FILEPATH: "message.txt"\n'
                     '    .TEXT: "Un fichier UTF-8"\n'
                     'READ:\n    .FILEPATH: "message.txt"'),
    ),
    "CREATE": (
        _single_file("Créer un texte", 'CREATE:\n    .TYPE: TEXT\n'
                     '    .FILEPATH: "note.txt"\n    .TEXT: "Bonjour"'),
        _single_file("Créer une image", 'CREATE:\n    .TYPE: IMAGE\n'
                     '    .FILEPATH: "image.png"\n    .WIDTH: 640\n'
                     '    .HEIGHT: 480\n    .COLOR: white'),
    ),
    "MODIFY": (
        ScriptExample("Ajouter du texte", (("main.fja", 'MODIFY:\n    .TYPE: TEXT\n'
                      '    .FILEPATH: "note.txt"\n    .ACTION:\n'
                      '        .APPEND: " Une suite."\n'), ("note.txt", "Début."))),
        ScriptExample("Flouter une image", (("main.fja", 'CREATE:\n    .TYPE: IMAGE\n'
                      '    .FILEPATH: "image.png"\nMODIFY:\n    .TYPE: IMAGE\n'
                      '    .FILEPATH: "image.png"\n    .ACTION:\n'
                      '        .BLUR:\n            .RADIUS: 2\n'),)),
    ),
    "MOVE": (
        ScriptExample("Déplacer un document", (
            ("main.fja", 'MOVE:\n    .SOURCE: "brouillon.txt"\n'
                         '    .DESTINATION: "final.txt"\n'),
            ("brouillon.txt", "Texte à déplacer.\n"),
        )),
        ScriptExample("Renommer un dossier", (
            ("main.fja", 'MOVE:\n    .SOURCE: "ancien/note.txt"\n'
                         '    .DESTINATION: "note.txt"\n'),
            ("ancien/note.txt", "Note à déplacer.\n"),
        )),
    ),
    "DELETE": (
        ScriptExample("Supprimer un fichier temporaire", (
            ("main.fja", 'DELETE:\n    .FILEPATH: "temporaire.txt"\n'),
            ("temporaire.txt", "À supprimer.\n"),
        )),
        ScriptExample("Créer puis supprimer", (
            ("main.fja", 'WRITE:\n    .FILEPATH: "essai.txt"\n'
                         '    .TEXT: "Essai"\n'
                         'DELETE:\n    .FILEPATH: "essai.txt"\n'),
        )),
    ),
    "WAIT": (
        _single_file("Pause courte", 'WAIT:\n    .DURATION: 0.01'),
        _single_file("Continuer après une pause", 'WAIT:\n    .DURATION: 0\n'
                     'DISPLAY:\n    .TEXT: "Prêt"'),
    ),
    "TIMER": (
        _single_file("Mesurer une pause", 'TIMER:\n    .NOM: PAUSE\n'
                     'WAIT:\n    .DURATION: 0.01\nFIN_TIMER:\n    .NOM: %PAUSE'),
        _single_file("Mesurer une étape", 'TIMER:\n    .NOM: CALCUL\n'
                     'DISPLAY:\n    .TEXT: "Étape"\nFIN_TIMER:\n    .NOM: %CALCUL'),
    ),
    "FIN_TIMER": (
        _single_file("Clore une mesure", 'TIMER:\n    .NOM: ETAPE\n'
                     'WAIT:\n    .DURATION: 0\nFIN_TIMER:\n    .NOM: %ETAPE'),
        _single_file("Lire une durée", 'TIMER:\n    .NOM: TOTAL\n'
                     'DISPLAY:\n    .TEXT: "Travail"\nFIN_TIMER:\n    .NOM: %TOTAL'),
    ),
}


def _rule_examples(verb):
    examples = []
    for title, field, target, actual in (
        ("Vérifier une posture", "CORPS.ASSIS", "VRAI", "VRAI"),
        ("Expliquer un angle", "CORPS.GENOU", "90", "120"),
    ):
        if verb in {"REGLE", "DEDUIRE", "EXPLIQUER"}:
            examples.append(_single_file(title, f"""\
REGLE: DEMO_POSTURE
    .LIFETIME: SCRIPT
    .SI:
        .{field}: {target}
{verb if verb != 'REGLE' else 'DEDUIRE'}: DEMO_POSTURE
    .{field}: {actual}"""))
            continue
        examples.append(_single_file(title, f"""\
MOTEUR_REGLES: DEMO
    .LIFETIME: SCRIPT
    .EVALUATION: ON_DEMAND
CONNAISSANCES: DEMO
    .LIFETIME: SCRIPT
    .SOURCE:
        .LOGICIEL: BodyPoseReco
        .ALIAS: CORPS
    .SOURCE:
        .LOGICIEL: Reco
        .ALIAS: VISAGE
ASSOCIATION: DEMO
    .LIFETIME: SCRIPT
    .SOURCE: CORPS
    .SOURCE: VISAGE
    .CRITERE:
        .MEME_INSTANT: VRAI
REGLE: DEMO_POSTURE
    .LIFETIME: SCRIPT
    .SI:
        .{field}: {target}
REGLE: DEMO_AUTRE
    .LIFETIME: SCRIPT
    .SI:
        .CORPS.DEBOUT: VRAI
DECISION: DEMO_CHOIX
    .LIFETIME: SCRIPT
    .TYPE: EXCLUSIVE
    .CANDIDAT: DEMO_POSTURE
    .CANDIDAT: DEMO_AUTRE
ARBITRAGE: DEMO_CHOIX
    .LIFETIME: SCRIPT
    .MOTEUR: DECISION_MAKER
    .MODE: SI_AMBIGUITE
QUAND: DEMO_POSTURE
    .LIFETIME: SCRIPT
    .ALORS:
        .VALIDER: DEMO_CHOIX
DEDUIRE: DEMO_POSTURE
    .{field}: {actual}
EXPLIQUER: DEMO_CHOIX
    .{field}: {actual}
    .CORPS.DEBOUT: FAUX"""))
    return tuple(examples)


def python_filter_examples(path=(), language="FR"):
    source = ('IMAGE:\n    .DESTINATION: "."\n    .FILE:\n        .EXT: png\n'
              '    .RETURN:\n        .MODE: STORE\n        .AS: photos\n'
              'PYTHON:\n    .SCRIPT: "filtre.py"\n    .SOURCE: %photos\n    .FUNCTION: "garder"')
    if path == ("ENVIRONMENT",):
        source += '\n    .ENVIRONMENT: "C:/venvs/photos"'
    elif path == ("RETURN", "FIELD"):
        source += '\n    .RETURN:\n        .MODE: CONSOLE_ACTIF\n        .FIELD: FILEPATH'
    elif path[:1] == ("RETURN",):
        source += '\n    .RETURN:\n        .MODE: RETURN_STORE\n        .AS: paysages'
    return tuple(ScriptExample(fr if language == "FR" else en, (
        ("main.fja", source + "\n"),
        ("filtre.py", f"def garder(image):\n    return {predicate}\n"),
    )) for fr, en, predicate in (
        ("Garder les PNG horizontaux", "Keep landscape PNGs", "image.width > image.height"),
        ("Garder les PNG lumineux", "Keep bright PNGs", 'image.convert("L").resize((1, 1)).getpixel((0, 0)) >= 160'),
    ))


def examples_for(verb, *, use_catalog_fallback=True):
    """Retourne plusieurs exemples complets pour un verbe du menu visuel."""
    from .core import RULE_VERBS
    if verb.canonical in RULE_VERBS:
        return _rule_examples(verb.canonical)
    if verb.canonical == "PYTHON":
        return python_filter_examples()
    from .operations import SCRIPT_TOOLS
    if verb.canonical in SCRIPT_TOOLS:
        name = verb.canonical
        header = f'{name}:\n    .FILEPATH: "entree.fja"\n'
        if name == "CERTIFY_SCRIPT":
            rules = ('REGLE: ASSIS\n    .LIFETIME: SCRIPT\n    .SI:\n        .CORPS.ASSIS: VRAI\n'
                     'REGLE: PRESENT_ASSIS\n    .LIFETIME: SCRIPT\n    .SI: ASSIS\n'
                     '    .ET:\n        .VISAGE.IDENTITE: "Ada"\n')
            return tuple(ScriptExample(title, (
                ("main.fja", header + f'    .SOURCE: {left}\n    .TARGET: {right}\n'),
                ("entree.fja", rules)))
                for title, left, right in (("Implication", "PRESENT_ASSIS", "ASSIS"),
                                           ("Réciproque", "ASSIS", "PRESENT_ASSIS")))
        return tuple(ScriptExample(title, (("main.fja", header), ("entree.fja", script)))
                     for title, script in (("Texte", 'MAJUSCULE:\n    .TEXTE: "Bonjour"\n' * 2),
                                           ("Calcul", 'SUM:\n    .LIST: [1, 2, 3]\n' * 2)))
    examples = _EXAMPLES.get(verb.canonical)
    if examples is not None:
        return examples
    return _catalog_examples(verb) if use_catalog_fallback else ()


def _catalog_examples(verb):
    """Construit deux modèles complets pour une capacité ajoutée au catalogue."""
    required = [attribute for attribute in verb.attributes if attribute.required]
    examples = []
    for title, sample, choice_index in (
            ("Exemple simple", "exemple", 0), ("Autre valeur", "autre exemple", -1)):
        lines = [f"# {title}", f"{verb.canonical}:"]
        for attribute in required:
            value = attribute.choices[choice_index] if attribute.choices else f'"{sample}"'
            lines.append(f"    .{attribute.canonical}: {value}")
        examples.append(_single_file(title, "\n".join(lines)))
    return tuple(examples)
