# Journal des modifications

## [Non publié]

### Préparation du versionnement officiel

- Adoption d'un versionnement global SemVer, initialisé à 1.0.0 et indépendant des indices techniques des fichiers HTML.
- Ajout du fichier racine VERSION, de la documentation du cycle de publication et de la convention Conventional Commits pour les commits et les titres de Pull Requests.
- Préparation de la génération et de l'attachement du ZIP de déploiement aux GitHub Releases créées à partir d'un tag officiel.

## Historique technique antérieur au versionnement officiel

Les entrées ci-dessous retracent les évolutions du dépôt avant l'adoption de la numérotation officielle. Les anciennes mentions « Non publié » et la version historique datée d'octobre 2026 ne constituent pas des versions SemVer officielles.

### Historique technique antérieur au versionnement officiel
### Amélioré — Icônes personnalisées depuis la colonne E des classeurs IDX

- La colonne E accepte désormais les noms Lucide sans guillemets et les noms de fichiers SVG personnalisés entre guillemets doubles, sans extension.
- Les SVG sont chargés depuis `assets/icons/` et intégrés en ligne pour hériter de `currentColor` et respecter le thème actif.
- Un fichier SVG absent ou invalide se comporte comme une cellule E vide et déclenche l'icône automatique de la carte.
- La convention est appliquée aux cartes d'équipements, aux interrupteurs binaires et aux cartes caméra.
- Création de la paire `maison-v116.html` / `maison-dashboard-v116.html`.

### Historique technique antérieur au versionnement officiel
### Ajouté — Icônes SVG personnalisées

- Ajout des icônes `pompe-lucide.svg` et `sprinkler-lucide.svg` dans `dashboard/assets/icons/`.
- Inclusion du répertoire `assets/icons/` dans le ZIP de déploiement, avec consigne de le copier à côté de la paire HTML dans `www/templates`.
- Création de la paire `maison-v115.html` / `maison-dashboard-v115.html`.

### Historique technique antérieur au versionnement officiel
### Amélioré — Boutons avec relief adapté au thème

- Ajout d'un relief discret aux boutons : liseré lumineux, ombre portée et bord inférieur renforcé.
- Au survol, le bouton se soulève légèrement ; à l'appui, il s'enfonce visuellement et son ombre se réduit.
- Les couleurs et les contrastes sont dérivés des variables existantes du thème actif : Automatique, Classique clair, Sombre, Nature et Bleu nuit.
- Les états de focus et de désactivation sont conservés ; les animations sont neutralisées lorsque le système demande une réduction des mouvements.
- Les interrupteurs spécialisés conservent leur présentation dédiée.
- Création de la paire `maison-v114.html` / `maison-dashboard-v114.html`.

### Historique technique antérieur au versionnement officiel
### Corrigé — Actualisation des graphiques ouverts lors du rafraîchissement

- Invalidation du cache des historiques après chaque récupération réussie des équipements : les mini graphes déjà ouverts sont rechargés avec les nouvelles mesures.
- Actualisation du graphique agrandi ou en plein écran sans fermer le panneau ni quitter le plein écran.
- Conservation de la période sélectionnée et du zoom horizontal du graphique agrandi lorsque les données sont rechargées.
- Les réponses d'historiques devenues obsolètes après un rafraîchissement sont ignorées ; un échec de récupération des équipements ne déclenche pas d'actualisation des graphiques.
- Création de la paire `maison-v113.html` / `maison-dashboard-v113.html`.

### Historique technique antérieur au versionnement officiel
### Ajouté — Choix des noms longs ou courts des cartes

- Ajout d'un sélecteur radio dans les paramètres : **Long Name** (colonne B, valeur par défaut) ou **Short Names** (colonne G).
- Application du libellé choisi à toutes les cartes de capteurs, d'historique et de caméras ; les boutons d'action conservent leur libellé de la colonne B.
- Le choix est mémorisé dans le navigateur et inclus dans les sauvegardes/exportations des paramètres. Les anciennes sauvegardes sans ce champ sont importées en mode Long Name.
- Si la cellule du nom sélectionné est vide, l'autre colonne de nom est utilisée en repli.
- Création de la paire `maison-v112.html` / `maison-dashboard-v112.html`.

### Historique technique antérieur au versionnement officiel
### Corrigé — Couleurs des échelles des graphiques agrandis

- Les axes verticaux, leurs graduations et leurs libellés reprennent la couleur de la courbe associée : rouge pour la température/compteur et bleu pour l'humidité.
- Les tracés des graphiques agrandis utilisent explicitement les mêmes couleurs que les cartes en taille normale ; les lignes de grille restent neutres.
- Le plein écran conserve automatiquement ces couleurs puisqu'il utilise le même graphique agrandi.
- Création de la paire `maison-v111.html` / `maison-dashboard-v111.html`.


### Corrigé — Fermeture tactile des graphiques en plein écran

- Le double tapotement dans le panneau utilise désormais la fonction centralisée de fermeture, qui masque le panneau et demande également la sortie du plein écran natif.
- Réinitialisation complète des coordonnées et de l'horodatage du détecteur de double tapotement pour éviter de conserver un geste partiel après fermeture.
- Durcissement de la gestion de la sortie du plein écran lorsque le navigateur refuse ou ne fournit pas l'API native.
- Création de `maison-dashboard-v110.html` et mise à jour du lanceur.

### Amélioré — Affichage des graphiques d'historique

- Le double clic conserve l'ouverture du graphique agrandi ; le triple clic sur la courbe affiche ce graphique en plein écran.
- La touche Échap quitte le plein écran et referme le panneau agrandi. Une solution de repli CSS est prévue si l'API plein écran du navigateur est indisponible ou refusée.
- Création de `maison-dashboard-v109.html` et mise à jour du lanceur.


### Documentation — Accès distant WireGuard sur Android

- Ajout d'un guide décrivant le tunnel fractionné WireGuard hébergé par la Freebox Révolution et le dépannage DNS Android.
- Consignation de la correction validée sur le Poco M4 Pro 5G : suppression de `212.27.38.253` du champ DNS du profil WireGuard, DNS privé Android laissé sur Automatique et `AllowedIPs` inchangés.


### Amélioré — Présentation des paramètres

- Ajout d'un espacement vertical de 20 px avant chaque groupbox et avant les libellés des champs autonomes, hors groupbox.
- Renforcement des bordures des groupbox à 2 px, avec une couleur adaptée au thème actif.


### Ajouté — Sauvegarde et restauration de toutes les caméras

- Ajout d'un second groupe indépendant dans les paramètres pour sauvegarder, prévisualiser, restaurer et supprimer les configurations de toutes les caméras sur le Raspberry Pi.
- Les sauvegardes versionnées contiennent les sources RTSP, la résolution native, la préférence audio, les paramètres ONVIF et leurs identifiants, les profils vidéo locaux, le profil sélectionné et l'orientation PTZ.
- Les secrets restent exclusivement sur le Raspberry Pi pendant l'aperçu et la restauration ; les réponses API destinées au navigateur ne contiennent jamais les sources RTSP ni les identifiants ONVIF.
- La restauration remplace le registre caméra après validation et aperçu, bloque si une session de transcodage est active, conserve l'état marche/arrêt des flux et rétablit les sources go2rtc en cas d'échec.
- Les paramètres généraux, les jetons caméra et de récupération et la bibliothèque commune de profils restent hors du périmètre de restauration caméra.
- Les sauvegardes utilisent un répertoire privé distinct en production et en test, avec droits 0700/0600. Elles sont stockées en JSON non chiffré, comme le registre caméra existant.
- Migration de l'orientation PTZ « caméra montée tête en bas » du stockage local du navigateur vers le registre privé du Raspberry Pi.
- Ajout de tests de validation, de permissions, de prévisualisation et de protection des secrets.
- Création de `maison-dashboard-v106.html` et mise à jour du lanceur.

### Ajouté — Récupération sécurisée des sauvegardes après effacement du navigateur

- Ajout d'une clé de récupération aléatoire indépendante du stockage navigateur ; seul un vérificateur scrypt salé est conservé sur le Raspberry Pi.
- La clé est générée ou renouvelée depuis les paramètres avec l'authentification Bearer habituelle et n'est affichée qu'une fois.
- Après perte du localStorage et des cookies, la clé ouvre une session de cinq minutes limitée à la liste et à la lecture des sauvegardes.
- Les sessions sont conservées uniquement en mémoire, limitées par adresse cliente, invalidées lors du renouvellement et perdues au redémarrage du service.
- Les écritures de sauvegardes, les commandes caméra, les profils et la bibliothèque restent exclusivement accessibles avec le jeton Bearer.
- Ajout de tests unitaires et d'intégration couvrant le cycle de vie de la clé, le stockage privé, les limites de tentatives, les expirations, les origines CORS et l'isolation des autorisations.
- Création de `maison-dashboard-v105.html` et mise à jour du lanceur.

- Ajout de la commande locale `sudo go2rtc-control-recovery-key` pour initialiser la première clé sans jeton caméra ; option `--rotate` avec confirmation explicite et option `--test` pour l'environnement isolé.

### Historique technique antérieur au versionnement officiel
### Correctif — Déclenchement de l’alerte de suppression

- Transmettre le statut HTTP et les données d'erreur depuis la requête de gestion des profils caméra afin que le refus HTTP 409 ouvre bien la fenêtre modale.
- Publier le correctif dans `maison-dashboard-v104.html` et mettre à jour le lanceur.

### Amélioré — Alerte de suppression d’un profil vidéo actif

- En cas de refus HTTP 409 parce qu'une session de transcodage utilise le profil, afficher une fenêtre modale « Suppression impossible ».
- Présenter l'explication intégralement en caractères gras, avec un bouton « OK » ; les autres erreurs conservent leur affichage dans la fenêtre des profils.
- Création de `maison-dashboard-v103.html` et mise à jour du lanceur.

### Amélioré — Sauvegarde dans la bibliothèque des profils caméra

- Renommage du bouton de bibliothèque « Enregistrer » en « Sauver ».
- Désactivation de « Sauver » dès qu'un champ du profil courant est modifié ; le bouton redevient disponible après l'enregistrement du profil dans la caméra.
- Création de `maison-dashboard-v102.html` et mise à jour du lanceur.

### Ajouté — Bibliothèque commune de profils vidéo

- Ajout d'une bibliothèque centralisée sur le Raspberry Pi, commune à toutes les caméras d'un même environnement.
- Depuis la fenêtre des profils d'une caméra, un profil personnalisé peut être enregistré dans la bibliothèque, chargé dans une autre caméra ou supprimé de la bibliothèque.
- Les fichiers JSON portent un nom dérivé du profil ; les remplacements nécessitent une confirmation et les fichiers sont écrits atomiquement avec des permissions 0600 dans un répertoire 0700.
- Les profils chargés reçoivent un nouvel identifiant interne et restent indépendants de leur modèle dans la bibliothèque ; la suppression d'un modèle ne touche pas les caméras.
- Les environnements production et test disposent de bibliothèques strictement séparées.
- Création de `maison-dashboard-v101.html` et mise à jour du lanceur.

### Historique technique antérieur au versionnement officiel
### Ajouté — Sauvegarde et restauration des paramètres

- Ajout des boutons Import et Export dans la boîte « Les paramètres de l'application ».
- Les sauvegardes JSON versionnées sont stockées sur le Raspberry Pi dans un répertoire dédié, hors du répertoire web.
- L'export inclut tous les paramètres de l'application, y compris le jeton d'authentification caméra ; l'import restaure ces valeurs dans le navigateur et recharge le tableau de bord.
- L'API de sauvegarde est intégrée à go2rtc-control, protégée par le jeton existant et limitée à des noms de fichiers validés.
- Les fichiers sont écrits atomiquement avec des permissions 0600 et le répertoire avec des permissions 0700 ; production et test disposent de répertoires séparés.
- Création de `maison-dashboard-v100.html` et mise à jour du lanceur.

### Historique technique antérieur au versionnement officiel
### Amélioré — Simplification des paramètres de connexion caméra

- Suppression de l'ancien champ d'adresse directe go2rtc, qui n'était plus utilisé depuis l'introduction de la passerelle média authentifiée.
- Suppression du code JavaScript associé et nettoyage de l'ancienne préférence enregistrée dans le navigateur.
- Renommage et clarification du champ de l'adresse de la passerelle caméra `go2rtc-control`, avec rappel de son rôle pour les commandes, les profils, la lecture média, le PTZ et le transcodage.
- Précision du rôle et du stockage local du jeton d'authentification.
- Création de `maison-dashboard-v99.html` et mise à jour du lanceur.

### Historique technique antérieur au versionnement officiel
### Corrigé — Réautorisation du lecteur lors de l'ouverture et de la fermeture du panneau PTZ

- Avant chaque déplacement de l'iframe entre la carte caméra et le panneau PTZ, l'ancienne navigation média est arrêtée ; un nouveau ticket à usage unique est demandé après le déplacement.
- Le retour du panneau PTZ vers la carte caméra suit la même procédure, afin qu'un rechargement éventuel ne réutilise jamais un ticket déjà consommé.
- Le lecteur reste unique et conserve la source active (native ou transcodée) ; la session de transcodage et son heartbeat ne sont pas recréés.
- L'arrêt global et le changement de page ferment le panneau sans relancer le lecteur.
- Le garde-fou de disponibilité PTZ introduit en v97 est conservé.
- Création de `maison-dashboard-v98.html` et mise à jour du lanceur.

### Historique technique antérieur au versionnement officiel
### Corrigé — Disponibilité du lecteur dans le panneau PTZ

- Le bouton « Pilotage PTZ » reste désactivé pendant toute la préparation du lecteur vidéo, notamment pendant l'acquisition d'une session de transcodage et la génération de son URL média.
- Le panneau PTZ ne peut plus déplacer l'iframe avant que le démarrage du flux natif ou transcodé soit terminé.
- Le bouton reste également désactivé après un échec de lecture, jusqu'à une nouvelle tentative réussie.
- Les commandes ONVIF et le mécanisme de lecture vidéo unique partagé entre la carte et le panneau PTZ restent inchangés.
- Création de `maison-dashboard-v97.html` et mise à jour du lanceur.

### Historique technique antérieur au versionnement officiel
### Corrigé — Cloisonnement HLS par caméra

- Les URL HLS globales `/api/hls/{source}/...` sont désormais liées à une session valide de la caméra correspondant à la source demandée (flux natif ou transcodé).
- Une session d'une caméra ne peut plus servir de passe-droit pour lire les ressources HLS d'une autre caméra ; les requêtes sans session restent refusées.
- Ajout de tests HTTP couvrant les accès HLS natif et transcodé autorisés, l'accès croisé refusé et l'absence de session.

### Historique technique antérieur au versionnement officiel
### Corrigé — Démarrage du relais de transcodage

- Limite l'analyse initiale du flux MPEG-TS reçu en UDP par le relais FFmpeg (-probesize 32768, -analyzeduration 1000000) afin qu'il identifie rapidement le flux H.264 et puisse publier son producteur RTSP.
- Ces options s'appliquent uniquement au relais UDP→RTSP ; la commande d'encodage et les contrôles stricts de disponibilité du producteur restent inchangés.
- Le test unitaire vérifie la présence et le positionnement des options avant l'entrée UDP.


### Ajouté — Passerelle média authentifiée (PR50)

- Le lecteur caméra du tableau de bord v96 utilise désormais une passerelle média intégrée au service de contrôle, au lieu d'accéder directement à l'interface HTTP go2rtc.
- Ajout de tickets de lecture à usage unique, à durée courte, émis uniquement après authentification Bearer et liés à une caméra et à son flux natif ou transcodé.
- Échange du ticket contre un cookie HttpOnly propre à la caméra ; la passerelle relaie uniquement les ressources du lecteur, la signalisation WebSocket go2rtc et les ressources HLS autorisées.
- L'API go2rtc reste exclusivement sur loopback ; aucune route d'administration go2rtc n'est exposée par la passerelle.
- La signalisation WebRTC et MSE/HLS transite par la passerelle ; le transport média WebRTC reste direct vers le port configuré de go2rtc.
- Ajout du paramètre facultatif `DASHBOARD_ORIGINS` pour préparer plusieurs origines de tableau de bord, sans activer l'accès WAN ni modifier les redirections de ports.
- Déploiement du module de passerelle dans les deux répertoires de contrôle, sans toucher aux binaires/YAML go2rtc, aux jetons ni aux registres.
- Mise à jour du lanceur vers `maison-dashboard-v96.html` et correction du workflow de packaging pour valider la version réellement référencée par le lanceur.

### Limites connues

- L'accès depuis Internet n'est pas activé par cette PR. Une étape ultérieure devra configurer HTTPS, les origines autorisées, les candidats ICE annoncés par go2rtc et les redirections TCP/UDP du transport WebRTC.
- La validation sur Raspberry Pi et le test réel de lecture caméra restent à effectuer après déploiement.

### Historique technique antérieur au versionnement officiel
### Architecture — Séparation des environnements go2rtc

- Ajout d'une instance go2rtc de production dédiée (`go2rtc.service`) avec son propre binaire et son YAML sous `/etc/go2rtc`.
- Le service de contrôle de production dépend désormais explicitement de `go2rtc.service`.
- L'installateur déploie maintenant les quatre unités systemd de production et de test, avec deux répertoires applicatifs et deux environnements de contrôle indépendants.
- Ajout de `go2rtc-control-test.service`, dépendant exclusivement de `go2rtc-test.service`.
- Préservation des fichiers d'environnement et des jetons configurés ; un jeton n'est créé que si son fichier est absent.
- Ajout de la récupération explicite du jeton de test via `sudo go2rtc-control-show-token --test`.
- Les registres de caméras production et test ne sont jamais copiés, fusionnés ou remplacés par l'installateur.
- Valeurs de référence distinctes pour les environnements : production `1984/8554/8555`, test `1987/8556/8557` ; les API de contrôle restent `1985` et `1986`.
- Ajout d'une procédure de migration sauvegardée et réversible ; aucune modification automatique du Raspberry Pi.

### Corrigé
- Le passage d'une carte caméra en arrêt global efface le bandeau d'échec de lecture, masque le bouton « Réessayer » et réinitialise l'état d'échec pour une prochaine mise en marche.

### Modifié
- Création de `maison-dashboard-v95.html` et mise à jour du lanceur.

### Historique technique antérieur au versionnement officiel
### Corrigé
- Le profil vidéo préféré est désormais récupéré dès la création de chaque carte caméra, sans attendre le démarrage du lecteur.
- Si l'API des profils est indisponible, la carte affiche « Profil vidéo : indisponible » au lieu de rester indéfiniment sur « chargement… ».
- Une réponse initiale tardive ne peut pas écraser une mise à jour plus récente du profil effectuée depuis la boîte de dialogue.

### Modifié
- Création de `maison-dashboard-v94.html` et mise à jour du lanceur.

### Historique technique antérieur au versionnement officiel
### Amélioré
- En cas d'échec du démarrage du lecteur caméra, affichage d'un bandeau rouge fixe avec le message technique et un bouton « Réessayer ».
- Le bouton déclenche une seule tentative manuelle ; aucune relance automatique ni animation clignotante.

### Modifié
- Création de `maison-dashboard-v93.html` et mise à jour du lanceur.

### Historique technique antérieur au versionnement officiel
### Corrigé
- Après un échec de démarrage du transcodeur, la carte caméra conserve l'alerte et ne relance plus automatiquement la lecture à chaque actualisation. Une nouvelle tentative nécessite une action manuelle.

### Modifié
- Création de `maison-dashboard-v92.html` et mise à jour du lanceur.

### Corrigé
- À l'ouverture de la page caméra, toutes les cartes démarrent en état arrêté ; tout flux go2rtc encore actif est arrêté au lieu d'être relancé automatiquement.
- Le passage de 1080p à 720p bascule le flux natif de `stream1` vers `stream2`, sans transcodage.
- Les profils personnalisés incompatibles avec la nouvelle résolution native restent enregistrés ; si le profil préféré dépasse la résolution 720p, la préférence active revient à **Natif** sans supprimer le profil.

### Modifié
- Création de `maison-dashboard-v91.html` et mise à jour du lanceur.


### Modifié
- Centrage horizontal et vertical explicite des icônes des boutons de commande des cartes caméra, sans marge ni padding résiduel.
- Libellé du bouton de sélection du profil préféré uniformisé en « Profil préféré » afin de stabiliser la largeur des commandes dans la boîte de dialogue.
- Création de `maison-dashboard-v90.html` et mise à jour du lanceur.
- Affichage du nom du profil vidéo actuellement sélectionné directement sur chaque carte caméra.
- Remplacement du bouton « Profils vidéo » par une icône d'engrenage avec un libellé accessible.
- Remplacement du libellé audio par une icône de haut-parleur : barrée lorsque l'audio est coupé, non barrée lorsqu'il est activé.
- Création de `maison-dashboard-v89.html` et mise à jour du lanceur.

### Ajouté
- Application effective du profil vidéo préféré à chaque démarrage du lecteur caméra : profil Natif ou flux transcodé dédié.
- Acquisition, renouvellement toutes les 10 secondes et libération des sessions de transcodage depuis le tableau de bord ; le service conserve l'autorité sur les baux et les conflits de profils.
- Libération explicite lors de l'arrêt global, du changement de page et à la fermeture de l'onglet, avec expiration serveur en filet de sécurité.
- Création de `maison-dashboard-v88.html` et mise à jour du lanceur.

### Ajouté
- Gestion des profils vidéo depuis chaque carte caméra : consultation, création, modification, suppression et mémorisation d'une préférence indépendante par caméra.
- Le profil Natif reste protégé ; les paramètres personnalisés sont validés dans l'interface avant envoi à l'API.
- Création de `maison-dashboard-v87.html` et mise à jour du lanceur.


### Ajouté
- Modèle de profils vidéo persistants et indépendants par caméra, avec profil Natif obligatoire et sélectionné par défaut.
- Migration automatique des registres caméra existants vers le modèle de profils, en préservant les sources RTSP, préférences audio, résolutions natives et paramètres PTZ.
- Validation des identifiants stables, noms uniques, résolutions sans suréchantillonnage, cadences et débits des profils personnalisés.
- Tests unitaires du modèle, de la migration et de la persistance des profils.
- Sélecteur 720p / 1080p indépendant pour chaque caméra ; le service local remplace directement la source RTSP `/stream2` ou `/stream1`, sans transcodage.
- Persistance du choix de résolution dans le registre privé du Raspberry Pi, partagée entre navigateurs et réappliquée au redémarrage du flux.
- Tests unitaires de sélection du chemin RTSP, de conservation des paramètres d'URL et de persistance de la résolution.
- Création de `maison-dashboard-v86.html` et mise à jour du lanceur.


### Modifié
- Dans la boîte de dialogue Paramètres, le contenu défile indépendamment tandis que les boutons Annuler et Enregistrer restent visibles en permanence.
- Création de `maison-dashboard-v85.html` et mise à jour du lanceur.


### Ajouté
- Ajout d’une case à cocher « Caméra montée tête en bas » dans le panneau PTZ ; il inverse simultanément les deux axes du joystick et mémorise le réglage individuellement par caméra.
- Création de `maison-dashboard-v84.html` et mise à jour du lanceur.


### Modifié
- Le bouton du header qui replie toutes les cartes d'historique en mode valeur déclenche également l'arrêt global de tous les flux vidéo actifs de la page via le service go2rtc ; les flux déjà arrêtés ne reçoivent pas de commande supplémentaire.
- Le résultat de l'arrêt global (flux arrêtés, déjà arrêtés et éventuelles erreurs) est affiché dans la barre d'état.
- Création de `maison-dashboard-v83.html` et mise à jour du lanceur.

### Modifié
- Suppression complète de l’arrêt local des flux caméra : retrait du bouton, de son traitement et de la préférence locale associée. L’arrêt global via go2rtc et le redémarrage restent disponibles.
- Désactivation du bouton « Pilotage PTZ » lorsque le flux est arrêté ; vérification supplémentaire de l’état réel du flux côté service juste avant l’ouverture du panneau.
- Allègement du panneau PTZ : retrait des quatre libellés de section/champ demandés, conservation des commandes et ajout d’un nom accessible au sélecteur de positions prédéfinies.
- Harmonisation des espacements verticaux des commandes PTZ avec une grille régulière.
- Création de `maison-dashboard-v82.html` et mise à jour du lanceur.

### Simplifié
- Suppression du bouton STOP ONVIF et de son endpoint de commande, qui n'apportait pas d'effet utile sur la caméra testée. La pause locale du joystick est conservée pour interrompre l'émission de nouvelles impulsions `RelativeMove` lorsqu'on relâche le joystick ou quitte le panneau.
- Suppression de la création de positions prédéfinies : retrait du bouton « Mémoriser », du champ de nom et de leur traitement dans le navigateur et le service Python. La liste et le rappel des positions déjà enregistrées sur la caméra restent disponibles.
- Création de `maison-dashboard-v81.html` et mise à jour du lanceur.
- Suppression du test unitaire dédié à l'ancienne commande ONVIF `Stop` ; les tests de mouvement relatif et de rappel des positions restent en place.

### Modifié
- Remplacement du coefficient de déplacement fixe par deux gains `GainPTZ` configurables, ainsi que deux vitesses `VitesseONVIF` indépendantes pour les profils PC et Mobile.
- Suppression du slider de vitesse du panneau PTZ ; les quatre réglages sont désormais regroupés dans deux groupbox des paramètres et mémorisés dans le `localStorage` de chaque navigateur.
- Détection automatique du profil PC/Mobile selon le périphérique de pointage principal ; les valeurs initiales conservent le comportement précédent (gain 0,08 et vitesse ONVIF 0,50).
- Le navigateur applique désormais le gain aux composantes du joystick ; le service ONVIF transmet directement les translations relatives normalisées.

### Modifié
- Inversion des deux axes du joystick PTZ : gauche/droite et haut/bas correspondent désormais aux sens physiques attendus.

### Ajouté
- Déplacements physiques PTZ par petits pas `RelativeMove` successifs ; abandon de `ContinuousMove`, qui échoue avec la Tapo C200 testée.
- Zoom logiciel du lecteur dans le panneau PTZ (1× à 3×), avec indicateur et réinitialisation ; aucune commande de zoom ONVIF n’est envoyée.
- Encapsulation temporaire du lecteur vidéo dans une fenêtre de recadrage ; le lecteur retrouve son emplacement et son affichage d’origine à la fermeture du panneau.
- Création de `maison-dashboard-v80.html` et mise à jour du lanceur.
- Panneau de pilotage PTZ par caméra, avec vidéo agrandie, joystick tactile/souris NippleJS, vitesse réglable, zoom continu, arrêt explicite et gestion des positions prédéfinies ONVIF.
- API ONVIF dans le service auxiliaire Python avec configuration indépendante par caméra ; les identifiants sont conservés uniquement dans le registre privé du Raspberry Pi.
- Commande Audio activé / Audio coupé sur chaque carte caméra, avec un état partagé entre tous les navigateurs et conservé sur le Raspberry Pi.
- Le service auxiliaire bascule l'unique source go2rtc entre le RTSP original (audio activé) et la variante vidéo seule avec #media=video (audio coupé), en recréant le flux actif.
- Persistance de la préférence audio dans le registre privé des caméras ; un choix fait pendant un arrêt global est appliqué au prochain démarrage.
- Création de maison-dashboard-v77.html ; les lecteurs vidéo restent préservés pendant les actualisations ordinaires.

### Compatibilité
- Les caméras déjà enregistrées conservent leur comportement audio actuel après la mise à jour ; l'audio reste activé par défaut jusqu'à une action explicite.

### Corrigé
- Correction de l'installation ONVIF : récupération de l'archive source `onvif-zeep 0.2.12`, vérification de son empreinte SHA-256 et installation de l'ensemble des ressources WSDL dans `vendor/wsdl`.

Ce fichier retrace les évolutions notables de MyDomoticz, de la plus récente à la plus ancienne. Il décrit les changements du projet, sans détailler les opérations Git ou les statuts des Pull Requests.

### Historique technique antérieur au versionnement officiel
### Ajouté
- Nouveau type de ligne « caméra » dans les classeurs IDX : la colonne A contient le nom du flux go2rtc, la colonne B son libellé et la colonne C le marqueur « caméra ».
- Cartes vidéo intégrées utilisant le lecteur universel go2rtc (stream.html) avec sélection automatique WebRTC/MSE/HLS.
- Adresse du serveur go2rtc configurable dans les paramètres du tableau de bord, mémorisée dans le navigateur ; valeur par défaut : même hôte que Domoticz, port 1984.
- Documentation et exemple de configuration go2rtc sans identifiants réels. Les secrets RTSP restent dans la configuration locale de go2rtc, jamais dans Excel.
- Création de maison-dashboard-v73.html.

### Modifié
- Le chargement des classeurs accepte désormais les noms de flux caméra en première colonne, en plus des IDX numériques Domoticz.


### Ajouté
- Personnalisation du nom affiché de chaque page depuis les paramètres : sélection du fichier IDX, modification du libellé, validation avec `+` et réinitialisation au nom technique.
- Mémorisation des correspondances dans le navigateur, indépendamment du nom réel du classeur.
- Création de `maison-dashboard-v69.html`.


### Modifié
- Découverte automatique des pages au chargement : le dashboard recherche les classeurs `IDX1.xlsx` à `IDX9.xlsx` dans son propre répertoire et construit le menu dans l'ordre numérique.
- Le nom affiché de chaque page est le nom du classeur sans extension ; les extensions `.xlsx` et `.XLSX` sont acceptées.
- Suppression des déclarations de pages codées en dur : ajouter ou retirer un classeur suffit à modifier les pages disponibles.
- Création de `maison-dashboard-v68.html`.

### Ajouté
- Préparation du mode multi-pages avec un menu déroulant dans le header : **Maison** charge `IDX2.xlsx` et **Page 2** charge `IDX1.xlsx`.
- Sélection de page mémorisée dans le navigateur ; chaque page recharge indépendamment ses équipements, historiques et actions depuis son propre classeur Excel.
- Protection contre les réponses asynchrones tardives lors d'un changement de page, afin d'éviter de mélanger les équipements de deux configurations.
- Création de `maison-dashboard-v67.html`.


### Ajouté
- Prise en charge des équipements `switchV` (état binaire en lecture seule) et `switchT` (bouton ON/OFF commandable) déclarés en troisième colonne de `IDX2.xlsx`.
- Lecture des états binaires depuis les données des équipements Domoticz ; après une commande `switchT`, relecture de l'état pour confirmer la mise à jour.
- Colonne E facultative : nom officiel d'une icône Lucide en `kebab-case` (par exemple `lightbulb`, `door-open`, `car-front`, `footprints`, `droplets` ou `thermometer`) ; une valeur vide utilise une icône automatique et un nom inconnu retombe sur `house`.
- Chargement de la bibliothèque Lucide et rendu réel des SVG sur les cartes classiques, `switchV` et `switchT` ; suppression de la table de conversion en emojis.
- Boutons `switchT` arrondis, colorés et légèrement en relief.
- Création de `maison-dashboard-v66.html`.

### Ajouté
- Reconnaissance du marqueur `counter` en troisième colonne de `IDX2.xlsx`, avec affichage de la valeur et consultation de l'historique comme pour `temp`.
- Utilisation de l'API Domoticz `type=command&param=graph&sensor=counter` pour les historiques de compteurs ; les équipements `temp` conservent `sensor=temp`.
- Activation de `method=1` pour l'historique journalier des compteurs afin de récupérer les mesures de consommation instantanée ; les périodes longues restent en mode agrégé.
- Lecture robuste des champs `v1`, `v2` et `v3` lorsqu'ils sont présents et non vides, avec cumul des phases disponibles ; recours à `v` pour les compteurs qui ne fournissent pas ces champs.
- Création de `maison-dashboard-v27.html`.

### Amélioré
- Resserrement supplémentaire de l'espace entre les dates de l'axe horizontal et le séparateur des statistiques : marge portée de -6 à -12 px, soit 6 px supplémentaires gagnés sur la hauteur de la carte.
- Création de `maison-dashboard-v21.html`.

### Amélioré
- Réduction de l'espace entre les libellés de dates de l'axe horizontal et le séparateur des statistiques dans les cartes d'historique ; la hauteur totale des cartes diminue de 6 px sans modifier le tracé.
- Création de `maison-dashboard-v20.html`.

### Amélioré
- Remplacement des libellés du header par des icônes : actualisation, paramètres et actions. Les boutons conservent une taille uniforme et disposent d'intitulés accessibles et d'infobulles.
- Création de `maison-dashboard-v19.html`.


### Amélioré
- Taille des icônes réduite sur les cartes d'équipement sans courbe (34 px au lieu de 42 px).
- Création de `maison-dashboard-v18.html`.


### Amélioré
- Cartes d'équipement classiques harmonisées avec les cartes d'historique : marges intérieures et interlignes resserrés, bordure renforcée.
- Création de `maison-dashboard-v17.html`.


### Amélioré
- Marges supérieures réduites dans les cartes d'historique et espace sous les dates de l'axe horizontal diminué.
- Création de `maison-dashboard-v16.html`.


### Amélioré
- Interlignes resserrés entre le nom, la valeur et le libellé des cartes d'historique.
- Création de `maison-dashboard-v15.html`.


### Amélioré
- Libellés des boutons de période raccourcis sur les cartes d'historique : `24 H`, `7 J`, `30 J` et `1 A`.
- Création de `maison-dashboard-v14.html`.


### Amélioré
- Ajout d'un séparateur horizontal au-dessus des statistiques des cartes d'historique.
- Réduction de l'espace entre l'axe horizontal et ses libellés de dates.
- Création de `maison-dashboard-v13.html`.

### Amélioré
- Contraste renforcé pour tous les boutons : bordures plus épaisses, fonds et textes différenciés selon le thème, états de survol, de sélection, de focus et de désactivation mieux marqués.
- Création de `maison-dashboard-v12.html`.

### Ajouté
- Les lignes dont la troisième colonne de `IDX2.xlsx` / `IDX2.XLS` contient `historique` affichent une carte intégrée avec température actuelle, courbe et statistiques min./moy./max.
- Choix de période : 24 heures, 7 jours, 30 jours ou 1 an, via l'API historique Domoticz.
- Reconnaissance de `historique` insensible à la casse et aux espaces superflus.
- Création de `maison-dashboard-v11.html`.

### Modifié
- La troisième colonne de `IDX2.xlsx` / `IDX2.XLS` utilise désormais des marqueurs explicites : `main` affiche l'équipement dans la grille et `VirtualSensorSlot` crée un bouton dans « Action... ».
- Les lignes entièrement vides conservent leur rôle de séparateurs de rangée ; les cellules contenant une autre valeur ne sont pas traitées.
- Création de `maison-dashboard-v10.html` pour cette évolution.

### Modifié
- Les lignes entièrement vides de `IDX2.xlsx` / `IDX2.XLS` créent un début de nouvelle rangée dans la grille des équipements et dans la boîte « Action... ».
- Création de `maison-dashboard-v9.html` pour cette évolution.

### Modifié
- Les équipements de la fenêtre principale et les boutons de la boîte « Action... » suivent explicitement l'ordre des lignes du classeur `IDX2.xlsx` / `IDX2.XLS`.
- Création de `maison-dashboard-v8.html` pour cette évolution.

### Ajouté
- Choix du thème graphique depuis la boîte de dialogue « Paramètres... » : Automatique, Classique clair, Sombre, Nature et Bleu nuit.
- Mémorisation du thème choisi dans le navigateur ; le mode Automatique suit la préférence clair/sombre du système.
- Création de `maison-dashboard-v7.html` pour cette évolution.


### Ajouté
- Bouton « Action... » ouvrant une boîte de dialogue alimentée par les lignes de `IDX2.xlsx` / `IDX2.XLS` dont la troisième colonne est renseignée.
- Chaque bouton reprend le libellé de la deuxième colonne et envoie à Domoticz une commande d'activation (`switchcmd=On`) pour l'IDX de la première colonne.
- Création de `maison-dashboard-v6.html` pour cette évolution.

### Modifié
- Le tableau de bord distingue maintenant les lignes d'affichage (troisième colonne vide) des lignes d'action (troisième colonne renseignée).
- Les équipements associés à une ligne dont la troisième colonne de `IDX2.xlsx` / `IDX2.XLS` est renseignée ne sont plus affichés.
- Création de `maison-dashboard-v5.html` pour cette évolution.


### Ajouté
- Bouton « Paramètres... » permettant de régler la période d'actualisation automatique de 5 secondes à 1 heure (30 secondes par défaut), avec mémorisation du réglage dans le navigateur.
- Création de `maison-dashboard-v4.html` pour cette évolution.

### Modifié
- Simplification du tableau de bord : le header ne conserve que le bouton « Actualiser », la section « Résumé » et le texte de version/fonctionnement en bas de page sont supprimés.

### Ajouté
- Lecture dynamique des IDX depuis la première colonne du classeur `IDX2.xlsx` ou `IDX2.XLS`, chargé au démarrage de la page.
- Séparation entre une page d'entrée Domoticz et le tableau de bord autonome, installé à côté dans `www/templates`.
- Ouverture automatique du tableau de bord dans un nouvel onglet, avec un lien de secours si le navigateur bloque l'ouverture.
- Mise en page autonome utilisant toute la largeur disponible du navigateur.
- Règle de versionnement documentée : chaque évolution du tableau de bord autonome crée un nouveau fichier `maison-dashboard-vN.html`, avec un numéro supérieur au précédent.
- Génération automatique par GitHub Actions d'un ZIP de déploiement contenant le lanceur, le tableau de bord versionné actif et un fichier d'instructions, pour les Pull Requests qui modifient le tableau de bord.

### Amélioré
- Utilisation de `maison-dashboard-v2.html` pour contourner les caches qui ignorent les paramètres de requête dans l'URL du tableau de bord.
- Ajout d'un paramètre d'URL variable à chaque ouverture du tableau de bord pour éviter la réutilisation d'une ancienne page HTML en cache.
- Ajout d’un paramètre variable à l’URL du classeur Excel, en complément de `cache: "no-store"`, pour éviter la réutilisation d’une ancienne copie de `IDX2.xlsx`.
- Mise en forme du HTML, du CSS et du JavaScript pour faciliter la lecture et la maintenance.
- Suppression de la liste d’IDX codée en dur au profit du classeur Excel.

### Documentation
- Le README décrit la procédure d'incrémentation, la mise à jour du lanceur, la conservation des anciennes versions, les fichiers à déployer ensemble et la récupération de l'artefact ZIP généré par GitHub Actions.


### Version historique initiale — 2026-10-29 (hors versionnement officiel)
### Ajouté
- Première page de tableau de bord Domoticz responsive pour PC, tablette et smartphone.
- Affichage des équipements avec recherche et filtre par catégorie.
- Actualisation automatique toutes les 30 secondes et indicateur de connexion.
- Consultation en lecture seule : aucun ordre n'est envoyé aux équipements.
- Documentation d'installation et de gestion des versions dans le README.
- Notes sur l'exploration de la base SQLite Domoticz.

### Sécurité
- Ajout de règles d'exclusion pour éviter de versionner les bases de données locales, secrets et fichiers temporaires.

### À valider
- Compatibilité des endpoints de l'API JSON avec la version de Domoticz installée sur le Raspberry Pi.
- Fonctionnement de la page dans l'interface Domoticz réelle.


