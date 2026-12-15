# Hà Nội: English for the text that is new in this ville (places, "coming soon" cards, interface).
EXTRA5 = {
 # places
 'Projets à venir': 'Coming soon',
 'Ce lieu attend ses prochains projets.': 'This place is waiting for its next projects.',
 '(Nhà Hát Lớn, l’opéra jaune)': '(Nhà Hát Lớn, the yellow opera house)',
 '(Chùa Một Cột, la pagode au pilier unique)': '(Chùa Một Cột, the one-pillar pagoda)',
 '(Văn Miếu, le temple de la littérature)': '(Văn Miếu, the Temple of Literature)',
 '(Bảo tàng Lịch sử, le musée d’histoire)': '(Bảo tàng Lịch sử, the history museum)',
 '(une maison-tube du vieux quartier)': '(a tube house in the old quarter)',
 '(Bưu điện, au bord du lac)': '(Bưu điện, by the lake)',
 # "coming soon" cards
 'À venir': 'Coming soon', 'BIENTÔT': 'SOON', 'projet à venir': 'project coming soon', 'Projet à venir': 'Project coming soon',
 'Bientôt': 'Soon',
 'Ce lieu attend son prochain projet. Revenez bientôt !': 'This place is waiting for its next project. Come back soon!',
 'Ici, bientôt : un nouveau projet.': 'Coming here soon: a new project.',
 # interface
 '← Retour à Hà Nội': '← Back to Hà Nội',
 'Cliquez sur un lieu pour voir ses projets': 'Click a place to see its projects',
 'Chaque lieu de Hà Nội abrite une partie de mon travail. Choisissez-en un sur le plan ou ci-dessous.': 'Each place in Hà Nội holds part of my work. Pick one on the map or below.',
 'Retour à la liste des lieux': 'Back to the list of places',
 'Entrer ▸': 'Enter ▸',
 '★ Qui suis-je ?': '★ Who am I?',
 'Plan de Hà Nội avec les lieux de la galerie': 'Map of Hà Nội with the gallery places',
 'Hà Nội en 3D : faites glisser pour tourner, molette ou pincement pour zoomer, cliquez sur un lieu': 'Hà Nội in 3D: drag to turn, scroll or pinch to zoom, click a place',
 # mosaic hunt
 "Hà Nội ⇄ Paris : entre l'Asie et l'Europe, entre stratégie et image.": 'Hà Nội ⇄ Paris: between Asia and Europe, between strategy and image.',
 'La Gare attend son prochain départ : un nouveau projet arrive.': 'The Station is waiting for its next departure: a new project is on its way.',
 'Le Musée prépare sa prochaine exposition.': 'The Museum is preparing its next exhibition.',
 'Autour de la pagode, de nouvelles images arrivent bientôt.': 'Around the pagoda, new pictures are coming soon.',
 'Une idée, un projet ? Écrivez-moi !': 'An idea, a project? Write to me!',
 "L'Opéra répète : un premier projet entre bientôt en scène.": 'The Opera is rehearsing: a first project goes on stage soon.',
 "Au Temple de la littérature, un nouveau projet s'écrit.": 'At the Temple of Literature, a new project is being written.',
 'Un cà phê sữa đá, et on parle de votre projet ?': 'A cà phê sữa đá, and we talk about your project?',
}

# replacements in the source before the page is assembled (canvas text, metadata, links)
SRC5 = [
 ("L2(scene,'Projets à venir · L’Opéra'", "L2(scene,'Coming soon · L’Opéra'"),
 ("L2(scene,'Projets à venir · La Gare'", "L2(scene,'Coming soon · La Gare'"),
 ("L2(scene,\"Projets à venir · La Pagode\"", "L2(scene,\"Coming soon · La Pagode\""),
 ("L2(scene,'Projets à venir · Le Temple'", "L2(scene,'Coming soon · Le Temple'"),
 ("L2(scene,'Projets à venir · Le Musée'", "L2(scene,'Coming soon · Le Musée'"),
 ('content="Phuong Ngo · Hà Nội, un portfolio en forme de ville"', 'content="Phuong Ngo · Hà Nội, a portfolio shaped like a city"'),
 ('content="Galerie Phuong Ngo : un portfolio en forme de Hà Nội, avec sept lieux à visiter."', 'content="Phuong Ngo\'s gallery: a portfolio shaped like Hà Nội, with seven places to visit."'),
 ("[['palais','Bientôt','L’Opéra'],['petit','Bientôt','Le Musée'],['atelier','Bientôt','Le Temple']]",
  "[['palais','Soon','L’Opéra'],['petit','Soon','Le Musée'],['atelier','Soon','Le Temple']]"),
 ('f:"Hà Nội ⇄ Paris : entre l\'Asie et l\'Europe, entre stratégie et image."', 'f:"Hà Nội ⇄ Paris: between Asia and Europe, between strategy and image."'),
 ('f:"La Gare attend son prochain départ : un nouveau projet arrive."', 'f:"The Station is waiting for its next departure: a new project is on its way."'),
 ('f:"Le Musée prépare sa prochaine exposition."', 'f:"The Museum is preparing its next exhibition."'),
 ('f:"Autour de la pagode, de nouvelles images arrivent bientôt."', 'f:"Around the pagoda, new pictures are coming soon."'),
 ('f:"Une idée, un projet ? Écrivez-moi !"', 'f:"An idea, a project? Write to me!"'),
 ('f:"L\'Opéra répète : un premier projet entre bientôt en scène."', 'f:"The Opera is rehearsing: a first project goes on stage soon."'),
 ('f:"Au Temple de la littérature, un nouveau projet s\'écrit."', 'f:"At the Temple of Literature, a new project is being written."'),
 ('f:"Un cà phê sữa đá, et on parle de votre projet ?"', 'f:"A cà phê sữa đá, and we talk about your project?"'),
 ('<i>· SIRH &amp; communication interne</i></span><a class="w1" href="#about">★ Qui suis-je ?</a><button class="w2" type="button">Explorer la ville</button>', '<i>· HRIS &amp; internal communication</i></span><a class="w1" href="#about">★ Who am I?</a><button class="w2" type="button">Explore the city</button>'),
]
