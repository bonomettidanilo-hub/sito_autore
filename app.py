from flask import Flask

app = Flask(__name__)

PAGE = r"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Danilo Bonometti – Thriller militari | Action Tricolore</title>
<meta name="description" content="Danilo Bonometti, autore di thriller militari della serie Action Tricolore: operatori italiani, montagne estreme, missioni ad alto rischio. Military thrillers by Danilo Bonometti.">
<meta property="og:title" content="Danilo Bonometti – Thriller militari">
<meta property="og:description" content="Missioni impossibili. Montagne ostili. Sopravvivere non è garantito.">
<meta property="og:image" content="https://i.imgur.com/E8RiFb6.jpeg">
<meta property="og:type" content="website">
<meta property="og:url" content="https://dbonomettiauthor.com/">
<meta name="theme-color" content="#1c2b33">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Source+Serif+4:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">
<style>
  :root {
    --paper: #e8ecec;
    --paper-deep: #dbe1e2;
    --ink: #17252d;
    --glacier: #3d6678;
    --signal: #b0322a;
    --night: #1c2b33;
    --max: 1080px;
  }
  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  body {
    margin: 0;
    background: var(--paper);
    color: var(--ink);
    font-family: "Source Serif 4", Georgia, serif;
    font-size: 1.125rem;
    line-height: 1.65;
  }
  h1, h2, h3, .display {
    font-family: "Barlow Condensed", "Arial Narrow", Impact, sans-serif;
    font-weight: 700;
    line-height: 1.02;
    margin: 0;
  }
  img { max-width: 100%; display: block; }
  a { color: inherit; }
  :focus-visible { outline: 3px solid var(--signal); outline-offset: 3px; }

  /* language switching */
  html[lang="it"] [data-l="en"], html[lang="en"] [data-l="it"] { display: none !important; }

  /* top bar */
  .bar {
    position: absolute; top: 0; left: 0; right: 0; z-index: 3;
    display: flex; justify-content: space-between; align-items: center;
    padding: 1.1rem clamp(1rem, 4vw, 2.5rem);
    color: #fff;
  }
  .bar .name { font-family: "Barlow Condensed", sans-serif; font-weight: 700; font-size: 1.35rem; letter-spacing: .04em; text-decoration: none; }
  .lang { display: flex; gap: .4rem; }
  .lang button {
    font: 600 .95rem "Barlow Condensed", sans-serif; letter-spacing: .06em;
    background: transparent; color: #fff; border: 1px solid rgba(255,255,255,.55);
    padding: .3rem .75rem; border-radius: 3px; cursor: pointer;
  }
  .lang button[aria-pressed="true"] { background: #fff; color: var(--night); border-color: #fff; }

  /* hero: contour lines of a mountain */
  .hero {
    position: relative; overflow: hidden;
    background: linear-gradient(rgba(28,43,51,.72), rgba(28,43,51,.94)), url('https://i.imgur.com/E8RiFb6.jpeg') center / cover, var(--night);
    color: #fff;
    padding: clamp(7rem, 16vw, 11rem) clamp(1rem, 4vw, 2.5rem) clamp(4rem, 9vw, 7rem);
  }
  .hero svg { position: absolute; inset: 0; width: 100%; height: 100%; opacity: .3; }
  .hero svg path { fill: none; stroke: #6f98a8; stroke-width: 1; }
  .hero .inner { position: relative; max-width: var(--max); margin: 0 auto; }
  .hero .series { font-family: "Barlow Condensed", sans-serif; font-weight: 600; letter-spacing: .08em; font-size: 1.15rem; color: #a9c4cf; margin: 0 0 1rem; }
  .hero h1 { font-size: clamp(2.8rem, 8.5vw, 6.2rem); max-width: 14ch; }
  .hero h1 span { display: block; color: #b9d0d9; }
  .hero p.lead { max-width: 34rem; margin: 1.6rem 0 2rem; color: #d3e0e5; }
  .btn {
    display: inline-block; text-decoration: none;
    font: 700 1.1rem "Barlow Condensed", sans-serif; letter-spacing: .05em;
    background: var(--signal); color: #fff; padding: .7rem 1.5rem; border-radius: 3px;
  }
  .btn:hover { background: #8f2620; }
  .btn.ghost { background: transparent; border: 2px solid var(--ink); color: var(--ink); }
  .btn.ghost:hover { background: var(--ink); color: #fff; }

  section { padding: clamp(3.5rem, 8vw, 6rem) clamp(1rem, 4vw, 2.5rem); }
  .wrap { max-width: var(--max); margin: 0 auto; }
  h2 { font-size: clamp(2rem, 5vw, 3.2rem); margin-bottom: 1.5rem; }

  /* endorsement */
  .endorse { background: var(--paper-deep); }
  .endorse blockquote { margin: 0; max-width: 46rem; }
  .endorse .big { font-family: "Source Serif 4", serif; font-style: italic; font-size: clamp(1.7rem, 4vw, 2.6rem); line-height: 1.25; margin: 0 0 1.2rem; }
  .endorse cite { font-style: normal; font-weight: 600; }
  .snips { margin: 2.2rem 0 0; padding: 0; list-style: none; display: grid; gap: 1rem; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }
  .snips li { border-left: 3px solid var(--glacier); padding-left: 1rem; color: #33444d; }

  /* books */
  .books { display: grid; gap: clamp(1.5rem, 4vw, 3rem); grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); max-width: 760px; }
  .book img { width: 100%; aspect-ratio: 2 / 3; object-fit: cover; box-shadow: 0 14px 28px -12px rgba(23,37,45,.55); background: var(--paper-deep); }
  .book h3 { font-size: 1.7rem; margin: 1.1rem 0 .3rem; }
  .book .meta { margin: 0 0 1rem; color: #4b5d66; font-size: 1rem; }

  /* video */
  .video-sec { background: var(--night); color: #fff; }
  .videos { display: grid; gap: 1.5rem; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); }
  .videos iframe { width: 100%; aspect-ratio: 16 / 9; border: 0; background: #000; }

  /* author */
  .author { display: grid; gap: 2.5rem; grid-template-columns: 1fr; align-items: start; }
  @media (min-width: 800px) { .author { grid-template-columns: 5fr 4fr; } }
  .author p { max-width: 38rem; }
  .author img.portrait { width: 100%; max-width: 340px; aspect-ratio: 1 / 1; object-fit: cover; border-radius: 50%; box-shadow: 0 14px 28px -12px rgba(23,37,45,.55); justify-self: center; }

  footer { background: var(--night); color: #b5c6cd; padding: 2.2rem clamp(1rem, 4vw, 2.5rem); font-size: .95rem; }
  footer .wrap { display: flex; flex-wrap: wrap; gap: .6rem 2rem; justify-content: space-between; }

  @media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }
</style>
</head>
<body>

<header class="hero">
  <svg viewBox="0 0 1200 700" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
    <path d="M-50 640 C 200 590, 330 520, 470 400 S 700 230, 820 250 S 1050 420, 1260 380"/>
    <path d="M-50 600 C 190 550, 320 480, 460 365 S 690 195, 820 215 S 1050 380, 1260 345"/>
    <path d="M-50 560 C 180 510, 310 440, 450 330 S 680 160, 820 180 S 1050 340, 1260 310"/>
    <path d="M-50 520 C 170 470, 300 400, 440 295 S 670 125, 820 145 S 1050 300, 1260 275"/>
    <path d="M-50 480 C 160 430, 290 360, 430 260 S 660 90, 820 110 S 1050 260, 1260 240"/>
    <path d="M-50 440 C 150 390, 280 320, 420 225 S 650 55, 820 75 S 1050 220, 1260 205"/>
    <path d="M200 380 C 300 320, 380 230, 520 170 S 700 90, 820 110"/>
    <path d="M300 340 C 380 290, 450 220, 560 175 S 700 120, 790 135"/>
    <path d="M-50 690 C 220 650, 400 600, 560 500 S 860 330, 1260 450"/>
  </svg>
  <div class="bar">
    <a class="name" href="#top">Danilo Bonometti</a>
    <div class="lang" role="group" aria-label="Lingua / Language">
      <button type="button" data-set="it" aria-pressed="true">IT</button>
      <button type="button" data-set="en" aria-pressed="false">EN</button>
    </div>
  </div>
  <div class="inner" id="top">
    <p class="series" data-l="it">Action Tricolore · Thriller militari</p>
    <p class="series" data-l="en">Action Tricolore · Military thrillers</p>
    <h1 data-l="it">Missioni impossibili.<span>Montagne ostili.</span>Sopravvivere non è garantito.</h1>
    <h1 data-l="en">Impossible missions.<span>Hostile mountains.</span>Survival is not guaranteed.</h1>
    <p class="lead" data-l="it">Operatori italiani altamente addestrati, quote estreme, tensione fino all’ultima pagina.</p>
    <p class="lead" data-l="en">Highly trained Italian operators, extreme altitude, tension to the last page.</p>
    <a class="btn" href="#libri" data-l="it">Scopri i libri</a>
    <a class="btn" href="#books" data-l="en">See the books</a>
  </div>
</header>

<section class="endorse">
  <div class="wrap">
    <blockquote data-l="it">
      <p class="big">«C’è un nuovo sceriffo nel thriller militare: Danilo Bonometti.»</p>
      <cite>Payne Harrison</cite>
    </blockquote>
    <blockquote data-l="en">
      <p class="big">“There’s a new sheriff in town in military thrillers.”</p>
      <cite>Payne Harrison</cite>
    </blockquote>
    <ul class="snips" data-l="it">
      <li>Storia ben costruita e ambientazione molto realistica.</li>
      <li>Azione continua e coinvolgente fino alla fine.</li>
    </ul>
    <ul class="snips" data-l="en">
      <li>Well-structured story with strong realism.</li>
      <li>Engaging action from start to finish.</li>
    </ul>
  </div>
</section>

<section id="libri">
  <div class="wrap">
    <h2 data-l="it" id="books-it">I miei thriller</h2>
    <h2 data-l="en" id="books">My thrillers</h2>

    <div class="books" data-l="it">
      <article class="book">
        <img src="https://i.imgur.com/LLk2xv1.jpeg" alt="Copertina di Quota 3000 – Scontro tra le rocce" loading="lazy">
        <h3>Quota 3000 – Scontro tra le rocce</h3>
        <p class="meta">Action Tricolore</p>
        <a class="btn" href="https://amzn.eu/d/0dI3x2wD" rel="noopener">Acquista su Amazon</a>
        <!-- Aggiungi qui una sinossi di 3-4 righe -->
      </article>
      <article class="book">
        <img src="https://i.imgur.com/C8pXDwC.jpeg" alt="Copertina di L’ombra del predatore" loading="lazy">
        <h3>L’ombra del predatore</h3>
        <p class="meta">Action Tricolore</p>
        <a class="btn" href="https://amzn.eu/d/01ST1DQa" rel="noopener">Acquista su Amazon</a>
      </article>
    </div>

    <div class="books" data-l="en">
      <article class="book">
        <img src="https://i.imgur.com/diVeXge.jpeg" alt="Cover of Altitude 10,000FT" loading="lazy">
        <h3>Altitude 10,000FT</h3>
        <p class="meta">Action Tricolore</p>
        <a class="btn" href="https://a.co/d/02W4gjlu" rel="noopener">Buy on Amazon</a>
      </article>
      <article class="book">
        <img src="https://i.imgur.com/7OCBSFm.jpeg" alt="Cover of The Shadow of the Predator" loading="lazy">
        <h3>The Shadow of the Predator</h3>
        <p class="meta">Action Tricolore</p>
        <a class="btn" href="https://a.co/d/052qjtIE" rel="noopener">Buy on Amazon</a>
      </article>
    </div>
  </div>
</section>

<section class="video-sec">
  <div class="wrap">
    <h2 data-l="it">Guarda l’azione</h2>
    <h2 data-l="en">Watch the action</h2>
    <div class="videos">
      <iframe src="https://www.youtube.com/embed/WuZVreNsIP4" title="Video 1" loading="lazy" allowfullscreen></iframe>
      <iframe src="https://www.youtube.com/embed/F44s3FMVpAs" title="Video 2" loading="lazy" allowfullscreen></iframe>
    </div>
  </div>
</section>

<section>
  <div class="wrap author">
    <div>
      <h2 data-l="it">L’autore</h2>
      <h2 data-l="en">About the author</h2>
      <p data-l="it">Danilo Bonometti è autore di thriller militari appartenenti alla collana Action Tricolore, ambientati tra montagne estreme e operazioni speciali. I protagonisti sono operatori italiani altamente addestrati, impegnati in missioni ad alto rischio. Le sue storie puntano su realismo, tensione e immersione totale.</p>
      <p data-l="en">Danilo Bonometti writes military thrillers within the Action Tricolore series, featuring elite Italian operators in extreme mountain missions. His stories focus on realism, tension and immersive high-risk scenarios.</p>
    </div>
    <img class="portrait" src="https://i.imgur.com/fE0M4Is.jpeg" alt="Danilo Bonometti" loading="lazy">
  </div>
</section>

<footer>
  <div class="wrap">
    <span>© <span id="y">2026</span> Danilo Bonometti</span>
    <span data-l="it">Tutti i diritti riservati</span>
    <span data-l="en">All rights reserved</span>
  </div>
</footer>

<script>
  (function () {
    var buttons = document.querySelectorAll('[data-set]');
    function setLang(l) {
      document.documentElement.lang = l;
      buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.set === l)); });
      try { localStorage.setItem('lang', l); } catch (e) {}
    }
    buttons.forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.set); }); });
    var saved = null;
    try { saved = localStorage.getItem('lang'); } catch (e) {}
    if (!saved) saved = (navigator.language || 'it').slice(0, 2) === 'it' ? 'it' : 'en';
    setLang(saved);
    document.getElementById('y').textContent = new Date().getFullYear();
  })();
</script>
</body>
</html>
"""


@app.route("/")
def home():
    return PAGE


if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
