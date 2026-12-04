# Convention des commits et des Pull Requests

MyDomoticz utilise la convention **Conventional Commits** pour les messages de commit et les titres des Pull Requests. Cette convention rend l'historique Git lisible et facilite la préparation des notes de version.

## Format

```text
<type>(<scope>)!: <description>
```

- `type` est obligatoire et écrit en minuscules.
- `scope` est facultatif ; il précise la partie du projet concernée.
- `!` est facultatif ; il signale un changement incompatible.
- La description est courte, commence par une minuscule lorsque la langue le permet, et ne se termine pas par un point.
- Les descriptions peuvent être rédigées en français.

Le format sans scope est également valide : `fix: corriger le rafraîchissement`.

## Types utilisés dans MyDomoticz

| Type | Utilisation |
| --- | --- |
| `feat` | Nouvelle fonctionnalité visible ou capacité ajoutée |
| `fix` | Correction d'un défaut |
| `docs` | Documentation uniquement |
| `style` | Mise en forme sans changement de comportement |
| `refactor` | Réorganisation du code sans changement fonctionnel attendu |
| `perf` | Amélioration des performances |
| `test` | Ajout ou modification de tests |
| `build` | Dépendances ou système de construction/packaging |
| `ci` | GitHub Actions et intégration continue |
| `chore` | Maintenance ou tâches de projet sans catégorie plus précise |
| `revert` | Annulation d'un commit précédent |

Choisir le type qui décrit le mieux l'effet principal du changement. Ne pas utiliser `feat` pour une simple modification documentaire, ni `fix` pour une refactorisation sans correction de comportement.

## Scopes conseillés

Les scopes ne constituent pas une liste fermée. Utiliser un nom court, stable et en minuscules, par exemple :

- `dashboard` : interface et logique du tableau de bord ;
- `camera` : cartes caméra, PTZ et profils vidéo ;
- `go2rtc` : service média et intégration go2rtc ;
- `settings` : paramètres et sauvegardes ;
- `docs` ou `contributing` : documentation ;
- `release` : versionnement, tags et publications ;
- `ci` ou `build` : workflows et packaging.

## Exemples de commits

```text
feat(dashboard): ajouter le choix des icônes SVG
fix(camera): rétablir le lecteur après fermeture du panneau PTZ
docs(wireguard): préciser le réglage DNS Android
refactor(dashboard): centraliser le rafraîchissement des graphiques
test(camera): couvrir la restauration des profils
ci(build): valider les ressources SVG du ZIP
chore(release): préparer la version 1.0.0
```

Pour un changement incompatible, ajouter `!` après le type ou le scope :

```text
feat(api)!: remplacer le format de configuration caméra
```

Expliquer ensuite l'incompatibilité dans le corps du commit ou dans un pied de message :

```text
BREAKING CHANGE: les anciennes clés de configuration ne sont plus acceptées.
```

## Titres des Pull Requests

Le **titre de chaque Pull Request** suit exactement le même format :

```text
<type>(<scope>): <description>
```

Exemples :

- `feat(dashboard): ajouter les icônes SVG personnalisées`
- `fix(camera): corriger la reprise du flux après actualisation`
- `docs(release): définir le versionnement officiel du projet`

Le corps de la Pull Request décrit librement le contexte, les changements, les validations et les éventuelles limites. Seul le titre doit respecter le format Conventional Commits.

## Fusion des Pull Requests

Privilégier la fusion **Squash and merge** : le titre Conventional Commits de la Pull Request devient alors le message du commit intégré à `main`. Si une autre méthode de fusion est utilisée, vérifier que les commits qui arrivent sur `main` respectent eux aussi la convention.

Les commits intermédiaires d'une branche de travail doivent également être nommés selon cette convention. Il n'est pas nécessaire de réécrire l'historique ancien : la règle s'applique aux nouveaux commits à partir de son adoption.

## Lien avec le versionnement

Les types `feat`, `fix` et les mentions `BREAKING CHANGE` aident à préparer les notes de publication. Ils ne déclenchent toutefois pas automatiquement une augmentation de version : le numéro officiel est choisi et inscrit dans `VERSION` au moment de préparer une publication, selon la politique décrite dans [versioning.md](versioning.md).
