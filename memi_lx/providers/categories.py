"""Lisbon category providers."""

from memi_engine import CategoryProvider, register
from memi_engine import images

from memi_lx.categories.metro import (
    EN as METRO_EN,
    STATIONS,
    COMMONS_FILES as METRO_FILES,
    LINES as METRO_LINES,
    WIKIPEDIA as METRO_WIKI,
)
from memi_lx.categories.monuments import (
    EN as MONUMENT_EN,
    MONUMENTS,
    WIKIPEDIA as MONUMENT_WIKI,
    PARISHES as MONUMENT_PARISHES,
    COMMONS_FILES as MONUMENT_FILES,
    PANEL as MONUMENT_PANEL,
)
from memi_lx.categories.parishes import (
    PARISHES,
    MAPS as PARISH_MAPS,
    WIKIPEDIA as PARISH_WIKI,
)
from memi_lx.categories import bairros, lisboetas, miradouros, museus

# Greater Lisbon. Wikidata coordinates outside it belong to something other
# than the place on the card, so they get no map.
LISBON_BOUNDS = ((38.6, 38.85), (-9.5, -9.0))


class MetroProvider(CategoryProvider):
    key = "cultura:metro"
    items = STATIONS
    override_name = True
    question = "que estação é?"
    # The network, too small to read: opens the full map on Commons, with its
    # author's credit (Chumwa, CC BY-SA 2.5).
    intro_picture = {
        "src": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/42/"
        "Metro_Lisboa_Route_Map_%28only_with_routes_in_operation%29.png/"
        "500px-Metro_Lisboa_Route_Map_%28only_with_routes_in_operation%29.png",
        "href": "https://commons.wikimedia.org/wiki/File:"
        "Metro_Lisboa_Route_Map_(only_with_routes_in_operation).png",
        "alt": "mapa do Metro de Lisboa",
    }
    translations = {
        "en": METRO_EN
        | {
            "que estação é?": "which station is it?",
            "mapa do Metro de Lisboa": "map of the Lisbon Metro",
        }
    }
    map_zoom = 16
    map_bounds = LISBON_BOUNDS

    def get_image(self, item):
        filename = METRO_FILES.get(item)
        if filename:
            return images.get_commons_file_image(filename)
        return None

    def get_tag(self, item):
        line = METRO_LINES.get(item)
        return f"Linha {line}" if line else None

    def get_wikipedia_title(self, item):
        # The card is a Commons photo; the panel describes the station.
        title = METRO_WIKI.get(item)
        return ("pt", title) if title else None


class MonumentsProvider(CategoryProvider):
    key = "cultura:monumentos"
    items = MONUMENTS
    override_name = True
    # Squares, gardens and an avenue too: the game's own "o que é?".
    translations = {"en": MONUMENT_EN}
    map_zoom = 16
    map_bounds = LISBON_BOUNDS
    # Parish tags are place names, not scientific names — render them plain so
    # single-word parishes (Alvalade, Ajuda…) don't get auto-styled as binomials.
    tag_style = "plain"

    def get_image(self, item):
        filename = MONUMENT_FILES.get(item)
        if filename:
            return images.get_commons_file_image(filename)
        wiki = MONUMENT_WIKI.get(item, item)
        return images.get_wikipedia_image(wiki)

    def get_tag(self, item):
        return MONUMENT_PARISHES.get(item)

    def get_wikipedia_title(self, item):
        # A Commons photo has no article link: the panel reads PANEL's.
        return MONUMENT_PANEL.get(item) or super().get_wikipedia_title(item)


class ParishesProvider(CategoryProvider):
    key = "geografia:freguesias"
    items = PARISHES
    override_name = True
    question = "que freguesia é?"
    translations = {"en": {"que freguesia é?": "which parish is it?"}}
    map_zoom = 14
    map_bounds = LISBON_BOUNDS

    def get_image(self, item):
        url = PARISH_MAPS.get(item)
        if url:
            return {"name": item, "image": url}
        return None

    def get_wikipedia_title(self, item):
        # The card is a locator map with no article link.
        title = PARISH_WIKI.get(item)
        return ("pt", title) if title else None


class CommonsPlacesProvider(CategoryProvider):
    """Places shown in a chosen Wikimedia Commons photo.

    A Wikipedia article's lead picture is often a logo, a map or an old
    engraving, so each card names its photo (``FILES``); the details panel
    reads the article in ``WIKIPEDIA``, ``(lang, title)``.
    """

    override_name = True
    map_zoom = 16
    map_bounds = LISBON_BOUNDS
    tag_style = "plain"
    module = None
    question_en = None

    def __init__(self):
        self.items = list(self.module.ITEMS)
        en = dict(getattr(self.module, "EN", {}))
        if self.question and self.question_en:
            en[self.question] = self.question_en
        self.translations = {"en": en}
        super().__init__()

    def get_image(self, item):
        filename = self.module.FILES.get(item)
        return images.get_commons_file_image(filename) if filename else None

    def get_tag(self, item):
        return getattr(self.module, "PARISHES", {}).get(item)

    def get_wikipedia_title(self, item):
        return self.module.WIKIPEDIA.get(item)


class BairrosProvider(CommonsPlacesProvider):
    key = "geografia:bairros"
    module = bairros
    question = "que bairro é?"
    question_en = "which neighbourhood is it?"


class MiradourosProvider(CommonsPlacesProvider):
    key = "geografia:miradouros"
    module = miradouros
    question = "que miradouro é?"
    question_en = "which viewpoint is it?"


class LisboetasProvider(CommonsPlacesProvider):
    """People of Lisbon: a portrait each, tagged with what they were and when."""

    key = "pessoas:lisboetas"
    module = lisboetas
    question = "quem é?"
    question_en = "who is it?"
    tag_style = None  # "Poeta, 1888–1935": the dates set apart, as memi-pt's

    def get_tag(self, item):
        return lisboetas.TAGS.get(item)


class MuseusProvider(CommonsPlacesProvider):
    key = "cultura:museus"
    module = museus
    question = "que museu é?"
    question_en = "which museum is it?"


register(MetroProvider())
register(MonumentsProvider())
register(ParishesProvider())
register(MuseusProvider())
register(BairrosProvider())
register(MiradourosProvider())
register(LisboetasProvider())
