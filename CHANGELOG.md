# Nouveautés / Changelog

Galet — logiciel libre et open source de [Florian Dérail](https://florianderail.fr).

## 0.15.1 — Lisibilité, choix des boutons de fenêtre et correctifs

- 🪟 **Choix des boutons de fenêtre pour tous les thèmes** : dans Réglages → Apparence,
  choisissez le style (*Selon le thème*, *GNOME (ronds)*, *Windows (rectangles)*,
  *KDE Breeze*, *macOS / Apple (pastilles colorées)*, *Système*) et la position
  (*Selon le thème*, *À gauche*, *À droite*, *Système*) indépendamment du thème choisi.
- 🎨 **Contraste et thèmes système** : textes, cartes de thèmes, barre d'onglets des
  Réglages, barre de chemin, interrupteurs et boutons de fenêtre restent lisibles et
  cohérents même lorsqu'un thème GTK4 système (Zorin, WhiteSur, Breeze-GTK…) surcharge
  libadwaita.
- 🐛 **Correctifs** : icône symbolique embarquée pour la vue Galerie, icône monochrome
  pour l'onglet Aide, redessin en direct des aperçus de thèmes, suppression d'une section
  dupliquée dans le menu principal, thème/boutons appliqués à l'éditeur d'images et
  échappement Pango des noms de tags.

- 🪟 **Window buttons choice for all themes**: in Settings → Appearance, pick the style
  (*Follow theme*, *GNOME (round)*, *Windows (rectangles)*, *KDE Breeze*, *macOS / Apple
  (coloured dots)*, *System*) and side (*Follow theme*, *Left*, *Right*, *System*)
  regardless of the active theme.
- 🎨 **Contrast and system GTK4 themes**: Settings rows, theme cards, bottom tab bar,
  path bar, switches and window controls stay crisp and legible even when a desktop
  GTK4 theme (Zorin, WhiteSur, Breeze-GTK…) overrides libadwaita.
- 🐛 **Bug fixes**: bundled symbolic icon for Gallery view, monochrome icon for the Help
  tab, live redraw of theme previews, fixed duplicate section in the main menu, themed
  image editor window, and Pango markup escaping for tag names.

## 0.15.0 — Intégration KDE Plasma, six nouveaux thèmes et modèles de documents

- 🎨 **Six nouveaux thèmes** : KDE Breeze, Orchis, Catppuccin Mocha, Nord,
  Sweet Ambar Blue et WhiteSur, chacun en clair et sombre, dans Réglages → Apparence.
- 🪧 **Popup de changelog** : quand une nouvelle version est disponible (vérification
  automatique au démarrage ou « Vérifier les mises à jour… »), une fenêtre affiche
  les nouveautés de la release avec un bouton « Télécharger ».
- 📄 **Modèles de documents** : les fichiers déposés dans le dossier XDG Templates
  (`~/Templates`, `~/Modèles`…) apparaissent dans le menu contextuel d'un dossier :
  « Nouveau à partir d'un modèle » copie le modèle dans le dossier courant avec un
  nom unique, annulable (Ctrl+Z), comme dans le Finder.
- 🐧 **KDE Plasma** : Galet s'intègre maintenant à Plasma en plus de GNOME — schéma
  clair/sombre, couleur d'accent, thème d'icônes et dialogues de fichiers natifs via
  les portails du bureau, coins ajustés au style Breeze.
- 🖥️ **Terminal par défaut** : sous Plasma, le terminal lu dans `kdeglobals` (Konsole…)
  est utilisé pour « Ouvrir un terminal ici » ; `konsole` ajouté aux terminaux de repli.
- 📱 **KDE Connect** : « Envoyer au téléphone » fonctionne aussi via `kdeconnect-cli`.
- 🗂️ **Fichier .desktop** : catégorie `KDE` ajoutée ; manifeste Flatpak : accès D-Bus à
  `org.kde.kdeconnect`.

- 🎨 **Six new themes**: KDE Breeze, Orchis, Catppuccin Mocha, Nord, Sweet Ambar
  Blue and WhiteSur, each in light and dark, in Settings → Appearance.
- 🪧 **Changelog popup**: when a newer version is available (automatic startup check
  or "Check for Updates…"), a dialog shows the release notes with a "Download" button.
- 📄 **Document templates**: files dropped in the XDG Templates folder (`~/Templates`…)
  appear in a folder's context menu: “New from Template” copies the model into the
  current folder with a unique name, undoable (Ctrl+Z), like in Finder.
- 🐧 **KDE Plasma**: Galet now integrates with Plasma as well as GNOME — light/dark
  scheme, accent colour, icon theme and native file dialogs through the desktop
  portals, corners tuned to the Breeze style. Passwords and API keys keep using the
  freedesktop Secret Service, provided by KWallet on Plasma (texts updated).
- 🖥️ **Default terminal**: on Plasma, the terminal from `kdeglobals` (Konsole…) is
  used for "Open Terminal Here" and SSH sessions; `konsole` added to the fallback
  terminals shared by both code paths.
- 📱 **KDE Connect**: "Send to phone" now also works through `kdeconnect-cli`.
- 🗂️ **.desktop file**: `KDE` category added; Flatpak manifest: D-Bus access to
  `org.kde.kdeconnect`.

## 0.14.0 — International, responsive et sauvegarde complète

- 🌍 **Traduction anglaise** : `po/en.po` (722 chaînes) pour ouvrir Galet au public international.
- 🎨 **Nouveau logo** : galet avec dégradé riche, reflet, ombre portée et icône dossier Finder.
- 📱 **Responsive** : le panneau d'info latéral est masqué sous 640 px ; la barre de recherche
  passe à la ligne sur les fenêtres étroites.
- 💾 **Sauvegarde v2** : les disques montés/volumes externes et les serveurs récents sont
  maintenant inclus dans l'export (format v2).

- 🌍 English locale (en.po, 722 entries) for the international audience.
- 🎨 New logo: richer gradient stone with sheen, soft shadow and Finder-style folder.
- 📱 Responsive: info panel hidden under 640 px; search bar wraps on narrow windows.
- 💾 Backup v2: mounted drives/external volumes and recent servers now included in the export.

## 0.13.0 — Visionneuse et éditeur d'images intégrés

- 🔍 **Mises à jour** : menu « Vérifier les mises à jour… » interroge les releases GitHub du projet ;
  au démarrage, une vérification automatique (une fois par jour, désactivable dans les réglages) affiche
  une notification avec bouton « Télécharger » quand une nouvelle version existe. Dans le Flatpak, le
  téléchargement renvoie vers la page Flathub de Galet.
- 🇬🇧 Updates: "Check for Updates…" menu queries GitHub releases; a daily automatic check at startup
  notifies with a Download button when a newer version exists (Flatpak build points to Flathub).

- 🖼️ **Visionneuse d'images** : double-clic ou clic droit → « Éditer l'image… » sur une image ouvre
  une fenêtre dédiée : navigation ←/→ dans les images du dossier, zoom (boutons, Ctrl+roulette),
  ajustement à la fenêtre et plein écran (F11).
- ✂️ **Édition** : recadrage par sélection à la souris, rotation 90°, retournement horizontal/vertical,
  redimensionnement avec conservation des proportions, enregistrement (Ctrl+S) ou « Enregistrer une
  copie sous… » en PNG, JPEG ou WebP. Édition basée sur Pillow, embarqué dans le Flatpak ; les formats
  non éditables (HEIC…) restent ouverts en simple visionneuse.
- 🇬🇧 Built-in image viewer and editor: crop, rotate, flip, resize, save as PNG/JPEG/WebP.
- ⌨️ **Terminal** : quand VTE n'est pas installé hors Flatpak (paquet `gir1.2-vte-3.91` manquant),
  F4 / menu « Terminal » ouvre directement le **terminal système par défaut** (gnome-terminal,
  x-terminal-emulator…) dans le dossier courant, au lieu d'un panneau « indisponible ».
  « Ouvrir dans le terminal » respecte aussi désormais le terminal par défaut de GNOME.
- 🇬🇧 Terminal: without VTE outside the Flatpak, F4 / the Terminal menu opens the system's default
  terminal in the current folder; “Open in Terminal” honours GNOME's default terminal too.

## 0.12.0 — Aide intégrée, déploiement plus rapide

- ❓ **Réglages → Aide** (ou **F1**, ou menu → « Aide et raccourcis clavier ») : tous les raccourcis
  clavier (lus directement dans Galet, donc toujours exacts) et un guide thème par thème, y compris
  **Git et GitHub pour débuter**.
- 🚀 Déploiement Git : le premier déploiement ne parcourt plus que les dossiers contenant des fichiers
  suivis par Git (beaucoup plus rapide sur un serveur), affiche sa progression, et propose
  **« Le serveur est déjà à jour »** pour ne rien envoyer la première fois.
- ⟳ Synchroniser : la progression (dossiers comparés) est affichée pendant la comparaison.
- 🌐 Site web : guide pas à pas (serveurs, transferts, fusion, synchronisation, Git pour débuter).
- 🇬🇧 Built-in help page with all keyboard shortcuts and a guide; faster first Git deployment with
  progress and “The Server Is Already Up to Date”; sync progress.

## 0.11.0 — Déployer avec Git

- 🚀 **Déployer avec Git** : votre projet d'un côté du double panneau, le dossier du serveur de
  l'autre. Après un `git push`, Galet n'envoie que les fichiers modifiés par les **commits poussés**
  depuis le dernier déploiement, avec un aperçu des commits et des fichiers (supprimés dans Git :
  décochés par défaut).
- Le contenu envoyé est celui du commit poussé (`origin/main`) : ni modifications non commitées, ni
  commits non poussés, ni fichiers ignorés (`.env`, `node_modules`).
- Une **bannière** signale les nouveaux commits poussés ; le dernier commit déployé est retenu dans le
  coffre chiffré. Premier déploiement : comparaison des fichiers suivis par Git avec le serveur.
- 🇬🇧 Deploy with Git: send only the files changed by the pushed commits since the last deployment.

## 0.10.0 — Fusionner et synchroniser

- 🔀 **Fusionner** : en copiant un dossier qui existe déjà (par exemple `www` sur le serveur), la
  fenêtre de conflit propose « Fusionner » (choix par défaut) : seuls les fichiers nouveaux ou
  modifiés sont copiés, rien n'est supprimé.
- ⟳ **Synchroniser** (double panneau, bouton ⟳ ou clic droit) : comparaison des deux dossiers et
  **aperçu** avant l'envoi — modifiés, nouveaux, identiques ignorés, plus récents à destination
  (décochés). `.git`, `node_modules` et fichiers temporaires ignorés ; sens inversable ; suppression
  à destination en option, désactivée par défaut et confirmée.
- 🇬🇧 Merge existing folders (only new and modified files) and a Synchronise window with preview in
  the dual pane.

## 0.9.2 — Miniatures des photos dans la version Flatpak

- 🖼️ Les **miniatures des photos JPEG** s'affichent de nouveau dans la version Flatpak / Logithèque :
  Galet lançait sur le système un générateur de miniatures qui n'existe que dans le Flatpak. Chaque
  générateur est maintenant lancé là où il est installé, avec repli sur celui du système.
- 🌐 Site web : nouvelle image d'accueil (dossiers colorés, tags, photos, serveurs, terminal intégré).
- 🇬🇧 JPEG thumbnails fixed in the Flatpak build; new home page picture on the website.

## 0.9.1 — Terminal au clavier AZERTY, nouvelles captures

- ⌨️ Le terminal intégré s'ouvre aussi avec **Ctrl+²** (la touche sous Échap des claviers AZERTY),
  en plus de F4 et Ctrl+`.
- 📸 Fiche de présentation, README et site web : nouvelles captures (gestionnaire de serveurs, fiche
  serveur, connexion, coffre verrouillé, sécurité, terminal intégré, double panneau) et explications.
- 🇬🇧 Ctrl+² opens the terminal on AZERTY keyboards; new screenshots and docs.

## 0.9.0 — Coffre chiffré, terminal intégré et double panneau

- 🔐 **Liste des serveurs chiffrée** (AES-256 avec GnuPG) : hôtes, identifiants, ports et dossiers ne
  sont plus lisibles dans le fichier de réglages ; la clé est gardée dans le trousseau GNOME. Vos
  serveurs existants sont chiffrés automatiquement au premier lancement.
- 🗝️ **Mot de passe maître** facultatif (Réglages → Serveurs → Sécurité) : la liste des serveurs reste
  verrouillée comme un coffre jusqu'à ce que vous le saisissiez, une fois par session.
- 💾 **Sauvegardes chiffrées** par mot de passe (activé par défaut) ; les serveurs sont inclus dans la
  sauvegarde, sans leurs mots de passe.
- 💻 **Terminal intégré** (Ctrl+` ou F4) : un panneau terminal sous les fichiers, avec des onglets,
  ouvert dans le dossier courant — ou directement en SSH quand vous êtes sur un serveur SFTP. Pendant
  que vous tapez, les raccourcis Ctrl+lettre vont au terminal (Ctrl+R, Ctrl+L, Ctrl+C…).
- ↔️ **Double panneau** (F3) : votre ordinateur d'un côté, le serveur de l'autre ; glisser-déposer ou
  « Copier / Déplacer de l'autre côté ». Bouton « Transférer » dans le gestionnaire de serveurs.
- 🇬🇧 Encrypted server list with optional master password, encrypted backups, built-in terminal panel
  (local or SSH) and dual pane for transfers.

## 0.8.0 — Gestionnaire de serveurs

- 🌐 **Ctrl+K** ouvre un vrai **gestionnaire de serveurs** : chaque serveur a sa fiche (nom, protocole
  SFTP/SMB/WebDAV/FTP/NFS/AFP, hôte, port, dossier ou partage, identifiant, domaine Windows) et se
  connecte en un clic. Recherche, connexion rapide par adresse, serveurs récents, dupliquer, copier
  l'adresse.
- 🔑 **Identifiant et mot de passe** : saisis dans la fiche, le mot de passe est gardé dans le
  trousseau GNOME (jamais dans un fichier ni dans les sauvegardes). Quand un serveur en demande un,
  Galet affiche sa propre fenêtre de connexion, pré-remplie, avec « Retenir le mot de passe » et
  « Se connecter en invité ».
- ⚠️ Si la connexion échoue, un message clair l'explique (avec un bouton pour corriger le serveur).
- 💻 **Terminal SSH** en un clic pour les serveurs SFTP (gestionnaire et clic droit dans la barre
  latérale), qui propose aussi « Modifier le serveur… ».
- 🇬🇧 Server manager with server cards (protocol, host, port, user, password in the GNOME keyring),
  Galet's own login window, clear connection errors and one-click SSH terminal.

## 0.7.1 — Raccourcis clavier et recherche

- ⌨️ **Ctrl+A, Ctrl+C, Ctrl+X, Ctrl+V, Suppr, F2, Espace** fonctionnent partout dans la fenêtre, même
  quand on vient de cliquer dans la barre latérale (et restent inactifs pendant la saisie d'un texte).
- ☑️ **Ctrl+A en vue Colonnes** sélectionne tous les éléments de la colonne ; la vue Colonnes accepte
  maintenant la sélection multiple (Ctrl/Maj + clic), avec un aperçu « N éléments ».
- 🔎 La grande fenêtre de recherche se ferme avec **Échap** ou le nouveau bouton **✕**.
- 📁 Après « Nouveau dossier », le champ de renommage apparaît de façon fiable.
- 🇬🇧 Keyboard shortcuts work window-wide; Ctrl+A and multi-selection in Columns view; the search
  window closes with Esc or its close button; reliable in-place rename of new folders.

## 0.7.0 — Sauvegarde de la configuration

- 💾 **Réglages → Avancé → Sauvegarde** : exportez dans un seul fichier vos réglages, vos tags, les
  tags de vos fichiers et dossiers, les couleurs des dossiers, les favoris de la barre latérale et les
  descriptions de photos de l'IA, puis réimportez-les plus tard ou sur un autre ordinateur (les chemins
  sont adaptés automatiquement). Les clés d'API ne sont jamais incluses.
- 🇬🇧 Backup and restore of settings, tags, file tags, folder colours, favourites and photo
  descriptions in one JSON file (Settings → Advanced).

## 0.6.3 — Clic droit vraiment corrigé (version Flatpak)

- 🖱️ Le clic droit sur un fichier ou un dossier ouvre de nouveau le menu complet (couleur du
  dossier, tags, actions rapides…) dans la version Flatpak / Logithèque. Avec la version récente de
  Python qu'elle utilise, Galet perdait la trace de la ligne cliquée et croyait cliquer dans le vide.
- 🖐️ Même correction pour le glisser-déposer depuis la version Flatpak.
- 🇬🇧 Right-click and drag and drop fixed in the Flatpak build (newer PyGObject freed list item wrappers).

## 0.6.2 — Clic droit corrigé

- 🖱️ Le **clic droit** sur les fichiers et dossiers fonctionne à nouveau avec les versions récentes de
  GTK (version Flatpak / Logithèque) : couleur du dossier, tags, actions rapides…
- ⌨️ **Maj+F10** et la touche **Menu** ouvrent aussi le menu contextuel.
- 🇬🇧 Right-click menu fixed with recent GTK (Flatpak); Shift+F10 and the Menu key open it too.

## 0.6.1 — Galet s'ouvre aussi depuis VS Code et les navigateurs

- 📂 « Afficher dans le dossier » / « Reveal in File Explorer » (VS Code, navigateurs, gestionnaires de
  téléchargement…) ouvre maintenant **Galet** au lieu de l'ancien explorateur, avec le fichier
  sélectionné. Galet fournit le service système `org.freedesktop.FileManager1` (installé par
  `./install.sh --default`).
- 📄 `galet fichier.txt` ouvre le dossier et sélectionne le fichier.
- 🇬🇧 Galet now provides the org.freedesktop.FileManager1 D-Bus service, so "Show in folder" from
  VS Code, browsers and other apps opens Galet with the file selected.

## 0.6.0 — Grande barre de recherche et IA qui comprend vos fichiers

- 🔍 **Grande barre de recherche façon Spotlight** (`Ctrl+F` ou 🔍) avec un choix **Simple / IA**,
  résultats immédiats avec miniatures et dossier, Entrée pour ouvrir, Ctrl+Entrée pour afficher dans
  le dossier, « Tout afficher dans Galet ». Réglages → Général : grande barre ou barre classique, et
  mode par défaut (Simple ou IA).
- 🖼️ **Analyser les photos (IA)** (clic droit) : l'IA décrit ce que montrent vos photos (plage,
  montagne, chien…) et la recherche les trouve même si elles s'appellent `IMG_2034.jpg`. Les
  descriptions restent sur votre ordinateur ; seules des copies réduites (512 px) sont envoyées si vous
  utilisez un service en ligne.
- 💻 Recherche **par le sens** dans le code et les documents : « un morceau de code qui lit du JSON »,
  « lecture de Jésus »… Nouveau type **Code**.
- 🇬🇧 Spotlight-style search window (Simple / AI), AI photo analysis for search, meaning-based search
  in code and documents.

## 0.5.2 — Recherche IA qui trouve vraiment

- 🔎 L'IA propose des **mots-clés alternatifs** (synonymes, français/anglais, noms de dossiers :
  « plage » → beach, mer, vacances…) et la recherche regarde aussi **le nom des dossiers** :
  `Vacances/Plage 2024/IMG_0001.jpg` est trouvé.
- 🌐 « Partout » inclut maintenant les **disques réseau (kDrive…) et les disques USB**.
- ⚡ Les résultats s'affichent au fur et à mesure, même quand un disque réseau est lent.
- 💬 Message plus clair quand rien n'est trouvé (Galet ne voit pas le contenu des photos).
- 🇬🇧 AI keywords + folder-name matching, network drives in "Everywhere", progressive results.

## 0.5.1 — Mode IA plus clair, installation depuis la Logithèque

- 🌐 Site web : https://floderail.github.io/galet/
- 📦 Fichier `galet.flatpak` installable par double-clic (dans les versions GitHub).
- 🛍️ Dépôt Flatpak officiel et signé : bouton « Installer dans la Logithèque » sur le site,
  mises à jour automatiques. / Signed Flatpak repository on GitHub Pages, one-click install.
- ✨ **Mode IA** plus clair : activez ✨, écrivez votre phrase, appuyez sur Entrée. Une animation montre
  que l'IA réfléchit, puis une notification indique ce qu'elle a compris. Plus de filtrage pendant la
  frappe. / Clearer AI mode: type a sentence, press Enter; spinner and "AI understood: …" summary.

## 0.5.0 — Choix du fournisseur d'IA

### 🇫🇷 Nouveautés
- 🤖 L'IA peut maintenant utiliser, au choix : **Ollama** (local, par défaut), **Claude**, **Mistral**,
  **Gemini**, **ChatGPT** par clé d'API, ou **Claude Code** / **Gemini CLI** en ligne de commande
  (votre abonnement, sans clé).
- 🔐 Les clés d'API sont rangées dans le **trousseau GNOME**, jamais dans un fichier.
- 🛡️ Avant d'activer un service en ligne, Galet explique ce qui est envoyé et demande votre accord.

### 🇬🇧 What's new
- AI provider choice: Ollama (local, default), Claude, Mistral, Gemini, ChatGPT (API keys in the GNOME
  keyring) or the Claude Code / Gemini CLI tools; privacy confirmation before any online provider.

## 0.4.0 — Recherche dans le contenu, IA locale, Flatpak

### 🇫🇷 Nouveautés
- 🔍 **Recherche dans le contenu** des documents : textes, PDF, LibreOffice, Word/Excel/PowerPoint
  (bouton « document » dans la barre de recherche).
- 🗂️ **Regroupement aussi en vue Icônes** (par type, date ou tag), via le bouton Trier / Grouper.
- 📁 **Dossiers configurables** (Réglages → Dossiers) : couleur du tag appliquée au dossier, couleur
  par défaut de tous les dossiers, palette de couleurs personnalisable.
- 🤖 **IA locale facultative** avec Ollama : recherche en langage naturel et suggestions de tags.
  Désactivée par défaut, rien ne quitte votre ordinateur.
- 🌍 **4 nouvelles langues** : espagnol, allemand, italien, portugais.
- 📦 **Flatpak** : manifeste et fiche AppStream validée, prêts pour Flathub.
- 🐛 Corrigé : la barre du haut pouvait devenir transparente/blanche avec le thème Système ;
  la barre de recherche débordait sur les fenêtres moyennes.

### 🇬🇧 What's new
- Search inside documents, grouping in icon view, configurable folder colours, optional local AI
  (Ollama), Spanish/German/Italian/Portuguese translations, Flatpak packaging, bug fixes.

## 0.3.0 — Logo

- 🇫🇷 Nouveau **logo**, doux et épuré : un galet lavande-bleu avec le contour d'un dossier.
  L'icône apparaît dans le menu des applications, la barre des tâches et « À propos ».
- 🇫🇷 Fenêtre « À propos » : auteur, site [florianderail.fr](https://florianderail.fr), lien vers le code source.
- 🇬🇧 New **logo** and app icon; About window shows the author, website and source code link.

## 0.2.0 — Thèmes et touches Finder

### 🇫🇷 Nouveautés

**Thèmes** (Réglages → Apparence)
- 4 thèmes : **Système** (couleurs de Zorin/GNOME), **macOS** (pastilles rouge-orange-vert à gauche,
  couleurs et police façon Finder), **Windows 11** (boutons rectangulaires, couleurs de l'Explorateur)
  et **Personnalisé** (couleur d'accentuation, position et style des boutons, coins arrondis, police,
  barre latérale teintée).
- Mode **clair, sombre ou automatique** pour chaque thème.

**Fonctions du Finder**
- **Dossiers colorés** : clic droit → « Couleur du dossier » (9 couleurs).
- Bouton **Trier / Grouper** : tri par nom, type, date, taille ou tags.
- Chaque dossier **retient sa présentation** (icônes, liste, colonnes, galerie).
- **Favoris** : « Ajouter à la barre latérale » (clic droit ou glisser sur « Favoris ») et « Retirer ».
- Menu **Aller** et raccourcis (`Ctrl+Maj+H` dossier personnel, `Ctrl+Maj+D` Bureau, `Ctrl+Maj+O` Documents,
  `Ctrl+Alt+L` Téléchargements, `Ctrl+Maj+F` Récents).
- **Fusionner toutes les fenêtres** en onglets ; **glisser un onglet** hors de la fenêtre pour l'ouvrir à part.

### 🇬🇧 What's new

- **Themes**: System, macOS, Windows 11 and Custom, each in light, dark or automatic mode.
- **Coloured folders**, **Sort By** menu, per-folder view memory, add/remove sidebar favourites,
  **Go** menu and shortcuts, **Merge All Windows**, drag tabs out into new windows.

## 0.1.0 — Première version / First release

- Tags de couleur façon Finder, vues Icônes / Liste / Colonnes / Galerie, onglets.
- Coup d'œil, panneau d'aperçu, Lire les informations, miniatures.
- Annuler, renommer sur place, sélection en tapant, dupliquer, conflits de copie, progression.
- Glisser-déposer, dossiers qui s'ouvrent au survol, corbeille (remettre en place, vider).
- Actions rapides : pivoter, convertir, réduire, PDF, ZIP, extraire.
- Recherche dans les sous-dossiers avec filtres et dossiers intelligents.
- Serveurs réseau (SMB, SFTP, FTP, WebDAV), envoi vers le téléphone, réglages, traduction française.
