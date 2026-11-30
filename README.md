# Récif

La page Communauté de L'Atoll du Crabe : tous les liens (vidéos, lives, soutien, boutique) sur une seule page statique, publiée par GitHub Pages.

**Statut :** décision de Mathieu du 30/11/2026 : héberger cette page sur GitHub Pages « pour le moment », plutôt que sur le site d'ATOLL LABS auto-hébergé ([lagon#181](https://github.com/atoll-labs-io/lagon/issues/181)), pour ne rien ouvrir de plus chez lui.

- `index.html` : la page, sans script, sans cookie ni mesure d'audience, sans ressource externe (police et image servies depuis le dépôt, politique CSP stricte).
- `assets/sable.png` : texture de sable qui se répète, plus marquée en descendant.
- `assets/entete.jpg` : l'en-tête « Bienvenue au récif », fabriqué par `outils/entete.py` (`uv run --with pillow --with numpy --with scipy python outils/entete.py`) dans le style des vignettes de la chaîne : algues, rochers et coraux en tube découpés dans `outils/fond-canva-2d.jpg`, les autres coraux dessinés, peu de détails pour garder le titre lisible.
- `assets/Anton-Regular.ttf` : police Anton, licence SIL Open Font License 1.1.

Pour ajouter un lien (Twitch, Kick quand les chaînes existent), modifier `index.html` : un `<span class="lien">` devient un `<a class="lien" rel="me noopener" href="…">`.

La liste de souhaits vit sur Ko-fi (décision du 30/11/2026) : un article par souhait dans la boutique, pour que chaque don soit fléché et suivi là-bas. La page ne fait qu'y renvoyer.
