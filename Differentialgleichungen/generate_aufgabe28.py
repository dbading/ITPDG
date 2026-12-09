"""Erzeugt die eigenständige HTML-Seite für Tutorium 8, Aufgabe 28."""

import argparse
from pathlib import Path


PAGE = r"""<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Logistisches Wachstum aus Tutorium 8, Aufgabe 28, interaktiv erkunden.">
  <title>Logistisches Wachstum | Mathematik interaktiv</title>
  <script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>
  <style>
    * { box-sizing: border-box; }
    :root {
      color-scheme: light;
      --ink: #16233c;
      --muted: #526278;
      --line: #e3e8ef;
      --blue: #355ed7;
      --green: #157467;
      --paper: #f8fafc;
    }
    body {
      margin: 0;
      color: var(--ink);
      background: var(--paper);
      font: 1rem/1.55 Inter, ui-sans-serif, system-ui, sans-serif;
    }
    .shell { width: min(100% - 36px, 992px); margin-inline: auto; }
    .nav { background: white; border-bottom: 1px solid var(--line); }
    .nav .shell {
      min-height: 72px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
    }
    .nav a { color: inherit; text-decoration: none; }
    .brand { font-weight: 750; letter-spacing: -.03em; }
    .brand span, .eyebrow, a:hover { color: var(--blue); }
    .hero { padding-block: 48px 20px; }
    .eyebrow {
      margin: 0;
      font-size: .79rem;
      font-weight: 750;
      letter-spacing: .12em;
      text-transform: uppercase;
    }
    h1 { font-size: clamp(2.15rem, 6vw, 3.65rem); line-height: 1.08; letter-spacing: -.045em; margin: 10px 0 14px; }
    h2 { font-size: 1.08rem; margin: 0 0 10px; }
    p { margin: 0; }
    .task { margin-bottom: 24px; }
    .task p, .task ol, .explanation p { max-width: 74ch; }
    .task ol, details ol { padding-left: 22px; }
    .equation { overflow-x: auto; }
    .lab, details { background: white; border: 1px solid var(--line); border-radius: 20px; }
    .settings {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 14px 28px;
      padding: 18px 22px;
      border-bottom: 1px solid var(--line);
    }
    .control label { display: flex; justify-content: space-between; gap: 8px; align-items: baseline; }
    output, .readout { font-variant-numeric: tabular-nums; }
    output { color: var(--blue); font-weight: 680; white-space: nowrap; }
    input[type="range"] { display: block; width: 100%; margin: 0; height: 32px; accent-color: var(--blue); }
    .charts { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr); gap: 22px; padding: 20px 22px; }
    figure { min-width: 0; margin: 0; }
    canvas { display: block; width: 100%; height: 238px; }
    figcaption { display: flex; flex-wrap: wrap; gap: 4px 16px; color: var(--muted); font-size: .85rem; }
    .legend { display: inline-flex; gap: 6px; align-items: baseline; }
    .legend::before { content: ""; display: inline-block; width: 16px; border-top: 2px solid var(--blue); }
    .capacity::before { border-top: 2px dashed var(--muted); }
    .growth::before { border-color: var(--green); }
    .middle::before { border-top: 2px dashed var(--muted); }
    .playback {
      display: grid;
      grid-template-columns: auto minmax(0, 1fr);
      gap: 12px 20px;
      padding: 14px 22px 18px;
      border-top: 1px solid var(--line);
      align-items: center;
    }
    .buttons { display: flex; gap: 8px; }
    button {
      font: inherit;
      font-weight: 650;
      padding: 8px 13px;
      border: 1px solid var(--line);
      border-radius: 9px;
      color: var(--ink);
      background: white;
      cursor: pointer;
    }
    #play { min-width: 104px; background: var(--blue); border-color: var(--blue); color: white; }
    button:hover { border-color: var(--blue); }
    :focus-visible { outline: 3px solid var(--blue); outline-offset: 3px; }
    .readout { grid-column: 1 / -1; display: flex; flex-wrap: wrap; gap: 4px 24px; color: var(--muted); }
    .readout strong { color: var(--ink); }
    .explanation { margin-top: 24px; }
    .explanation p + p { margin-top: 8px; }
    details { margin: 15px 0 34px; padding: 14px 20px; }
    summary { font-weight: 680; cursor: pointer; }
    details li + li { margin-top: 7px; }
    .sr-only {
      position: absolute;
      width: 1px;
      height: 1px;
      padding: 0;
      margin: -1px;
      overflow: hidden;
      clip-path: inset(50%);
      white-space: nowrap;
    }
    @media (max-width: 740px) {
      .charts { grid-template-columns: 1fr; }
      .settings { grid-template-columns: 1fr; gap: 5px; }
    }
    @media (max-width: 430px) {
      .hero { padding-top: 32px; }
      .settings, .charts, .playback { padding-inline: 14px; }
      .playback { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <header class="nav">
    <div class="shell">
      <a class="brand" href="../index.html">d<span>.</span>bading</a>
      <a href="../index.html#tutorien">← Tutoriumsaufgaben</a>
    </div>
  </header>

  <main class="shell">
    <header class="hero">
      <p class="eyebrow">Tutorium 8 · Aufgabe 28</p>
      <h1>Logistisches Wachstum</h1>
    </header>

    <section class="task" aria-labelledby="task-title">
      <h2 id="task-title">Aufgabenstellung</h2>
      <p>Bei begrenzten Ressourcen beschreibt die logistische Gleichung den Bestand \(P(t)\) einer Population zum Zeitpunkt \(t\).</p>
      <div class="equation">
        \[
          P'(t) = \frac{a}{b}\,P(t)\bigl(b - P(t)\bigr), \qquad P(0) = c,
        \]
      </div>
      <p>wobei \(a &gt; 0\) und \(0 &lt; c &lt; b\). Beantworte zuerst diese Fragen, ohne die Differentialgleichung explizit zu lösen.</p>
      <ol type="a">
        <li>Zwischen welchen Werten bewegt sich die Populationsgröße \(P(t)\)?</li>
        <li>Ist \(P(t)\) monoton wachsend?</li>
        <li>Gegen welchen Wert strebt \(P(t)\) für \(t \to \infty\)?</li>
      </ol>
      <p>Löse anschließend das Anfangswertproblem rechnerisch.</p>
    </section>

    <section class="lab" aria-label="Interaktive Simulation">
      <div class="settings">
        <div class="control">
          <label for="rate"><span>Wachstumsparameter \(a\)</span> <output for="rate" id="rate-value">0,60</output></label>
          <input id="rate" type="range" min="0.1" max="1.5" step="0.01" value="0.6">
        </div>
        <div class="control">
          <label for="capacity"><span>Kapazitätsgrenze \(b\)</span> <output for="capacity" id="capacity-value">100</output></label>
          <input id="capacity" type="range" min="20" max="300" step="1" value="100">
        </div>
        <div class="control">
          <label for="initial"><span>Startbestand \(c\)</span> <output for="initial" id="initial-value">10</output></label>
          <input id="initial" type="range" min="1" max="99" step="1" value="10">
        </div>
      </div>

      <div class="charts">
        <figure>
          <h2>Population im Zeitverlauf</h2>
          <canvas id="population-chart" role="img" aria-label="Population P in Abhängigkeit von der Zeit t. Die Lösung startet bei c und nähert sich der Kapazitätsgrenze b."></canvas>
          <figcaption>
            <span class="legend"><span>Lösung \(P(t)\)</span></span>
            <span class="legend capacity"><span>Kapazitätsgrenze \(b\)</span></span>
          </figcaption>
        </figure>
        <figure>
          <h2>Wachstumsrate nach Bestand</h2>
          <canvas id="growth-chart" role="img" aria-label="Wachstumsrate P′ in Abhängigkeit vom Bestand P. Sie ist bei P gleich b durch zwei maximal und bei null und b gleich null."></canvas>
          <figcaption>
            <span class="legend growth"><span>Wachstumsrate \(P'\)</span></span>
            <span class="legend middle"><span>Maximum bei \(P = b/2\)</span></span>
          </figcaption>
        </figure>
      </div>

      <div class="playback">
        <div class="buttons">
          <button type="button" id="play">Abspielen</button>
          <button type="button" id="restart">Zum Start</button>
        </div>
        <div class="control">
          <label for="time"><span>Zeit \(t\)</span> <output for="time" id="time-value" aria-live="off">0,00</output></label>
          <input id="time" type="range" min="0" max="30" step="0.05" value="0">
        </div>
        <div class="readout">
          <span>Bestand \(P(t)\) <strong id="population-value">10,00</strong></span>
          <span>Wachstumsrate \(P'(t)\) <strong id="growth-value">5,40</strong></span>
        </div>
        <p id="announcement" class="sr-only" aria-live="polite"></p>
      </div>
    </section>

    <section class="explanation" aria-labelledby="explanation-title">
      <h2 id="explanation-title">Was zeigt die Animation?</h2>
      <p>Beim Abspielen wandern beide Markierungen mit der Zeit \(t\). Das erste Diagramm zeigt, wie der Bestand bei \(P(0)=c\) startet und sich der gestrichelten Kapazitätsgrenze \(b\) nähert. Ein größeres \(a\) beschleunigt diese Annäherung.</p>
      <p>Das zweite Diagramm zeigt zum selben Bestand \(P(t)\) die momentane Wachstumsrate \(P'(t)\). Sie ist bei halber Kapazität \(P=b/2\) am größten und fällt nahe \(b\) gegen null. Der Bestand wächst dort also nur noch langsam.</p>
    </section>

    <details>
      <summary>Lösung zu Aufgabe 28</summary>
      <ol type="a">
        <li>Die konstanten Lösungen \(P=0\) und \(P=b\) begrenzen die Kurve. Wegen der Eindeutigkeit gilt für \(0&lt;c&lt;b\) auf dem gesamten Definitionsbereich auch \(0&lt;P(t)&lt;b\).</li>
        <li>Für \(0&lt;P(t)&lt;b\) gilt \(P'(t)&gt;0\). Der Bestand wächst streng monoton. Die Wachstumsrate erreicht bei \(P=b/2\) ihr Maximum. Startet die Population oberhalb davon, sinkt ihre Wachstumsrate von Anfang an.</li>
        <li>Die Lösung ist wachsend und nach oben beschränkt, hat also einen Grenzwert \(L \in [c,b]\). Wäre \(L&lt;b\), würde \(P'(t)\) gegen \(\frac{a}{b}\,L(b-L)&gt;0\) streben. Die Lösung würde dann auf Dauer mindestens mit einer festen positiven Rate wachsen. Daher gilt \(\lim_{t\to\infty} P(t)=b\).</li>
      </ol>
      <p>Trennung der Variablen und Integration ergeben</p>
      <div class="equation">
        \[
          \ln\!\frac{P(t)}{b-P(t)} - \ln\!\frac{c}{b-c} = at.
        \]
      </div>
      <p>Auflösen nach \(P(t)\) liefert die Lösung für alle \(t \in \mathbb{R}\).</p>
      <div class="equation">
        \[
          P(t) = \frac{b}{1+\frac{b-c}{c}\,e^{-at}}.
        \]
      </div>
    </details>
    <noscript><p>Für die Animation muss JavaScript aktiviert sein.</p></noscript>
  </main>

  <script>
    const byId = id => document.getElementById(id);
    const rate = byId("rate");
    const capacity = byId("capacity");
    const initial = byId("initial");
    const time = byId("time");
    const play = byId("play");
    const populationChart = byId("population-chart");
    const growthChart = byId("growth-chart");
    const palette = getComputedStyle(document.documentElement);
    const ink = palette.getPropertyValue("--muted").trim();
    const grid = palette.getPropertyValue("--line").trim();
    const blue = palette.getPropertyValue("--blue").trim();
    const green = palette.getPropertyValue("--green").trim();
    const decimal = new Intl.NumberFormat("de-DE", {
      minimumFractionDigits: 2, maximumFractionDigits: 2
    });
    const tickFormat = new Intl.NumberFormat("de-DE", { maximumFractionDigits: 2 });
    const endTime = Number(time.max);
    let frame = null;
    let previousTimestamp = null;
    let playbackTime = 0;

    function populationAt(t, a, b, c) {
      return b / (1 + (b - c) / c * Math.exp(-a * t));
    }

    function growthAt(p, a, b) {
      return a * p * ((b - p) / b);
    }

    function plot(canvas, xMax, yMax, xLabel, yLabel, xTicks, yTicks) {
      const width = canvas.clientWidth;
      const height = canvas.clientHeight;
      const scale = window.devicePixelRatio || 1;
      const pixelWidth = Math.round(width * scale);
      const pixelHeight = Math.round(height * scale);
      if (canvas.width !== pixelWidth) canvas.width = pixelWidth;
      if (canvas.height !== pixelHeight) canvas.height = pixelHeight;
      const ctx = canvas.getContext("2d");
      ctx.setTransform(scale, 0, 0, scale, 0, 0);
      ctx.clearRect(0, 0, width, height);

      const left = 43;
      const right = width - 18;
      const top = 23;
      const bottom = height - 33;
      const x = value => left + value / xMax * (right - left);
      const y = value => bottom - value / yMax * (bottom - top);

      function line(x1, y1, x2, y2, color, dashed = false) {
        ctx.beginPath();
        ctx.strokeStyle = color;
        ctx.lineWidth = 1;
        ctx.setLineDash(dashed ? [5, 4] : []);
        ctx.moveTo(x1, y1);
        ctx.lineTo(x2, y2);
        ctx.stroke();
        ctx.setLineDash([]);
      }

      ctx.fillStyle = ink;
      ctx.font = "12px system-ui, sans-serif";
      ctx.textAlign = "right";
      for (const tick of yTicks) {
        line(left, y(tick), right, y(tick), grid);
        ctx.fillText(tickFormat.format(tick), left - 7, y(tick) + 4);
      }
      ctx.textAlign = "center";
      for (const tick of xTicks) {
        line(x(tick), top, x(tick), bottom, grid);
        ctx.fillText(tickFormat.format(tick), x(tick), bottom + 17);
      }
      line(left, top, left, bottom, ink);
      line(left, bottom, right, bottom, ink);
      ctx.textAlign = "left";
      ctx.fillText(yLabel, left, 13);
      ctx.textAlign = "right";
      ctx.fillText(xLabel, right, height - 1);

      function curve(fn, color) {
        ctx.beginPath();
        ctx.strokeStyle = color;
        ctx.lineWidth = 2.5;
        for (let i = 0; i <= 160; i += 1) {
          const value = xMax * i / 160;
          if (i === 0) ctx.moveTo(x(value), y(fn(value)));
          else ctx.lineTo(x(value), y(fn(value)));
        }
        ctx.stroke();
      }

      function marker(xValue, yValue, color) {
        ctx.beginPath();
        ctx.fillStyle = color;
        ctx.strokeStyle = "white";
        ctx.lineWidth = 2;
        ctx.arc(x(xValue), y(yValue), 6, 0, 2 * Math.PI);
        ctx.fill();
        ctx.stroke();
      }

      return { x, y, line, curve, marker };
    }

    function update() {
      const a = rate.valueAsNumber;
      const b = capacity.valueAsNumber;
      const c = initial.valueAsNumber;
      const t = time.valueAsNumber;
      const p = populationAt(t, a, b, c);
      const growth = growthAt(p, a, b);

      byId("rate-value").value = decimal.format(a);
      byId("capacity-value").value = b;
      byId("initial-value").value = c;
      byId("time-value").value = decimal.format(t);
      byId("population-value").textContent = decimal.format(p);
      byId("growth-value").textContent = decimal.format(growth);

      const population = plot(populationChart, endTime, b * 1.12, "t", "P(t)",
        [0, 5, 10, 15, 20, 25, 30], [0, b / 4, b / 2, 3 * b / 4, b]);
      population.line(population.x(0), population.y(b), population.x(endTime), population.y(b), ink, true);
      population.line(population.x(t), population.y(0), population.x(t), population.y(p), blue, true);
      population.curve(value => populationAt(value, a, b, c), blue);
      population.marker(0, c, blue);
      population.marker(t, p, blue);

      const maximumGrowth = a * b / 4;
      const rates = plot(growthChart, b, maximumGrowth * 1.12, "P", "P′",
        [0, b / 4, b / 2, 3 * b / 4, b], [0, maximumGrowth / 2, maximumGrowth]);
      rates.line(rates.x(b / 2), rates.y(0), rates.x(b / 2), rates.y(maximumGrowth), ink, true);
      rates.curve(value => growthAt(value, a, b), green);
      rates.marker(p, growth, green);
    }

    function announce() {
      byId("announcement").textContent = `Zeit ${byId("time-value").value}. Bestand ${byId("population-value").textContent}. Wachstumsrate ${byId("growth-value").textContent}.`;
    }

    function pause() {
      if (frame !== null) cancelAnimationFrame(frame);
      frame = null;
      previousTimestamp = null;
      play.textContent = "Abspielen";
    }

    function animate(timestamp) {
      if (previousTimestamp !== null) {
        playbackTime += (timestamp - previousTimestamp) / 1000 * 3;
      }
      previousTimestamp = timestamp;
      time.value = Math.min(endTime, playbackTime);
      update();
      if (playbackTime >= endTime) {
        pause();
        announce();
        return;
      }
      frame = requestAnimationFrame(animate);
    }

    play.addEventListener("click", () => {
      if (frame !== null) {
        pause();
        announce();
        return;
      }
      if (time.valueAsNumber >= endTime) time.value = 0;
      playbackTime = time.valueAsNumber;
      play.textContent = "Pause";
      frame = requestAnimationFrame(animate);
    });

    byId("restart").addEventListener("click", () => {
      pause();
      time.value = 0;
      update();
      announce();
    });

    capacity.addEventListener("input", () => {
      // Der Startbestand bleibt auch beim Absenken der Kapazität unter b.
      initial.max = capacity.valueAsNumber - 1;
    });
    time.addEventListener("input", pause);
    for (const input of [rate, capacity, initial, time]) {
      input.addEventListener("input", update);
      input.addEventListener("change", announce);
    }

    const resize = new ResizeObserver(update);
    resize.observe(populationChart);
    resize.observe(growthChart);
    update();
  </script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("aufgabe28.html"),
        help="Pfad der Ausgabedatei (Standard: aufgabe28.html neben dem Skript)",
    )
    output = parser.parse_args().output
    output.write_text(PAGE, encoding="utf-8")
    print(output.resolve())


if __name__ == "__main__":
    main()
