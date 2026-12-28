"""What each category is, for its landing page, side panel and search snippet.

Read by MemiConfig(category_descriptions=...), DESCRIPTIONS in Portuguese and
DESCRIPTIONS_EN for the English game at /en/. Each says what the card shows
and what to answer, with a few of the names people search for; {count} is the
category's size, kept current by the engine. Under ~160 characters, so the
search snippet shows it whole.
"""

DESCRIPTIONS = {
    # -- Cultura --
    "cultura:metro": "Adivinha a estação do Metro de Lisboa pela arte e arquitetura: {count} estações, do Oriente e do Aeroporto ao Rossio, à Baixa-Chiado e ao Cais do Sodré.",
    "cultura:monumentos": "Adivinha {count} monumentos de Lisboa pela fotografia, da Torre de Belém e do Mosteiro dos Jerónimos ao Castelo de São Jorge e ao Elevador de Santa Justa.",
    # -- Geografia --
    "geografia:atracoes": "Adivinha {count} bairros, praças e atrações de Lisboa pela fotografia, de Alfama, do Bairro Alto e do Chiado ao Rossio e à Torre Vasco da Gama.",
    "geografia:freguesias": "As {count} freguesias de Lisboa: o mapa mostra onde fica, tu dizes qual é, de Belém e Alcântara a Arroios, Santa Maria Maior e Parque das Nações.",
}

DESCRIPTIONS_EN = {
    # -- Culture --
    "cultura:metro": "Name the Lisbon Metro station from its art and architecture: {count} stations, from Oriente and Aeroporto to Rossio, Baixa-Chiado and Cais do Sodré.",
    "cultura:monumentos": "Name {count} Lisbon landmarks from a photo, from Belém Tower and the Jerónimos Monastery to São Jorge Castle and the Santa Justa Lift.",
    # -- Geography --
    "geografia:atracoes": "Name {count} Lisbon neighbourhoods, squares and sights from a photo, from Alfama, Bairro Alto and Chiado to Rossio and the Vasco da Gama Tower.",
    "geografia:freguesias": "Lisbon's {count} parishes: the map shows where, you name which, from Belém and Alcântara to Arroios, Santa Maria Maior and Parque das Nações.",
}
