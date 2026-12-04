# Versionnement et publications de MyDomoticz

MyDomoticz distingue désormais deux numérotations indépendantes.

## Version officielle du projet

La version globale suit **Semantic Versioning (SemVer)**, au format `MAJOR.MINOR.PATCH` :

- **MAJOR** : évolution incompatible avec les usages ou configurations existants ;
- **MINOR** : nouvelle fonctionnalité compatible ;
- **PATCH** : correction de défaut ou amélioration compatible.

La version candidate à la prochaine publication est inscrite dans le fichier racine `VERSION`, sans préfixe `v` (par exemple `1.0.0`). Le tag Git correspondant porte le préfixe `v` (par exemple `v1.0.0`).

Le versionnement officiel de MyDomoticz démarre à **1.0.0**. Il ne reconstitue pas les versions historiques du dépôt et ne reprend pas les anciens indices HTML. L'ancienne entrée de CHANGELOG datée d'octobre 2026 est conservée comme repère historique, sans constituer une publication officielle de cette nouvelle série.

## Indice technique des fichiers HTML

Les suffixes `v116`, `v117`, etc. des fichiers `maison-vN.html` et `maison-dashboard-vN.html` restent un mécanisme indépendant de cache navigateur.

- Ils continuent à augmenter à chaque évolution fonctionnelle du tableau de bord, selon la règle documentée dans le README.
- Ils ne sont ni des versions SemVer, ni des tags Git.
- Une évolution limitée à la documentation, au packaging ou au versionnement global ne consomme aucun indice HTML.

## CHANGELOG

Le fichier `CHANGELOG.md` conserve une section `[Non publié]` pour les changements destinés à la prochaine version officielle.

Lorsqu'une publication est préparée :

1. déplacer les changements concernés de `[Non publié]` vers une section numérotée, par exemple `[1.0.0] - AAAA-MM-JJ` ;
2. ajouter une nouvelle section vide `[Non publié]` en tête ;
3. mettre à jour `VERSION` avec le numéro de la prochaine publication ;
4. vérifier que le numéro de `VERSION` correspondra exactement au tag qui sera créé.

L'historique technique antérieur à l'adoption de ce versionnement reste conservé, mais n'est pas converti rétroactivement en versions officielles.

## Cycle d'une publication

1. Regrouper les évolutions validées dans `main` jusqu'à obtenir un ensemble cohérent.
2. Préparer le numéro SemVer dans `VERSION` et les notes correspondantes dans `CHANGELOG.md`, au moyen d'une Pull Request.
3. Faire fusionner cette Pull Request dans `main`.
4. Créer sur le commit retenu de `main` un tag Git annoté correspondant exactement à `VERSION`, avec le préfixe `v` (par exemple `v1.0.0`).
5. Publier la GitHub Release associée à ce tag. Le workflow de publication construit le ZIP de déploiement et le joint à la Release.

La création du tag et la publication sont des opérations distinctes de la fusion d'une Pull Request. Elles ne sont pas effectuées automatiquement par une Pull Request.

## ZIP de déploiement

Le workflow conserve la génération d'un artefact temporaire pour les Pull Requests qui modifient le dashboard. Lorsqu'un tag officiel `vX.Y.Z` est poussé, il vérifie sa correspondance avec `VERSION`, construit le même ZIP de déploiement et l'attache à la GitHub Release. Le ZIP contient également le fichier `VERSION` pour identifier la version globale du projet.

Les classeurs IDX et les données propres à l'installation ne sont jamais ajoutés au ZIP.
