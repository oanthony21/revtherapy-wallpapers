# Rev.Therapy Wallpapers — walls.revtherapy.co

Petit site statique : une page par wallpaper, qui ranke sur Google + sert d'atterrissage propre pour les pins Pinterest. Même logique que ton Car Vault.

## Déployer (une seule fois) — comme t'as fait pour cars.revtherapy.co

1. Crée un nouveau repo GitHub : **`revtherapy-wallpapers`**.
2. Upload **tout le contenu de ce dossier** dedans (index.html, les dossiers des wallpapers, /img, sitemap.xml, robots.txt, 404.html, CNAME, build.py, /data).
3. Repo → **Settings → Pages** → Source : **Deploy from a branch** → `main` / `/root` → Save.
   (Pas besoin de GitHub Actions : les pages sont déjà générées, Pages sert les fichiers tels quels.)
4. Le fichier **CNAME** (déjà inclus) dit à Pages que le domaine est `walls.revtherapy.co`.
5. DNS : ajoute un enregistrement **CNAME** `walls` → `oanthony21.github.io` (même manip que pour `cars`).
6. Attends le certificat HTTPS de GitHub (quelques minutes à ~1h).

## URLs une fois en ligne
- https://walls.revtherapy.co/  (galerie)
- https://walls.revtherapy.co/ferrari-rain-wallpaper/
- https://walls.revtherapy.co/red-bmw-z4-wallpaper/
- https://walls.revtherapy.co/turbo-boost-wallpaper/
- https://walls.revtherapy.co/drag-launch-lights-wallpaper/

## Ajouter un wallpaper plus tard
1. Mets l'image optimisée dans `/img`.
2. Ajoute une entrée dans `data/wallpapers.json` (slug, titre, h1, img, subject, mood, credit, keywords, description).
3. Envoie-moi le wallpaper → je relance `build.py` et je te renvoie les fichiers à ré-uploader.
   (Ou toi-même : `python3 build.py` régénère tout.)

## À relier ensuite (quand c'est en ligne)
- Ajouter un lien "Wallpapers" dans le nav de home.js, pointant vers https://walls.revtherapy.co
- Mettre à jour les pins Pinterest pour pointer vers la page de chaque wallpaper (voir le chat).
