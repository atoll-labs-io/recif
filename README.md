# Récif

La page Communauté de L'Atoll du Crabe : tous les liens (vidéos, lives, soutien, boutique) sur une seule page statique, publiée par GitHub Pages.

**Statut :** décision de Mathieu du 30/11/2026 : héberger cette page sur GitHub Pages « pour le moment », plutôt que sur le site d'ATOLL LABS auto-hébergé ([lagon#181](https://github.com/atoll-labs-io/lagon/issues/181)), pour ne rien ouvrir de plus chez lui.

- `modele.html` : la page à remplir ; `construire.py` écrit `index.html` à partir de ce modèle et de `souhaits.json` (`python3 construire.py`, sans dépendance). Ne jamais modifier `index.html` à la main.
- `souhaits.json` : la liste de souhaits, avec l'objectif (`null` tant que l'achat n'est pas présenté en vidéo : la page affiche « En cours de réflexion » sans jauge) et le montant **réellement reçu** pour chaque élément, et la date de mise à jour (`maj`).
- `index.html` : la page générée, sans script, sans cookie ni mesure d'audience, sans ressource externe (police et image servies depuis le dépôt, politique CSP stricte).
- `assets/sable.png` : texture de sable qui se répète, plus marquée en descendant.
- `assets/banniere.jpg` : recadrage en pleine résolution (2560 px) de la bannière YouTube ([atollducrabe, `outils/vignettes/banniere.py`](https://github.com/atoll-labs-io/atollducrabe)).
- `assets/Anton-Regular.ttf` : police Anton, licence SIL Open Font License 1.1.

Pour ajouter un lien (Twitch, Kick quand les chaînes existent), modifier `modele.html` puis relancer `construire.py` : un `<span class="lien">` devient un `<a class="lien" rel="me noopener" href="…">`.
