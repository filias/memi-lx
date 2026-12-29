"""Miradouros: Lisbon's viewpoints, from a photo of the viewpoint and its view."""

ITEMS = [
    "Miradouro de Santa Luzia",
    "Miradouro das Portas do Sol",
    "Miradouro da Graça",
    "Miradouro da Senhora do Monte",
    "Miradouro de São Pedro de Alcântara",
    "Miradouro de Santa Catarina",
    "Jardim do Torel",
    "Panorâmico de Monsanto",
    "Jardim da Cerca da Graça",
]

# Each card's photo on Wikimedia Commons, picked by hand: a Wikipedia
# article's lead picture is often a map, a logo or an old engraving, and some
# show the name of the place written on it.
FILES = {
    "Miradouro de Santa Luzia": "MiradouroSantaLuzia.JPG",
    "Miradouro das Portas do Sol": "Church of São Vicente of Fora and Alfama from Miradouro das Portas do Sol, Lisbon.jpg",
    "Miradouro da Graça": "Miradouro da Graça.jpg",
    "Miradouro da Senhora do Monte": "Miradouro Nossa Senhora do Monte II.jpg",
    "Miradouro de São Pedro de Alcântara": "Lisbon, Portugal (52961214710).jpg",
    "Miradouro de Santa Catarina": "Miradouro de Santa Catarina - Lisboa - Portugal (49395973113).jpg",
    "Jardim do Torel": "Jardim do Torel Lisboa 10.jpg",
    "Panorâmico de Monsanto": "Panorâmico Monsanto.jpg",
    "Jardim da Cerca da Graça": "Num ponto de vista de Lisboa (120FAITH 3322) (37595530691).jpg",
}

# The article the details panel reads, (language, title). Jardim da Cerca
# da Graça has none yet.
WIKIPEDIA = {
    "Miradouro de Santa Luzia": ("pt", "Miradouro de Santa Luzia"),
    "Miradouro das Portas do Sol": ("pt", "Largo das Portas do Sol"),
    "Miradouro da Graça": ("pt", "Miradouro Sophia de Mello Breyner Andresen"),
    "Miradouro da Senhora do Monte": ("pt", "Miradouro da Senhora do Monte"),
    "Miradouro de São Pedro de Alcântara": ("pt", "Jardim de São Pedro de Alcântara"),
    "Miradouro de Santa Catarina": ("pt", "Jardim do Alto de Santa Catarina"),
    "Jardim do Torel": ("pt", "Jardim do Torel"),
    "Panorâmico de Monsanto": ("pt", "Restaurante Panorâmico de Monsanto"),
}

# The parish each viewpoint is in, as its tag.
PARISHES = {
    "Miradouro de Santa Luzia": "Santa Maria Maior",
    "Miradouro das Portas do Sol": "Santa Maria Maior",
    "Miradouro da Graça": "São Vicente",
    "Miradouro da Senhora do Monte": "São Vicente",
    "Miradouro de São Pedro de Alcântara": "Misericórdia",
    "Miradouro de Santa Catarina": "Misericórdia",
    "Jardim do Torel": "Santo António",
    "Jardim da Cerca da Graça": "São Vicente",
}

# English names, for the game in English (/en/).
EN = {
    "Miradouro de Santa Luzia": "Santa Luzia Viewpoint",
    "Miradouro das Portas do Sol": "Portas do Sol Viewpoint",
    "Miradouro da Graça": "Graça Viewpoint",
    "Miradouro da Senhora do Monte": "Senhora do Monte Viewpoint",
    "Miradouro de São Pedro de Alcântara": "São Pedro de Alcântara Viewpoint",
    "Miradouro de Santa Catarina": "Santa Catarina Viewpoint",
    "Jardim do Torel": "Torel Garden",
    "Panorâmico de Monsanto": "Monsanto Panoramic",
    "Jardim da Cerca da Graça": "Cerca da Graça Garden",
}
