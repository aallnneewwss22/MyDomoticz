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

Le fichier `CHANGELOG.md` conserve une section `[Non publié]` en tête pour les changements destinés à la prochaine version officielle.

La préparation du changelog est automatisée par le workflow GitHub Actions **Prepare release changelog**, déclenché manuellement depuis l'onglet Actions :

1. saisir le numéro de version à préparer ; il doit être identique au contenu de `VERSION` ;
2. éventuellement saisir la date de publication au format `AAAA-MM-JJ` ; si elle est laissée vide, la date UTC du jour est utilisée ;
3. lancer le workflow.

Le workflow vérifie le format SemVer, la concordance avec `VERSION`, l'existence d'une seule section `[Non publié]`, la présence de changements à publier et l'absence d'une section déjà créée pour cette version. Il déplace ensuite les entrées de `[Non publié]` sous une section datée `[X.Y.Z] - AAAA-MM-JJ`, laisse une nouvelle section `[Non publié]` vide en tête et ouvre une Pull Request intitulée selon Conventional Commits.

Le workflow ne modifie pas directement `main`, ne change pas `VERSION` et ne crée aucun tag. La Pull Request doit être relue puis fusionnée avant la création du tag. Si aucune entrée n'est en attente ou si une vérification échoue, la préparation s'arrête sans créer de Pull Request.

L'historique technique antérieur à l'adoption de ce versionnement reste conservé, mais n'est pas converti rétroactivement en versions officielles.

## Cycle d'une publication

1. Regrouper les évolutions validées dans `main` jusqu'à obtenir un ensemble cohérent et mettre à jour `VERSION` avec le numéro SemVer retenu.
2. Lancer **Prepare release changelog** depuis GitHub Actions pour préparer automatiquement la section de version et ouvrir la Pull Request.
3. Relire puis faire fusionner cette Pull Request dans `main`. Le commit fusionné contient donc déjà le changelog final de la version.
4. Créer sur ce commit de `main` un tag Git annoté correspondant exactement à `VERSION`, avec le préfixe `v` (par exemple `v1.0.0`).
5. Le push du tag déclenche le workflow de publication : il vérifie la correspondance entre tag et `VERSION`, construit le ZIP de déploiement et le joint à la GitHub Release.

Le tag est ainsi posé sur un état du dépôt qui contient déjà le changelog définitif. Le workflow déclenché par le tag ne modifie pas le dépôt et ne déplace jamais le tag. La création du tag et la publication ne sont pas effectuées automatiquement par la Pull Request.

## ZIP de déploiement

Le workflow conserve la génération d'un artefact temporaire pour les Pull Requests qui modifient le dashboard. Lorsqu'un tag officiel `vX.Y.Z` est poussé, il vérifie sa correspondance avec `VERSION`, construit le même ZIP de déploiement et l'attache à la GitHub Release. Le ZIP contient également le fichier `VERSION` pour identifier la version globale du projet.

Les classeurs IDX et les données propres à l'installation ne sont jamais ajoutés au ZIP.
