"""Museus: Lisbon's museums, from a photo of their building (or, for the
Fado museum, its rooms)."""

ITEMS = [
    "Museu Calouste Gulbenkian",
    "Museu Nacional de Arte Antiga",
    "Museu Nacional do Azulejo",
    "Museu Nacional dos Coches",
    "MAAT",
    "Museu do Oriente",
    "Casa Fernando Pessoa",
    "Casa-Museu Dr. Anastácio Gonçalves",
    "Casa-Museu Medeiros e Almeida",
    "Museu Nacional do Traje",
    "Museu Nacional do Teatro e da Dança",
    "Museu Bordalo Pinheiro",
    "Museu da Marioneta",
    "Museu Militar de Lisboa",
    "Museu Nacional de História Natural e da Ciência",
    "Museu de Lisboa",
    "Museu do Dinheiro",
    "Museu do Fado",
    "Museu Nacional de Arte Contemporânea do Chiado",
]

# Each card's photo on Wikimedia Commons, picked by hand: a Wikipedia
# article's lead picture is often a map, a logo or an old engraving, and some
# show the name of the place written on it.
FILES = {
    "Museu Calouste Gulbenkian": "Calouste Gulbenkian Museum Exterior 37.jpg",
    "Museu Nacional de Arte Antiga": "MNAA.jpg",
    "Museu Nacional do Azulejo": "Convento da Madre de Deus - Lisboa - Portugal (46913633574).jpg",
    "Museu Nacional dos Coches": "Museu Nacional dos Coches (Novo).tif",
    "MAAT": "Exterior of Museu de Arte, Arquitetura e Tecnologia 67.jpg",
    "Museu do Oriente": "Exterior of Museu do Oriente 99.jpg",
    "Casa Fernando Pessoa": "Casa Fernando Pessoa.jpg",
    "Casa-Museu Dr. Anastácio Gonçalves": "Casa-Museu Dr. Anastácio Gonçalves - Casa de Malhoa.JPG",
    "Casa-Museu Medeiros e Almeida": "Exterior of Museu António Medeiros e Almeida 03.jpg",
    "Museu Nacional do Traje": "Museu do Traje 8404.jpg",
    "Museu Nacional do Teatro e da Dança": "20210610 152542 Museu Nacional do Teatro e da Dança.jpg",
    "Museu Bordalo Pinheiro": "Museu Bordalo Pinheiro.jpg",
    "Museu da Marioneta": "Museu da Marioneta.jpg",
    "Museu Militar de Lisboa": "M militar lisboa.jpg",
    "Museu Nacional de História Natural e da Ciência": "Escola Politécnica de Lisboa.jpg",
    "Museu de Lisboa": "Exterior of Palácio Pimenta 78.jpg",
    "Museu do Dinheiro": "Exterior of the Museu do Dinheiro 20.jpg",
    "Museu do Fado": "MuseuDoFado 05.JPG",
    "Museu Nacional de Arte Contemporânea do Chiado": "Museu do Chiado 2025.jpg",
}

# The article the details panel reads, (language, title).
WIKIPEDIA = {
    "Museu Calouste Gulbenkian": ("pt", "Museu Calouste Gulbenkian"),
    "Museu Nacional de Arte Antiga": ("pt", "Museu Nacional de Arte Antiga"),
    "Museu Nacional do Azulejo": ("pt", "Museu Nacional do Azulejo"),
    "Museu Nacional dos Coches": ("pt", "Museu Nacional dos Coches"),
    "MAAT": ("pt", "Museu de Arte, Arquitetura e Tecnologia"),
    "Museu do Oriente": ("pt", "Museu do Oriente"),
    "Casa Fernando Pessoa": ("pt", "Casa Fernando Pessoa"),
    "Casa-Museu Dr. Anastácio Gonçalves": ("pt", "Casa-Museu Dr. Anastácio Gonçalves"),
    "Casa-Museu Medeiros e Almeida": ("pt", "Museu Medeiros e Almeida"),
    "Museu Nacional do Traje": ("pt", "Museu Nacional do Traje"),
    "Museu Nacional do Teatro e da Dança": ("pt", "Museu Nacional do Teatro e da Dança"),
    "Museu Bordalo Pinheiro": ("pt", "Museu Rafael Bordalo Pinheiro"),
    "Museu da Marioneta": ("pt", "Museu da Marioneta"),
    "Museu Militar de Lisboa": ("pt", "Museu Militar de Lisboa"),
    "Museu Nacional de História Natural e da Ciência": ("pt", "Museu Nacional de História Natural e da Ciência"),
    "Museu de Lisboa": ("pt", "Palácio Pimenta"),
    "Museu do Dinheiro": ("pt", "Museu do Dinheiro"),
    "Museu do Fado": ("pt", "Museu do Fado"),
    "Museu Nacional de Arte Contemporânea do Chiado": ("pt", "Museu Nacional de Arte Contemporânea do Chiado"),
}

# The parish each museum is in, as its tag.
PARISHES = {
    "Museu Calouste Gulbenkian": "Avenidas Novas",
    "Museu Nacional de Arte Antiga": "Estrela",
    "Museu Nacional do Azulejo": "Beato",
    "Museu Nacional dos Coches": "Belém",
    "MAAT": "Belém",
    "Museu do Oriente": "Alcântara",
    "Casa Fernando Pessoa": "Campo de Ourique",
    "Casa-Museu Dr. Anastácio Gonçalves": "Avenidas Novas",
    "Casa-Museu Medeiros e Almeida": "Santo António",
    "Museu Nacional do Traje": "Lumiar",
    "Museu Nacional do Teatro e da Dança": "Lumiar",
    "Museu da Marioneta": "Estrela",
    "Museu Militar de Lisboa": "São Vicente",
    "Museu Nacional de História Natural e da Ciência": "Santo António",
    "Museu do Dinheiro": "Santa Maria Maior",
    "Museu do Fado": "Santa Maria Maior",
}

# English names, for the game in English (/en/).
EN = {
    "Museu Calouste Gulbenkian": "Calouste Gulbenkian Museum",
    "Museu Nacional de Arte Antiga": "National Museum of Ancient Art",
    "Museu Nacional do Azulejo": "National Tile Museum",
    "Museu Nacional dos Coches": "National Coach Museum",
    "MAAT": "MAAT",
    "Museu do Oriente": "Museum of the Orient",
    "Casa Fernando Pessoa": "Fernando Pessoa House",
    "Casa-Museu Dr. Anastácio Gonçalves": "Anastácio Gonçalves House-Museum",
    "Casa-Museu Medeiros e Almeida": "Medeiros e Almeida House-Museum",
    "Museu Nacional do Traje": "National Costume Museum",
    "Museu Nacional do Teatro e da Dança": "National Theatre and Dance Museum",
    "Museu Bordalo Pinheiro": "Bordalo Pinheiro Museum",
    "Museu da Marioneta": "Puppet Museum",
    "Museu Militar de Lisboa": "Lisbon Military Museum",
    "Museu Nacional de História Natural e da Ciência": "National Museum of Natural History and Science",
    "Museu de Lisboa": "Lisbon Museum",
    "Museu do Dinheiro": "Money Museum",
    "Museu do Fado": "Fado Museum",
    "Museu Nacional de Arte Contemporânea do Chiado": "Chiado Museum",
}
