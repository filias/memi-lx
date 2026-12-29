"""What each category is, for its landing page, side panel and search snippet.

Read by MemiConfig(category_descriptions=...), DESCRIPTIONS in Portuguese and
DESCRIPTIONS_EN for the English game at /en/. Each says what the card shows
and what to answer, with a few of the names people search for; {count} is the
category's size, kept current by the engine. Under ~160 characters, so the
search snippet shows it whole.
"""

DESCRIPTIONS = {
    # -- Cultura --
    "cultura:metro": "Adivinha a estação do Metro de Lisboa pela arte e arquitetura: {count} estações, do Oriente ao Rossio, do Campo Grande ao Cais do Sodré.",
    "cultura:monumentos": "Adivinha {count} monumentos e praças de Lisboa pela fotografia, da Torre de Belém e dos Jerónimos ao Castelo de São Jorge, ao Rossio e ao Elevador de Santa Justa.",
    "cultura:museus": "Adivinha {count} museus de Lisboa pelo edifício, da Gulbenkian e do Museu de Arte Antiga ao Museu do Azulejo, aos Coches, ao MAAT e à Casa Fernando Pessoa.",
    # -- Geografia --
    "geografia:bairros": "Adivinha {count} bairros de Lisboa pelas suas ruas, de Alfama, da Mouraria e da Graça ao Bairro Alto, ao Chiado, à Madragoa e ao Cais do Sodré.",
    "geografia:miradouros": "Adivinha {count} miradouros de Lisboa pela vista, de Santa Luzia e das Portas do Sol à Senhora do Monte, a São Pedro de Alcântara e a Santa Catarina.",
    "pessoas:lisboetas": "Reconhece {count} lisboetas, de nascimento ou de vida, de Santo António, Camões e Fernando Pessoa a Amália, Eusébio e Saramago.",
    "geografia:freguesias": "As {count} freguesias de Lisboa: o mapa mostra onde fica, tu dizes qual é, de Belém e Alcântara a Arroios, Santa Maria Maior e Parque das Nações.",
}

DESCRIPTIONS_EN = {
    # -- Culture --
    "cultura:metro": "Name the Lisbon Metro station from its art and architecture: {count} stations, from Oriente to Rossio, from Campo Grande to Cais do Sodré.",
    "cultura:monumentos": "Name {count} Lisbon landmarks and squares from a photo, from Belém Tower and the Jerónimos Monastery to São Jorge Castle, Rossio and the Santa Justa Lift.",
    "cultura:museus": "Name {count} Lisbon museums from their buildings, from the Gulbenkian and Ancient Art to the Tile Museum, the Coach Museum, MAAT and Fernando Pessoa House.",
    # -- Geography --
    "geografia:bairros": "Name {count} Lisbon neighbourhoods from their streets, from Alfama, Mouraria and Graça to Bairro Alto, Chiado, Madragoa and Cais do Sodré.",
    "geografia:miradouros": "Name {count} Lisbon viewpoints from the view, from Santa Luzia and Portas do Sol to Senhora do Monte, São Pedro de Alcântara and Santa Catarina.",
    "pessoas:lisboetas": "Recognise {count} people of Lisbon, born there or at home there, from Saint Anthony, Camões and Fernando Pessoa to Amália, Eusébio and Saramago.",
    "geografia:freguesias": "Lisbon's {count} parishes: the map shows where, you name which, from Belém and Alcântara to Arroios, Santa Maria Maior and Parque das Nações.",
}
