# Hà Nội · Portfolio de Phuong Ngo

**SIRH et communication interne :** je conçois des outils RH que l'équipe adopte vraiment, et je raconte l'entreprise à ceux qui la font.

- **Hà Nội en 3D :** https://phuongminhngo.github.io/hn/
- **English version:** https://phuongminhngo.github.io/hn/en.html
- **La ville de Paris (portfolio principal) :** https://phuongminhngo.github.io/ville/
- **Mon CV en 1 page :** https://phuongminhngo.github.io/ville/essentiel.html
- **LinkedIn :** https://www.linkedin.com/in/phuongminhngo21/
- **Email :** phuongminhngo21@gmail.com

Un portfolio en forme de petit Hà Nội en 3D, construit sur le même modèle que la ville de Paris. Chaque lieu accueillera une partie de mon travail :

| Lieu | Monument | Contenu | Lien direct |
|---|---|---|---|
| L'Opéra | Nhà Hát Lớn | Projets à venir | [#opera](https://phuongminhngo.github.io/hn/#opera) |
| La Gare | Ga Hà Nội | Projets à venir | [#gare](https://phuongminhngo.github.io/hn/#gare) |
| Le Temple | Văn Miếu | Projets à venir | [#temple](https://phuongminhngo.github.io/hn/#temple) |
| La Pagode | Chùa Một Cột | Projets à venir | [#pagode](https://phuongminhngo.github.io/hn/#pagode) |
| Le Musée | Bảo tàng Lịch sử | Projets à venir | [#musee](https://phuongminhngo.github.io/hn/#musee) |
| Chez Phuong | Phố cổ | À propos, boîte à outils | [#accueil](https://phuongminhngo.github.io/hn/#accueil) |
| La Poste | Bưu điện | Contact | [#contact](https://phuongminhngo.github.io/hn/#contact) |

Le plan suit Hà Nội : le fleuve Rouge (Sông Hồng) à l'est avec les ponts Long Biên, le lac de l'Ouest (Hồ Tây) et Trúc Bạch au nord-ouest avec la pagode Trấn Quốc, le lac Hoàn Kiếm au centre avec Tháp Rùa (cliquer dessus : elle scintille) et le pont Thê Húc, le vieux quartier au nord du lac, Nhà Thờ Lớn à l'ouest, Ba Đình et Cột cờ plus loin, Văn Miếu et la gare au sud-ouest, l'Opéra au sud-est. En hiver : fleurs de pêcher et marché du Têt.

Le site est une seule page HTML (Three.js), publiée avec GitHub Pages.

## Ajouter un projet

Les projets sont dans `index.html`, dans `const EX=[...]` (contenu des fiches) et `const MUS={...}` (quel lieu montre quels projets, champ `ids`). Chaque lieu a pour l'instant une fiche « Projet à venir » (`soon_palais`, `soon_gare`...) à remplacer. Puis régénérer la version anglaise : `cd _i18n && python3 make_en.py` (les nouveaux textes vont dans `t5.py`).

## Publication et droits

Le site publié est généré par `_build/build.mjs` (JavaScript obscurci et verrouillé sur `phuongminhngo.github.io`, HTML minifié), puis déployé par GitHub Actions (`.github/workflows/pages.yml`). Le code lisible reste dans ce dépôt.

Pour tester en local : `cd _build && npm install && node build.mjs --no-lock`, puis ouvrir `_site/`.

© 2026 Phuong Ngo. Tous droits réservés : voir [LICENSE](LICENSE). Aucune réutilisation sans autorisation écrite.
