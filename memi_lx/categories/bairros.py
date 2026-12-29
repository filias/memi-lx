"""Bairros: Lisbon's neighbourhoods, from a photo of their streets.

The names people use, not the 24 parishes (see parishes.py): most bairros
sit inside a parish, some across two.
"""

ITEMS = [
    "Alfama",
    "Mouraria",
    "Graça",
    "Bairro Alto",
    "Chiado",
    "Baixa",
    "Madragoa",
    "Bairro Azul",
    "Xabregas",
    "Campo de Ourique",
    "Cais do Sodré",
    "Lapa",
]

# Each card's photo on Wikimedia Commons, picked by hand: a Wikipedia
# article's lead picture is often a map, a logo or an old engraving, and some
# show the name of the place written on it.
FILES = {
    "Alfama": "Alfama, Lisboa - 2010-09-09.jpg",
    "Mouraria": "17 - Mouraria.jpg",
    "Graça": "Jardim no Largo da Graça.jpg",
    "Bairro Alto": "Bairro Alto (9305504502).jpg",
    "Chiado": "Streets of Lisbon (36239545231).jpg",
    "Baixa": "A Night in Lisbon MG 8360 (15016961479).jpg",
    "Madragoa": "RuaMadragoa.JPG",
    "Bairro Azul": "Bairro Azul 09.jpg",
    "Xabregas": "Rua da Manutenção Xabregas 03.jpg",
    "Campo de Ourique": "Cinema Europa.JPG",
    "Cais do Sodré": "Lisbon (54021231574).jpg",
    "Lapa": "Alfarrabista na casa onde viveu Eduardo Schwalbach (1).jpg",
}

# The article the details panel reads, (language, title).
WIKIPEDIA = {
    "Alfama": ("pt", "Alfama"),
    "Mouraria": ("pt", "Mouraria"),
    "Graça": ("pt", "Graça (Lisboa)"),
    "Bairro Alto": ("pt", "Bairro Alto"),
    "Chiado": ("pt", "Chiado"),
    "Baixa": ("pt", "Baixa de Lisboa"),
    "Madragoa": ("pt", "Madragoa"),
    "Bairro Azul": ("pt", "Bairro Azul"),
    "Xabregas": ("pt", "Xabregas"),
    "Campo de Ourique": ("pt", "Campo de Ourique"),
    "Cais do Sodré": ("pt", "Cais do Sodré"),
    "Lapa": ("pt", "Lapa (Lisboa)"),
}

# The parish each bairro lies in, as its tag. None for those split between
# two (Chiado) or named like their parish (Campo de Ourique).
PARISHES = {
    "Alfama": "Santa Maria Maior",
    "Mouraria": "Santa Maria Maior",
    "Graça": "São Vicente",
    "Bairro Alto": "Misericórdia",
    "Baixa": "Santa Maria Maior",
    "Madragoa": "Estrela",
    "Bairro Azul": "Avenidas Novas",
    "Xabregas": "Beato",
    "Cais do Sodré": "Misericórdia",
    "Lapa": "Estrela",
}

# English keeps the bairros' names in Portuguese.
EN: dict[str, str] = {}
