# Entraînement aux conflits git 🥊

Un dépôt pour s'entraîner **à deux** à créer et résoudre des conflits de merge.

- **Joueur A** et **Joueur B** travaillent chacun sur leur machine.
- Chaque exercice touche des fichiers ou des lignes différents : vous pouvez les faire dans n'importe quel ordre.
- Après chaque exercice, la branche `main` contient le résultat résolu, et on passe au suivant.

---

## 0. Mise en place (une seule fois)

Le propriétaire du dépôt ajoute l'ami comme collaborateur :
**Settings → Collaborators → Add people**, ou en ligne de commande :
```bash
gh api -X PUT repos/tweetymonster21/conflits/collaborators/PSEUDO_DE_L_AMI
```
L'ami doit ensuite accepter l'invitation (mail ou https://github.com/notifications).

Puis chacun :

```bash
git clone https://github.com/tweetymonster21/conflits.git
cd conflits

# Conseillé : affiche aussi la version d'origine dans les conflits
git config merge.conflictstyle zdiff3
```

---

## Le schéma de base (pour tous les exercices)

```
1. A et B : git switch main && git pull
2. A et B : chacun crée SA branche et fait SA modification (voir l'exercice)
3. A      : push + merge de sa branche dans main (PR GitHub ou en local)
4. B      : récupère le nouveau main et le merge dans sa branche  ➜  💥 CONFLIT
5. B      : résout, commit, push, merge dans main
```

Commandes correspondantes :

```bash
# Étape 2 (chacun de son côté)
git switch -c exo1-a        # ou exo1-b pour B
# ... modifier le fichier ...
git commit -am "exo1: modif de A"
git push -u origin exo1-a

# Étape 3 (A) : ouvrir une PR sur GitHub et la merger, ou bien :
git switch main && git merge exo1-a && git push

# Étape 4 (B)
git switch exo1-b
git pull origin main        # = fetch + merge de origin/main  ➜  CONFLIT

# Étape 5 (B)
git status                  # liste les fichiers en conflit
# ... éditer les fichiers, retirer les marqueurs <<<<<<< ======= >>>>>>> ...
git add <fichier>
git commit                  # termine le merge
git push
# puis merger exo1-b dans main (PR ou en local)
```

👉 **Inversez les rôles à chaque exercice** pour que chacun résolve des conflits.

---

## Exercices

### Exo 1 — Le classique : même ligne modifiée
**Fichier :** `recettes/crepes.md`

| A | B |
|---|---|
| Change `- 4 œufs` en `- 3 œufs` | Change `- 4 œufs` en `- 5 œufs` |

**But :** lire les marqueurs `<<<<<<<`, `|||||||`, `=======`, `>>>>>>>` et choisir une version (ou une troisième !).

---

### Exo 2 — Deux ajouts au même endroit
**Fichier :** `CONTRIBUTEURS.md`

| A | B |
|---|---|
| Ajoute son prénom à la fin de la liste | Ajoute son prénom à la fin de la liste |

**But :** comprendre que deux *ajouts* au même endroit font aussi un conflit. Ici la bonne résolution est de **garder les deux**.

---

### Exo 3 — Plusieurs conflits dans un même fichier
**Fichier :** `src/calculatrice.py`

| A | B |
|---|---|
| Dans `division`, ajoute une vérification : si `b == 0`, `raise ValueError("Division par zéro")` | Dans `division`, ajoute : si `b == 0`, `return None` |
| Change le message de `afficher_resultat` en `f"{operation} = {resultat}"` | Change le message de `afficher_resultat` en `f"[{operation}] -> {resultat}"` |
| Ajoute une fonction `puissance(a, b)` après `division` | Ajoute une fonction `modulo(a, b)` après `division` |

**But :** gérer plusieurs zones de conflit dans un fichier, et vérifier que le code **fonctionne encore** après résolution :
```bash
python3 src/calculatrice.py
```

---

### Exo 4 — Conflit dans du JSON
**Fichier :** `src/config.json`

| A | B |
|---|---|
| `"theme": "sombre"` et ajoute `"Carole"` à la fin de `auteurs` | `"theme": "auto"` et ajoute `"David"` à la fin de `auteurs` |

**But :** attention aux **virgules** ! Après résolution, vérifier que le JSON est valide :
```bash
python3 -m json.tool src/config.json
```

---

### Exo 5 — Modifié d'un côté, supprimé de l'autre
**Fichier :** `src/utils.py`

| A | B |
|---|---|
| Supprime le fichier : `git rm src/utils.py` | Ajoute une fonction `est_impair(n)` dans `src/utils.py` |

**But :** un conflit sans marqueurs dans le fichier. `git status` affiche `deleted by them` / `deleted by us`. Pour résoudre :
```bash
git add src/utils.py   # garder le fichier (avec la modif)
# ou
git rm src/utils.py    # accepter la suppression
```

---

### Exo 6 — Les deux renomment le même fichier
**Fichier :** `recettes/guacamole.md`

| A | B |
|---|---|
| `git mv recettes/guacamole.md recettes/guacamole-maison.md` | `git mv recettes/guacamole.md recettes/guaca.md` |

**But :** conflit *rename/rename*. Choisir un nom, `git rm` l'autre, `git add` celui qu'on garde.

---

### Exo 7 — Rebase au lieu de merge
**Fichier :** `recettes/crepes.md` (section **Étapes**)

| A | B |
|---|---|
| **3 commits séparés** : reformule l'étape 2, puis l'étape 4, puis l'étape 6 | **3 commits séparés** : reformule l'étape 2, puis l'étape 4, puis l'étape 6 (autrement) |

A merge d'abord. Puis B, **au lieu de `git pull origin main`** :
```bash
git fetch origin
git rebase origin/main      # le conflit arrive commit par commit
# résoudre, puis :
git add <fichier>
git rebase --continue       # passe au commit suivant
# ...
git push --force-with-lease # l'historique de la branche a été réécrit
```

**But :** voir la différence avec un merge (un conflit par commit, historique linéaire).
⚠️ Pendant un rebase, `ours` = la branche **main**, `theirs` = **vos** commits (c'est l'inverse du merge !).

---

### Exo 8 — Résoudre directement sur GitHub
Refaites l'exo 1 ou 2 sur une autre ligne/fichier, mais au lieu de résoudre en local, ouvrez la PR de B sur GitHub : le bouton **Resolve conflicts** apparaît. Résolvez dans l'éditeur web.

---

### Exo bonus — À vous d'inventer
Chacun prépare en secret une branche qui va conflicter avec celle de l'autre, sans se concerter. Le premier qui résout proprement gagne 🏆

---

## Antisèche

| Commande | Effet |
|---|---|
| `git status` | Voir les fichiers en conflit (`both modified`, `deleted by them`...) |
| `git diff` | Voir les conflits restants |
| `git merge --abort` | Annuler le merge en cours, revenir à avant |
| `git rebase --abort` | Annuler le rebase en cours |
| `git checkout --ours <f>` | Garder **ma** version du fichier entier (merge) |
| `git checkout --theirs <f>` | Garder **leur** version du fichier entier (merge) |
| `git log --merge -p <f>` | Voir les commits qui causent le conflit sur ce fichier |
| `git mergetool` | Ouvrir un outil graphique de résolution |
| `git diff main...exo1-b` | Prévisualiser ce qu'une branche apporte par rapport à main |
| `git config rerere.enabled true` | Git se souvient de vos résolutions et les rejoue |

**Les marqueurs** (avec `zdiff3`) :
```
<<<<<<< HEAD
ma version
||||||| base
la version d'origine (avant que chacun modifie)
=======
leur version
>>>>>>> origin/main
```
Le fichier n'est résolu que quand **tous** les marqueurs ont disparu. Astuce : `grep -rn '<<<<<<<' .`

**VS Code** affiche des boutons *Accept Current / Accept Incoming / Accept Both* au-dessus de chaque conflit, et un *Merge Editor* à 3 panneaux.

---

## Remettre le dépôt à zéro

L'état initial est marqué par le tag `depart`. Pour repartir de zéro (attention, ça écrase `main`) :
```bash
git switch main
git reset --hard depart
git push --force
```
Puis l'autre joueur : `git fetch && git switch main && git reset --hard origin/main`.
