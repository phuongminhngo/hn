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

# blank template: placeholders instead of the owner's details
EXTRA5.update({
 'Bienvenue dans ma ville ! Présentez-vous ici en deux phrases : qui vous êtes et ce que vous faites.': 'Welcome to my city! Introduce yourself here in two sentences: who you are and what you do.',
 'Votre accroche : ce que vous faites, et pour qui.': 'Your tagline: what you do, and for whom.',
 'Années': 'Years', 'Entreprise': 'Company', 'Poste': 'Role', 'École': 'School', 'Diplôme': 'Degree', 'Expérience': 'Experience', 'Formation': 'Education',
 'Compétence': 'Skill', 'Outil': 'Tool', 'Langue': 'Language', 'Organiser': 'Organise', 'Créer': 'Create', 'Communiquer': 'Communicate', 'Langues': 'Languages',
 'Réserver un échange': 'Book a call', 'Votre lien de prise de rendez-vous': 'Your booking link', 'votre profil LinkedIn': 'your LinkedIn profile',
 'Dernier arrêt : la poste. On discute ?': 'Last stop: the post office. Shall we talk?',
 'Votre photo': 'Your photo', 'Votre nom': 'Your name', '· votre métier': '· your job', 'Chez moi →': 'Chez moi →', 'Photo': 'Photo',
 'Votre navigateur ne peut pas afficher la ville en 3D.': 'Your browser cannot show the city in 3D.',
 'Un portfolio en forme de Hà Nội, avec sept lieux à visiter.': 'A portfolio shaped like Hà Nội, with seven places to visit.',
})
SRC5 += [
 ('<span class="sc">V</span><span class="px">otre</span></span><span class="l2" style="margin-left:1.5em"><span class="px">N</span><span class="sc">om</span>',
  '<span class="sc">Y</span><span class="px">our</span></span><span class="l2" style="margin-left:1.5em"><span class="px">N</span><span class="sc">ame</span>'),
 ('<span class="wt"><b>Votre nom</b> <i>· votre métier</i></span><a class="w1" href="#about">★ Qui suis-je ?</a><button class="w2" type="button">Explorer la ville</button>',
  '<span class="wt"><b>Your name</b> <i>· your job</i></span><a class="w1" href="#about">★ Who am I?</a><button class="w2" type="button">Explore the city</button>'),
 ('© 2026 · Tous droits réservés', '© 2026 · All rights reserved'),
 ("'Autre site'", "'Other site'"),
 ("const txt='Prochain arrêt : Hà Nội !';", "const txt='Next stop: Hà Nội!';"),
 ("Bienvenue à Hà Nội').width>480", "Welcome to Hà Nội').width>480"),
 ("bx.fillText('Bienvenue à Hà Nội',256,50);", "bx.fillText('Welcome to Hà Nội',256,50);"),
 ('f:"Bienvenue dans le vieux quartier !"', 'f:"Welcome to the old quarter!"'),
 ('f:"Le nón lá : le chapeau conique du Vietnam."', 'f:"The nón lá: Vietnam\'s conical hat."'),
 ('<h1>Votre nom</h1><p>Votre navigateur ne peut pas afficher la ville en 3D.</p><a class="m" href="#">Mon CV en 1 page →</a>', '<h1>Your name</h1><p>Your browser cannot show the city in 3D.</p><a class="m" href="#">My one-page CV →</a>'),
 ('content="Hà Nội, un portfolio en forme de ville"', 'content="Hà Nội, a portfolio shaped like a city"'),
 ('content="Un portfolio en forme de Hà Nội, avec sept lieux à visiter."', 'content="A portfolio shaped like Hà Nội, with seven places to visit."'),
]
EXTRA5.update({'☼ Jour': '☼ Day', '☾ Nuit': '☾ Night'})
