"""Memi Lisboa - practise your memory of Lisbon."""

import os

from flask import redirect, request

from memi_engine import MemiConfig, create_app

# Import providers to register them
import memi_lx.providers  # noqa: F401
from memi_lx.descriptions import DESCRIPTIONS, DESCRIPTIONS_EN

# The home page opens on the menu, and its empty card shows Lisbon's municipal limits in the city flag above
# "escolhe uma categoria" ("pick a category" at /en/). The engine has no setting for that, so this rides on
# analytics_html (raw HTML at the bottom of every page, after app.js); loading
# a category replaces the card's text, so the map goes with it.
# static/map-lisboa.png: the boundary from OpenStreetMap (ODbL), in one colour.
HOME_CARD_HTML = """
<style>
    #status.home { width: 100%; text-align: center; }
    #status .home-map, #done-art .home-map { display: block; max-width: 80%; max-height: calc(min(500px, 90vw) * 0.6); margin: 0 auto 1.5rem; }
</style>
<script>
(function () {
    var status = document.getElementById('status');
    var text = status ? status.textContent.trim() : '';
    if (text === 'escolhe uma categoria' || text === 'pick a category') {
        status.classList.add('home');
        status.insertAdjacentHTML('afterbegin', '<img class="home-map" src="/static/map-lisboa.png" alt="Lisboa">');
    }
})();
</script>
"""

ABOUT_EN = """
    <p>Memi Lisboa is a memory game about the city of Lisbon. Metro
    stations, monuments, parishes &mdash; there's always something new to
    discover.</p>

    <h2>How to play</h2>
    <p>Pick a category, look at the picture and try to name it before revealing
    the answer. No accounts, no scores, no time limits &mdash; just you and your
    memory.</p>
    <ul>
        <li><strong>To learn:</strong> when you don't know one, reveal the answer
        and read about it &mdash; each time strengthens the link between the
        picture and the name.</li>
        <li><strong>To test yourself:</strong> once a category feels familiar, go
        through it and see how many you can name without revealing.</li>
    </ul>

    <h2>Play with your friends</h2>
    <p>Memi is more fun with someone else. Every card has a share button right
    next to its question:</p>
    <ul>
        <li><strong>ask a friend:</strong> sends the card without its answer.
        Your friend sees the picture and the question and has to name it before
        revealing it &mdash; send the one that stumped you, or one you bet
        they'll get wrong.</li>
        <li><strong>share the answer:</strong> once revealed, sends the card
        with its answer, to pass on something you've just learned.</li>
    </ul>
    <p>The link opens straight on that card, with its picture as the preview in
    WhatsApp, Signal, Slack and the like, and nobody needs an account. The
    address bar always holds a link to the category you're playing, too, so you
    can send a whole category.</p>
    <p>Some ideas: send someone a card a day, get ready for a trip together with
    the cards of the place you're going to, or play a category at the table,
    taking turns.</p>

    <h2>More features</h2>
    <ul>
        <li><strong>clues:</strong> shows the answer's first letter, then the
        next, and so on &mdash; for when the name is on the tip of your
        tongue.</li>
        <li><strong>on reveal:</strong> a short summary sits beside the card
        (below it on phones), with a map for some places; <em>know more</em>
        opens the whole Wikipedia article.</li>
        <li><strong>report:</strong> flags a card whose picture doesn't match its
        answer (a wrong or broken picture), so it gets fixed.</li>
    </ul>

    <h2>Why it works</h2>
    <p>This is a simple form of <em>active recall</em> &mdash; pulling
    information out of memory instead of re-reading it. The <em>testing
    effect</em>, well documented in cognitive psychology, shows that retrieval
    practice builds more durable memory traces than re-exposure alone.</p>
    <p>Because each prompt is a picture, the game also leverages the
    <em>picture superiority effect</em>: images are encoded more richly than
    words and are easier to retrieve later. Naming the item is a form of
    <em>cued recall</em>, sitting between simple recognition (&ldquo;have I seen
    this before?&rdquo;) and unaided <em>free recall</em>.</p>
    <p>Short, frequent sessions outperform long ones &mdash; the <em>spacing
    effect</em>. A few minutes a day is enough.</p>
"""

config = MemiConfig(
    analytics_html=(
        '<script data-goatcounter="https://memi-lx.goatcounter.com/count"'
        ' async src="//gc.zgo.at/count.js"></script>'
    ) + HOME_CARD_HTML,
    # The "all done" card shows the same map as the home card.
    done_html='<img class="home-map" src="/static/map-lisboa.png" alt="Lisboa">',
    # What the page tells Google and screen readers it is: this game
    # is Portuguese, not the engine's default English.
    html_lang="pt",
    # Details panel beside the card on reveal: the Wikipedia intro (in
    # Portuguese where it exists) and a map.
    layout="enriched",
    title="memi lisboa",
    subtitle="pratica a tua memória",
    # Search and link previews (see memi_engine/seo.py): what Google shows
    # for the home page and for each category's landing page.
    description="Quiz de imagens grátis sobre Lisboa: adivinha estações de metro, monumentos, museus, bairros, miradouros, freguesias e lisboetas famosos. Sem conta.",
    home_title="memi lisboa — quiz de imagens sobre Lisboa",
    category_title="{category} — quiz de imagens | {title}",
    category_description="{category}: {count} cartas para adivinhar de memória. {description}",
    category_intro="{count} cartas nesta categoria. Olha para cada imagem e tenta dizer o que é antes de revelares a resposta.",
    # What each category is: its page's intro, the side panel and its search
    # snippet, in place of category_intro (see descriptions.py).
    category_descriptions=DESCRIPTIONS,
    # IndexNow (Bing and others): public by design, served at /<key>.txt.
    indexnow_key="1b0213ab077d4c96906655385846cb2a",
    favicon_color="#EE1C25",
    sponsor_url="https://github.com/sponsors/filias",
    sponsor_text="apoiar",
    # The memi.games landing page, then every other public edition (memi
    # mallorca is private), in the landing page's order.
    related_sites=[
        {"name": "memi.games", "url": "https://memi.games"},
        {"name": "memi world", "url": "https://world.memi.games"},
        {"name": "memi portugal", "url": "https://pt.memi.games"},
        {"name": "memi slovensko", "url": "https://sk.memi.games"},
        {"name": "memi united states", "url": "https://us.memi.games"},
        {"name": "memi pyrenees", "url": "https://py.memi.games"},
        {"name": "memi kraków", "url": "https://kr.memi.games"},
        {"name": "memi romania", "url": "https://ro.memi.games"},
    ],
    label_related_sites="outros jogos memi",
    about_html="""
        <p>Memi Lisboa é um jogo de memória sobre a cidade de Lisboa.
        Estações de metro, monumentos, freguesias &mdash; há sempre algo
        novo para descobrir.</p>

        <h2>Como jogar</h2>
        <p>Escolhe uma categoria, olha para a imagem e tenta dizer o que é antes de
        revelar a resposta. Sem contas, sem pontuação, sem limite de tempo &mdash;
        só tu e a tua memória.</p>
        <ul>
            <li><strong>Para aprender:</strong> quando não sabes, revela a resposta
            e lê sobre ela &mdash; cada vez reforça a ligação entre a imagem e o
            nome.</li>
            <li><strong>Para te testares:</strong> quando uma categoria já te é
            familiar, percorre-a e vê quantas consegues dizer sem revelar.</li>
        </ul>

        <h2>Joga com os amigos</h2>
        <p>A memi tem mais graça com mais alguém. Cada carta tem um botão de
        partilhar mesmo ao lado da pergunta:</p>
        <ul>
            <li><strong>desafiar um amigo:</strong> envia a carta sem a resposta.
            Quem a recebe vê a imagem e a pergunta e tem de adivinhar antes de a
            revelar &mdash; manda a que te deixou a pensar, ou uma em que apostas
            que não vão acertar.</li>
            <li><strong>partilhar a resposta:</strong> depois de revelar, envia a
            carta com a resposta, para passares a alguém o que acabaste de
            aprender.</li>
        </ul>
        <p>O link abre diretamente nessa carta, com a imagem na pré-visualização
        do WhatsApp, do Signal e afins, e ninguém precisa de conta. A barra de
        endereço tem sempre o link da categoria em que estás, por isso também
        podes mandar uma categoria inteira.</p>
        <p>Algumas ideias: manda uma carta por dia a alguém, preparem juntos uma
        viagem com as cartas do sítio para onde vão, ou joguem uma categoria à
        mesa, à vez.</p>

        <h2>Mais funcionalidades</h2>
        <ul>
            <li><strong>pistas:</strong> mostra a primeira letra da resposta, depois
            a seguinte, e assim por diante &mdash; para quando o nome está na ponta
            da língua.</li>
            <li><strong>ao revelar:</strong> aparece um resumo ao lado da carta (por
            baixo, no telemóvel), e um mapa para alguns lugares; <em>saber mais</em>
            abre o artigo completo da Wikipédia.</li>
            <li><strong>reportar:</strong> assinala uma carta cuja imagem não
            corresponde à resposta (imagem errada ou partida), para ser
            corrigida.</li>
        </ul>

        <h2>Porque funciona</h2>
        <p>Esta é uma forma simples de <em>recordação ativa</em> &mdash; recuperar
        informação da memória em vez de a reler. O <em>efeito de teste</em>, bem
        documentado em psicologia cognitiva, mostra que a prática de recuperação
        cria memórias mais duradouras do que a simples re-exposição.</p>
        <p>Como cada estímulo é uma imagem, o jogo aproveita também o <em>efeito de
        superioridade da imagem</em>: as imagens são codificadas de forma mais rica
        do que as palavras e mais fáceis de recuperar depois. Nomear o item é uma
        forma de <em>recordação com pista</em>, situada entre o reconhecimento
        simples (&ldquo;já vi isto antes?&rdquo;) e a <em>recordação livre</em> sem
        ajuda.</p>
        <p>Sessões curtas e frequentes funcionam melhor do que sessões longas
        &mdash; o <em>efeito de espaçamento</em>. Alguns minutos por dia
        chegam.</p>
    """,
    label_theme="tema",
    label_about="sobre",
    label_report="reportar",
    label_reported="reportado",
    label_clues_on="pistas: sim",
    label_clues_off="pistas: não",
    label_show_letter="mostrar letra",
    label_pick_category="escolhe uma categoria",
    label_loading="a carregar...",
    label_all_done="tudo feito! clica para recomeçar",
    label_click_to_reveal="clica na imagem para revelar a resposta",
    label_click_for_new="clica novamente para outra",
    label_back="voltar a jogar",
    label_more="saber mais",
    label_all="todos",
    label_contents="o que há nesta categoria",
    label_open_map="abrir mapa",
    label_listen="ouvir",
    label_share="partilhar",
    label_clues_tip="mostra as letras da resposta, uma de cada vez",
    label_report_tip="algo errado nesta carta? avisa-nos",
    label_link_copied="ligação copiada",
    label_ask_friend="desafiar um amigo",
    label_share_answer="partilhar a resposta",
    label_card_copied="cartão copiado",
    label_what_is_it="o que é?",
    label_card_count="{count} de {total} cartas",
    label_card_total="{total} cartas",
    label_card_progress="carta {seen} de {count}",
    # The game in English, at /en/. Answers and tags come from each provider's
    # translations (the EN dicts in memi_lx/categories).
    languages={
        "en": {
            "subtitle": "practise your memory",
            "description": "Free picture quiz about Lisbon: name its metro stations, monuments, museums, neighbourhoods, viewpoints, parishes and famous people. No account needed.",
            "home_title": "memi lisboa — picture quiz about Lisbon",
            "category_title": "{category} picture quiz — {title}",
            "category_description": "{category}: {count} cards to name from memory. {description}",
            "category_intro": "{count} cards in this category. Look at each picture and try to name it before you reveal the answer.",
            "category_descriptions": DESCRIPTIONS_EN,
            "sponsor_text": "sponsor",
            "label_related_sites": "more memi games",
            "about_html": ABOUT_EN,
            "label_theme": "theme",
            "label_about": "about",
            "label_report": "report",
            "label_reported": "reported",
            "label_clues_on": "clues: on",
            "label_clues_off": "clues: off",
            "label_show_letter": "show letter",
            "label_pick_category": "pick a category",
            "label_loading": "loading...",
            "label_all_done": "all done! click to start over",
            "label_click_to_reveal": "click the image to reveal the answer",
            "label_click_for_new": "click again for a new one",
            "label_back": "back to playing",
            "label_more": "know more",
            "label_all": "all",
            "label_contents": "what's in this category",
            "label_open_map": "open map",
            "label_listen": "listen",
            "label_share": "share",
            "label_clues_tip": "show the answer's letters, one at a time",
            "label_report_tip": "something wrong with this card? let us know",
            "label_link_copied": "link copied",
            "label_ask_friend": "ask a friend",
            "label_share_answer": "share the answer",
            "label_card_copied": "card copied",
            "label_what_is_it": "what is it?",
            "label_card_count": "{count} of {total} cards",
            "label_card_total": "{total} cards",
            "label_card_progress": "card {seen} of {count}",
            "category_labels": {
                "cultura": "culture",
                "geografia": "geography",
                "metro": "metro",
                "monumentos": "monuments",
                "freguesias": "parishes",
                "bairros": "neighbourhoods",
                "miradouros": "viewpoints",
                "museus": "museums",
                "pessoas": "people",
            },
        },
    },
)

instance_static = os.path.join(os.path.dirname(__file__), "..", "static")
app = create_app(config, instance_static=instance_static)


# Atrações (geografia:atracoes) was split in December 2026: its bairros went to
# geografia:bairros, its museums to cultura:museus and its squares to
# cultura:monumentos. Links to it, shared cards included, open Bairros.
def _old_attractions(code=""):
    lang = "/en" if request.path.startswith("/en/") else ""
    return redirect(f"{lang}/bairros", 301)


def _old_lisboetas(code=""):
    # Lisboetas was a sub-category of Pessoas for a day: it is Pessoas now.
    lang = "/en" if request.path.startswith("/en/") else ""
    return redirect(f"{lang}/pessoas", 301)


for _slug in ("lisboetas", "pessoas-lisboetas"):
    for _prefix in ("", "/en"):
        _name = f"old_{_slug}{_prefix.replace('/', '_')}"
        app.add_url_rule(f"{_prefix}/{_slug}", _name, _old_lisboetas)
        app.add_url_rule(f"{_prefix}/{_slug}/c/<code>", f"{_name}_card", _old_lisboetas)

for _slug in ("atracoes", "geografia-atracoes"):
    for _prefix in ("", "/en"):
        _name = f"old_{_slug}{_prefix.replace('/', '_')}"
        app.add_url_rule(f"{_prefix}/{_slug}", _name, _old_attractions)
        app.add_url_rule(f"{_prefix}/{_slug}/c/<code>", f"{_name}_card", _old_attractions)

if __name__ == "__main__":
    app.run(debug=True, port=8086)
