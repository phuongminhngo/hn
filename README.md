# Hà Nội · modèle de portfolio en 3D

Un portfolio en forme de petit Hà Nội en 3D (Three.js, une seule page HTML), publié avec GitHub Pages. C'est un modèle : le nom, la photo, la présentation, les compétences, les contacts et les projets sont à remplir.

- **Le site :** `index.html` (français) et `en.html` (anglais, généré)
- **La carte :** le fleuve Rouge à l'est avec les ponts Long Biên, le lac de l'Ouest et Trúc Bạch au nord-ouest avec la pagode Trấn Quốc, le lac Hoàn Kiếm au centre avec Tháp Rùa et le pont Thê Húc, le vieux quartier, Nhà Thờ Lớn, Ba Đình et Cột cờ, Văn Miếu, la gare et l'Opéra. En hiver : fleurs de pêcher et marché du Têt.

| Lieu | Monument | Contenu |
|---|---|---|
| Chez moi | Phố cổ | À propos, boîte à outils |
| La Poste | Bưu điện | Contact |
| L'Opéra | Nhà Hát Lớn | Projets à venir |
| La Gare | Ga Hà Nội | Projets à venir |
| Le Temple | Văn Miếu | Projets à venir |
| La Pagode | Chùa Một Cột | Projets à venir |
| Le Musée | Bảo tàng Lịch sử | Projets à venir |

## À remplir

Dans `index.html` :
- `const EX=[...]` : les fiches. `about` (présentation, parcours, photo), `toolbox` (compétences), `shop` (lien de rendez-vous, LinkedIn, email), et une fiche « Projet à venir » par lieu (`soon_palais`, `soon_gare`...) à remplacer par vos projets.
- `const MUS={...}` : quel lieu montre quels projets (champ `ids`).
- L'en-tête (« Votre nom », la photo) et la bande d'accueil (« votre métier »).
- `portfolio/photo.svg` : remplacer par votre photo.

Puis régénérer la version anglaise : `cd _i18n && python3 make_en.py` (les nouveaux textes vont dans `t5.py`).

## Publication

Le site publié est généré par `_build/build.mjs` (JavaScript obscurci et verrouillé sur le domaine, HTML minifié), puis déployé par GitHub Actions (`.github/workflows/pages.yml`).

Pour tester en local : `cd _build && npm install && node build.mjs --no-lock`, puis ouvrir `_site/`.
