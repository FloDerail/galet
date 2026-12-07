<p align="center">
  <img src="../data/icons/hicolor/scalable/apps/io.github.FloDerail.Galet.svg" width="128" alt="Logo de Galet">
</p>

# Galet — fiche de présentation et installation

*Un logiciel libre et open source créé par **Florian Dérail** — [florianderail.fr](https://florianderail.fr)*

![Galet, vue Icônes avec tags de couleur](screenshots/icones-tags.png)

## En bref

**Galet** est un explorateur de fichiers pour Linux, inspiré du **Finder d'Apple**.
Il est pensé pour Zorin OS, Ubuntu et tous les bureaux GNOME. C'est une application
**libre et gratuite** (licence GPL-3.0), écrite en Python avec GTK 4 et libadwaita :
elle s'intègre naturellement au thème et aux couleurs de votre système.

## Pourquoi Galet ?

> *« Je n'ai jamais trouvé un explorateur de fichiers qui me convienne vraiment. Alors j'ai
> décidé de développer le mien, pour qu'il corresponde exactement à ce que je voulais. »*
> — Florian Dérail, créateur de Galet

L'explorateur de GNOME est simple, mais il lui manque ce que les utilisateurs de Mac adorent :
les **tags de couleur**, la **vue en colonnes**, la **galerie**, les **actions rapides** ou les
**dossiers intelligents**. Galet les apporte, sans changer vos habitudes Linux — que vous soyez
sur **GNOME** ou sur **KDE Plasma**. Et comme c'est un logiciel libre, il peut maintenant convenir
à d'autres aussi.

## Ce que Galet sait faire

| | |
|---|---|
| 🏷️ **Tags de couleur** | Clic droit → une pastille de couleur. Les tags apparaissent à côté des noms, et la barre latérale liste tous les fichiers d'un même tag. |
| 🗂️ **4 présentations** | Icônes, Liste (triable, groupable par type, date ou tag), **Colonnes** avec aperçu, **Galerie** (`Ctrl+1` à `Ctrl+4`). |
| 📑 **Onglets** | `Ctrl+T` pour ouvrir un onglet, glisser-déposer de fichiers sur un onglet. |
| 👁️ **Aperçus** | Coup d'œil avec `Espace`, panneau d'aperçu (`Ctrl+Maj+P`), « Lire les informations » (`Ctrl+I`), miniatures des photos, vidéos et PDF. |
| ⚡ **Actions rapides** | Pivoter, convertir en JPEG ou PNG, réduire une image, créer un PDF, compresser en ZIP, extraire une archive. |
| ↩️ **Confort** | Annuler (`Ctrl+Z`), renommer sur place (`F2`), dupliquer (`Ctrl+D`), sélection en tapant un nom, gestion des conflits de copie, barre de progression. |
| 🔍 **Recherche** | Dans le dossier, ses sous-dossiers ou tout le dossier personnel, avec filtres par type et par date, **et même dans le contenu** des textes, PDF et documents LibreOffice/Word. Les recherches s'enregistrent en **dossiers intelligents**. |
| 🔍 **Grande barre de recherche** | `Ctrl+F` ouvre une grande barre façon Spotlight, en mode **Simple** ou **IA**. Réglages → Général pour choisir la barre et le mode par défaut. |
| 🖼️ **Photos comprises par l'IA** | Clic droit → « Analyser les photos (IA) » : « photos de plage » trouve ensuite `IMG_2034.jpg`. Les descriptions restent sur votre ordinateur. |
| 🤖 **IA (facultative)** | Recherche en langage naturel (« les factures PDF de cette semaine ») et suggestions de tags. Au choix : **Ollama** (local, rien ne quitte votre ordinateur), **Claude**, **Mistral**, **Gemini**, **ChatGPT** (clé d'API rangée dans le trousseau GNOME), ou **Claude Code** / **Gemini CLI** (votre abonnement, sans clé). Désactivée par défaut. |
| 🌍 **Langues** | Français, anglais, espagnol, allemand, italien, portugais. |
| 🌐 **Serveurs** | `Ctrl+K` : gestionnaire de serveurs — partages Windows (SMB), SFTP, FTP, WebDAV (Nextcloud, kDrive…), NFS. Fiches avec identifiant et mot de passe (trousseau GNOME), connexion en un clic, terminal SSH, serveurs dans la barre latérale. |
| 🔐 **Chiffrement** | Liste des serveurs chiffrée (AES-256), mot de passe maître facultatif comme un coffre, sauvegardes chiffrées par mot de passe. |
| 💻 **Terminal intégré** | `Ctrl+²` / `Ctrl+`` ` ou `F4` : panneau terminal sous les fichiers, en onglets, ouvert dans le dossier courant ou en SSH sur un serveur SFTP. |
| ↔️ **Double panneau** | `F3` : ordinateur d'un côté, serveur de l'autre, glisser-déposer ou « Copier / Déplacer de l'autre côté ». |
| 📱 **Envoi vers le téléphone** | Avec Zorin Connect ou GSConnect, comme AirDrop. |
| 🎨 **Thèmes** | Système, **macOS** (pastilles rouge-orange-vert à gauche), **Windows 11** ou **Personnalisé** (couleur, boutons, coins, police), en clair ou en sombre. |
| 📁 **Dossiers colorés** | Clic droit → « Couleur du dossier ». Un dossier peut prendre la couleur de son tag, et la palette se règle dans Réglages → Dossiers. Chaque dossier retient aussi sa présentation, comme sur Mac. |
| 💾 **Sauvegarde** | Réglages → Avancé : exportez réglages, tags, couleurs de dossiers, favoris et serveurs dans un fichier **chiffré par mot de passe**, et réimportez-les plus tard ou sur un autre PC. |
| ⚙️ **Réglages** | `Ctrl+,` : dossier de départ, présentation par défaut, taille des icônes, éléments de la barre latérale, tags, serveurs… |
| ❓ **Aide** | `F1` : Réglages → Aide, avec **tous les raccourcis clavier** et un guide thème par thème (dont Git et GitHub pour débuter). |

| Colonnes | Galerie |
|---|---|
| ![Vue Colonnes](screenshots/colonnes.png) | ![Vue Galerie](screenshots/galerie.png) |
| **Icônes groupées, dossiers colorés** | **Recherche dans le contenu** |
| ![Vue groupée](screenshots/icones-groupees.png) | ![Recherche dans le contenu](screenshots/recherche-contenu.png) |
| **Aperçu et actions rapides** | **Réglages → IA locale** |
| ![Panneau d'aperçu](screenshots/panneau-apercu.png) | ![IA locale](screenshots/reglages-ia.png) |

### Serveurs, terminal et transferts (nouveau en 0.8 et 0.9)

Galet gère vos serveurs un peu comme **Termius** : chaque serveur a sa **fiche** (protocole, hôte,
port, dossier, identifiant) et se connecte en un clic depuis la barre latérale ou le gestionnaire
(`Ctrl+K`). Le mot de passe est rangé dans le **trousseau GNOME**, jamais dans un fichier.

| Gestionnaire de serveurs (`Ctrl+K`) | Fiche d'un serveur |
|---|---|
| ![Gestionnaire de serveurs](screenshots/serveurs-gestionnaire.png) | ![Fiche d'un serveur](screenshots/serveur-fiche.png) |

- **Connexion** : quand un serveur demande un mot de passe, Galet affiche sa propre fenêtre,
  pré-remplie, avec « Retenir le mot de passe ». Si la connexion échoue, un message clair l'explique.
- **Terminal SSH** en un clic pour les serveurs SFTP (vos clés `~/.ssh` sont utilisées).
- **Transférer** : le bouton ▥ d'une fiche ouvre le **double panneau**, votre ordinateur à gauche et
  le serveur à droite.

| Fenêtre de connexion | Liste des serveurs verrouillée |
|---|---|
| ![Fenêtre de connexion](screenshots/serveur-connexion.png) | ![Coffre verrouillé](screenshots/coffre-verrouille.png) |

#### Tout est chiffré

- La **liste des serveurs** (hôtes, identifiants, ports, dossiers) est chiffrée en **AES-256** avec
  GnuPG ; la clé est gardée dans le trousseau GNOME. Les serveurs déjà enregistrés sont chiffrés
  automatiquement au premier lancement de la version 0.9.
- **Mot de passe maître** (facultatif, Réglages → Serveurs → Sécurité) : la liste reste verrouillée
  comme un coffre jusqu'à ce que vous le saisissiez, une fois par session. Attention : s'il est
  oublié, la liste des serveurs ne peut pas être récupérée (vos fichiers sur les serveurs, eux, ne
  sont pas touchés).
- Les **sauvegardes** (Réglages → Avancé) sont chiffrées par un mot de passe de votre choix.

![Réglages → Serveurs → Sécurité](screenshots/reglages-securite.png)

#### Terminal intégré

`Ctrl+²` (la touche sous Échap) ou `F4` ouvre un **terminal sous les fichiers**, avec des onglets.
Il démarre dans le dossier affiché — ou directement en **SSH** quand vous êtes sur un serveur SFTP.
Le bouton 📁 y tape `cd` vers le dossier courant. Pendant que vous écrivez dans le terminal, les
raccourcis `Ctrl+lettre` lui sont réservés (`Ctrl+C`, `Ctrl+R`, `Ctrl+L`…).

![Terminal intégré](screenshots/terminal-integre.png)

#### Double panneau

`F3` affiche un **second panneau** à droite : votre ordinateur d'un côté, le serveur (ou n'importe
quel dossier) de l'autre. Glissez-déposez entre les deux, ou faites clic droit → « Copier / Déplacer
de l'autre côté ». Le côté actif est souligné en couleur.

![Double panneau](screenshots/double-panneau.png)

#### Fusionner et synchroniser (nouveau en 0.10)

Inutile de renvoyer tout un site pour trois pages modifiées :

- **Fusionner** : quand vous copiez un dossier qui existe déjà (par exemple `www` sur le serveur),
  la fenêtre de conflit propose « Fusionner » — seuls les fichiers **nouveaux ou modifiés** sont
  copiés, rien n'est supprimé.
- **Synchroniser** : dans le double panneau, le bouton ⟳ (ou clic droit → « Synchroniser avec
  l'autre côté… ») compare les deux dossiers et montre un **aperçu** avant d'envoyer : fichiers
  modifiés, nouveaux, identiques (ignorés), plus récents à destination (décochés). Vous cochez ce
  qui part. `.git`, `node_modules` et les fichiers temporaires sont ignorés. Le sens s'inverse d'un
  clic pour récupérer depuis le serveur. L'option « Supprimer aussi à destination… » est
  désactivée par défaut et demande une confirmation.
- Un fichier est considéré comme modifié si sa **taille** a changé ou s'il est **plus récent** que
  celui de la destination (comme rsync). En SFTP, les dates sont conservées : la comparaison est
  fiable.

![Synchroniser deux dossiers](screenshots/synchroniser.png)

#### Déployer avec Git (nouveau en 0.11)

Vous travaillez sur un site ou un projet suivi par **Git** ? Après un `git push` vers GitHub, Galet
envoie sur le serveur **uniquement les fichiers modifiés par les commits poussés**.

1. Ouvrez votre projet d'un côté du double panneau (`F3`) et le dossier du serveur de l'autre.
2. Le bouton « Déployer » de l'en-tête (ou clic droit → « Déployer les commits poussés (Git)… »)
   ouvre l'aperçu. La première fois, les fichiers suivis par Git sont comparés avec le serveur ;
   Galet retient ensuite le **dernier commit déployé** (chiffré dans le coffre, comme vos serveurs).
3. Aux fois suivantes, une **bannière** l'annonce : « 2 commits poussés depuis le dernier
   déploiement ». L'aperçu liste les commits et les fichiers : ajoutés et modifiés (cochés), supprimés
   dans Git (décochés par défaut).

C'est le **contenu du commit poussé** qui part (`origin/main`), jamais vos modifications non
commitées ni vos commits pas encore poussés : le serveur reflète exactement ce qui est sur GitHub.
Les fichiers non suivis ou ignorés par Git (`.env`, `node_modules`…) ne partent pas.

| Après un push | Aperçu du déploiement |
|---|---|
| ![Bannière de déploiement](screenshots/deployer-banniere.png) | ![Déployer avec Git](screenshots/deployer-git.png) |

### Thèmes

Réglages (`Ctrl+,`) → **Apparence** : Système, macOS, Windows 11 ou Personnalisé, en clair ou en sombre.

| macOS | Windows 11 (sombre) |
|---|---|
| ![Thème macOS](screenshots/theme-macos.png) | ![Thème Windows 11](screenshots/theme-windows-sombre.png) |

![Réglages → Apparence](screenshots/reglages-apparence.png)

Toutes les nouveautés de chaque version sont listées dans [CHANGELOG.md](../CHANGELOG.md).

### Où sont stockés les tags ?

Dans le fichier lui-même, dans un « attribut étendu » (`user.xdg.tags`), selon la norme
freedesktop. Le tag suit donc le fichier quand on le déplace ou le renomme, et KDE Dolphin
sait aussi le lire. Sur les disques qui ne le permettent pas (clés USB en FAT, serveurs
réseau), Galet garde les tags dans son propre index.

---

## Tutoriel : installer Galet sur Linux

Ce tutoriel couvre **Zorin OS 17/18, Ubuntu 24.04 et plus récents, Linux Mint 22,
Pop!_OS 24** et les autres distributions basées sur Debian ou Ubuntu.

### Le plus simple : depuis la Logithèque

Ouvrez [galet.flatpakref](https://floderail.github.io/galet/galet.flatpakref) (ou le bouton
« Installer dans la Logithèque » du [site](https://floderail.github.io/galet/)) : la Logithèque
s'ouvre sur la fiche de Galet, cliquez sur « Installer ». Les mises à jour arrivent ensuite
automatiquement. En ligne de commande :

```sh
flatpak install --user --from https://floderail.github.io/galet/galet.flatpakref
```

Les étapes ci-dessous installent Galet depuis le code source.

### Étape 1 — Installer les dépendances

Ouvrez un terminal (`Ctrl+Alt+T`) et tapez :

```sh
sudo apt update
sudo apt install git python3-gi python3-gi-cairo gir1.2-gtk-4.0 gir1.2-adw-1 gnome-sushi gir1.2-vte-3.91 gnupg
```

> Sur Zorin OS et Ubuntu récents, la plupart sont déjà installées : la commande ne fera que
> vérifier. `gnome-sushi` sert au Coup d'œil (touche `Espace`).
>
> **KDE Plasma** : Galet fonctionne aussi sous Plasma — il suit automatiquement le thème
> clair/sombre, la couleur d'accent et les icônes du système. Le Coup d'œil (`Espace`)
> fonctionne avec `sushi` ; « Envoyer au téléphone » utilise KDE Connect (`kdeconnect-cli`) ;
> le terminal par défaut est lu dans `kdeglobals` (Konsole…). Les mots de passe restent
> dans KWallet.

<details>
<summary>Fedora, Arch, openSUSE…</summary>

- **Fedora** : `sudo dnf install git python3-gobject python3-cairo gtk4 libadwaita sushi`
- **Arch / Manjaro** : `sudo pacman -S git python-gobject python-cairo gtk4 libadwaita sushi`
- **openSUSE** : `sudo zypper install git python3-gobject python3-gobject-cairo typelib-1_0-Gtk-4_0 typelib-1_0-Adw-1 sushi`

Il faut **GTK 4.12 ou plus** et **libadwaita 1.5 ou plus**.
</details>

### Étape 2 — Télécharger Galet

```sh
cd ~
git clone https://github.com/FloDerail/galet.git
cd galet
```

### Étape 3 — L'essayer sans rien installer

```sh
./bin/galet
```

La fenêtre s'ouvre. Rien n'est modifié sur votre système : vous pouvez juste fermer et
supprimer le dossier si Galet ne vous plaît pas.

### Étape 4 — L'installer

```sh
./install.sh
```

Galet apparaît alors dans le **menu des applications** (touche Super, tapez « Galet »).
Vous pouvez l'épingler dans la barre des tâches avec un clic droit → « Épingler ».
L'installation se fait **uniquement pour votre utilisateur**, sans `sudo`.

### Étape 5 (facultatif) — En faire l'explorateur par défaut

```sh
./install.sh --default
```

Les dossiers ouverts depuis le bureau, une clé USB ou le navigateur s'ouvriront dans Galet, ainsi que
« Afficher dans le dossier » / « Reveal in File Explorer » dans VS Code, les navigateurs et les
gestionnaires de téléchargement (le fichier est sélectionné).

**Pour revenir à l'explorateur d'origine** :

```sh
xdg-mime default org.gnome.Nautilus.desktop inode/directory
rm ~/.local/share/dbus-1/services/org.freedesktop.FileManager1.service
```

### Variante : installer le fichier Flatpak

Téléchargez `galet.flatpak` depuis la [dernière version](https://github.com/FloDerail/galet/releases/latest),
puis double-cliquez dessus (la Logithèque s'ouvre) ou tapez :

```sh
flatpak install --user galet.flatpak
```

L'environnement GNOME nécessaire est téléchargé automatiquement depuis Flathub.

### Variante : construire le Flatpak soi-même

```sh
flatpak install --user flathub org.flatpak.Builder org.gnome.Sdk//51
flatpak run org.flatpak.Builder --user --install --force-clean build-dir flatpak/io.github.FloDerail.Galet.yml
flatpak run io.github.FloDerail.Galet
```

### Activer l'IA (facultatif)

Réglages (`Ctrl+,`) → **IA** → « Activer les fonctions d'IA », puis choisissez un **fournisseur** :

| Fournisseur | Ce qu'il faut | Confidentialité |
|---|---|---|
| **Ollama** (par défaut) | `curl -fsSL https://ollama.com/install.sh \| sh` puis `ollama pull llama3.2` | 100 % local |
| **Claude Code** | Claude Code installé et connecté (`claude`) | Envoi à Anthropic |
| **Gemini CLI** | `npm install -g @google/gemini-cli` | Envoi à Google |
| **Claude (API)** | Une clé d'API + `pip install --user anthropic` | Envoi à Anthropic |
| **Mistral / Gemini / ChatGPT (API)** | Une clé d'API (lien « Obtenir une clé » dans les Réglages) | Envoi au service |

Avec un service en ligne, Galet demande une confirmation, et n'envoie des noms de fichiers et de
courts extraits **que** quand vous utilisez une fonction d'IA. Un bouton ✨ apparaît dans la
recherche, et « Suggérer des tags (IA) » dans le clic droit.

![Réglages → IA avec Claude Code](screenshots/reglages-ia-claude.png)

### Mettre à jour

```sh
cd ~/galet
git pull
./install.sh
```

Puis fermez Galet (`Ctrl+Q`) et relancez-le.

### Désinstaller

```sh
cd ~/galet
./install.sh --remove
```

Vos tags et réglages sont conservés dans `~/.config/galet`. Supprimez ce dossier pour tout
effacer.

---

## En cas de problème

| Problème | Solution |
|---|---|
| `ValueError: Namespace Adw not available` | Installez `gir1.2-adw-1` (étape 1). Votre distribution doit fournir libadwaita 1.5 ou plus. |
| La touche `Espace` n'affiche rien | Installez `gnome-sushi`. |
| Galet n'apparaît pas dans le menu | Déconnectez-vous puis reconnectez-vous, ou lancez `update-desktop-database ~/.local/share/applications`. |
| Un bug ? | Joignez le fichier `~/.cache/galet/galet.log` à votre signalement sur la page *Issues* du projet GitHub. |

## L'auteur

Galet est conçu et développé par **Florian Dérail**.
🌐 Site : [florianderail.fr](https://florianderail.fr) · 💻 GitHub : [@FloDerail](https://github.com/FloDerail)

Galet est un **logiciel libre et open source** (licence GPL-3.0) : vous pouvez l'utiliser,
l'étudier, le modifier et le partager librement.

## Contribuer

Galet est un projet ouvert : traductions, idées, corrections et code sont les bienvenus.
Voir [CONTRIBUTING.md](../CONTRIBUTING.md).
