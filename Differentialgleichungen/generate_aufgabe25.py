"""Erzeugt die eigenständige HTML-Seite zu Aufgabe 25 aus Tutorium 7."""

import argparse
from pathlib import Path


PAGE = """<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Tutorium 7, Aufgabe 25: Die Bilanzgleichung für Cäsium-137 und ihr stabiles Gleichgewicht interaktiv erkunden.">
  <title>Zufuhr und Zerfall · Interaktive Mathematik</title>
  <style>
    :root {
      color-scheme: light;
      --ink: #1b293b;
      --muted: #526278;
      --accent: #315fd4;
      --line: #dfe6ee;
      --bg: #f7f9fc;
      --panel: #fff;
      --inflow: #147461;
      --decay: #a74b29;
      --equilibrium: #795496;
    }
    *, *::before, *::after { box-sizing: border-box; }
    body {
      margin: 0;
      font: 1rem/1.65 Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      color: var(--ink);
      background: var(--bg);
    }
    .shell { width: min(1140px, calc(100% - 48px)); margin-inline: auto; }
    header { padding: 58px 0 46px; border-bottom: 1px solid var(--line); background: linear-gradient(145deg, #fff 18%, #eef4ff); }
    .eyebrow { margin: 0; color: var(--accent); font-size: .88rem; font-weight: 750; letter-spacing: .12em; text-transform: uppercase; }
    h1, h2, h3 { line-height: 1.2; letter-spacing: -.03em; }
    h1 { font-size: clamp(2.4rem, 5vw, 4.25rem); margin: 12px 0 16px; }
    h2 { font-size: clamp(1.7rem, 3.5vw, 2.45rem); margin: 0 0 12px; }
    h3 { font-size: 1.15rem; margin: 0 0 12px; }
    .intro, .section-intro { max-width: 760px; color: var(--muted); margin: 0; }
    .intro { font-size: 1.1rem; }
    nav, .presets { display: flex; flex-wrap: wrap; gap: 8px; }
    nav { margin-top: 24px; }
    nav a, button {
      font: inherit;
      font-size: .9rem;
      padding: 6px 13px;
      border: 1px solid var(--line);
      border-radius: 999px;
      background: var(--panel);
      text-decoration: none;
      color: var(--ink);
      cursor: pointer;
    }
    nav a:hover, button:hover { border-color: var(--accent); color: var(--accent); }
    :focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
    main { padding: 38px 0 56px; }
    section + section { margin-top: 48px; }
    .panel {
      min-width: 0;
      border: 1px solid var(--line);
      border-radius: 18px;
      background: var(--panel);
      box-shadow: 0 12px 40px rgb(36 52 73 / 6%);
    }
    .lab { display: grid; grid-template-columns: minmax(0, 1fr) minmax(235px, 30%); margin-top: 20px; }
    .experiment, .controls, .balance, details { padding: 22px; }
    .controls { border-left: 1px solid var(--line); }
    .control + .control { margin-top: 12px; }
    .control label, .bar-label { display: flex; justify-content: space-between; gap: 8px; align-items: baseline; }
    output, .readout { font-variant-numeric: tabular-nums; }
    .control output { color: var(--accent); font-weight: 650; white-space: nowrap; }
    input[type="range"] { display: block; width: 100%; margin: 4px 0 0; min-height: 25px; accent-color: var(--accent); cursor: pointer; }
    .presets { margin: 16px 0 0; }
    figure { margin: 0; }
    canvas { display: block; width: 100%; height: clamp(230px, 35vw, 340px); }
    figcaption { display: flex; flex-wrap: wrap; gap: 4px 18px; margin-top: 8px; color: var(--muted); font-size: .9rem; }
    .key { display: inline-flex; align-items: center; gap: 7px; }
    .key::before { content: ""; display: inline-block; width: 20px; border-top: 3px solid var(--accent); }
    .key.equilibrium::before { border-top: 2px dashed var(--equilibrium); }
    .key.interval::before { border-top: 3px solid var(--decay); }
    .status { margin: 16px 0 0; padding: 10px 13px; border-radius: 9px; background: #edf3ff; }
    .balance-grid { display: grid; grid-template-columns: minmax(0, .9fr) minmax(0, 1.1fr); align-items: start; gap: 20px; margin-top: 20px; }
    .balance > p { margin: 0 0 12px; }
    .bar-label { margin-top: 12px; }
    .track { height: 9px; border-radius: 99px; background: #eef2f7; overflow: hidden; }
    .bar { width: 0; height: 100%; border-radius: inherit; background: var(--inflow); }
    .bar.decay { background: var(--decay); }
    .readout { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 6px 12px; margin: 16px 0 0; font-size: .92rem; }
    .readout dt, .readout dd { margin: 0; }
    .readout dd { font-weight: 700; text-align: right; white-space: nowrap; }
    .math-note {
      margin: 12px 0;
      padding: 10px 14px;
      border-left: 3px solid var(--accent);
      border-radius: 0 10px 10px 0;
      background: #edf3ff;
      overflow-wrap: anywhere;
      font: 1.13rem/1.6 Georgia, "Times New Roman", serif;
    }
    sup, sub { line-height: 0; }
    summary { cursor: pointer; font-weight: 700; }
    details + details { margin-top: 12px; }
    details p:last-child { margin-bottom: 0; }
    .derivation { max-width: 850px; }
    .section-intro + details { margin-top: 18px; }
    @media (max-width: 760px) {
      .lab, .balance-grid { grid-template-columns: minmax(0, 1fr); }
      .controls { border-left: 0; border-top: 1px solid var(--line); }
    }
    @media (max-width: 520px) {
      .shell { width: calc(100% - 28px); }
      header { padding: 38px 0 30px; }
      main { padding-top: 30px; }
      .experiment, .controls, .balance, details { padding: 14px; }
    }
  </style>
</head>
<body>
  <header>
    <div class="shell">
      <p class="eyebrow">Interaktive Mathematik · Tutorium 7 · Aufgabe 25</p>
      <h1>Zufuhr und Zerfall</h1>
      <p class="intro">Cäsium-137 gelangt mit konstanter Rate in die Atmosphäre und zerfällt dort. Wann wächst die vorhandene Menge, wann sinkt sie und welcher Vorrat stellt sich langfristig ein?</p>
      <nav aria-label="Abschnitte">
        <a href="../index.html#tutorien">← Tutoriumsaufgaben</a>
        <a href="#experiment">Experiment</a>
        <a href="#bilanz">Bilanz im Zeitintervall</a>
        <a href="#herleitung">Herleitung</a>
      </nav>
    </div>
  </header>

  <main class="shell">
    <section id="experiment" aria-labelledby="experiment-title">
      <h2 id="experiment-title">Wie verändert sich die Cäsiummenge?</h2>
      <p class="section-intro">Probiere zuerst die drei Startfälle aus. Verschiebe dann den Zeitpunkt <i>t</i> und vergleiche die Zufuhr mit dem Zerfall. Die Regler verwenden beispielhafte Modellwerte in Gramm (g) und Zeiteinheiten (ZE).</p>
      <noscript><p>Für die Regler und das Diagramm muss JavaScript aktiviert sein. Die Herleitung steht weiter unten.</p></noscript>
      <div class="lab panel">
        <div class="experiment">
          <figure aria-labelledby="chart-legend">
            <canvas id="chart" role="img" aria-label="Zeitverlauf der Cäsiummenge"></canvas>
            <figcaption id="chart-legend">
              <span class="key"><span>Menge <i>u(t)</i></span></span>
              <span class="key equilibrium"><span>Gleichgewicht <i>u*</i></span></span>
              <span class="key interval"><span>Sekante im Intervall Δ<i>t</i></span></span>
            </figcaption>
          </figure>
          <p class="status" id="status" aria-live="polite"></p>
        </div>
        <div class="controls">
          <h3>Modell einstellen</h3>
          <div class="control">
            <label for="beta"><span>Zufuhrrate β</span> <output id="beta-value" for="beta"></output></label>
            <input id="beta" type="range" min="0" max="10" step=".1" value="2">
          </div>
          <div class="control">
            <label for="lambda"><span>Zerfallskonstante λ</span> <output id="lambda-value" for="lambda"></output></label>
            <input id="lambda" type="range" min=".2" max="1.5" step=".05" value=".5">
          </div>
          <div class="control">
            <label for="initial"><span>Anfangsmenge <i>u</i>(0)</span> <output id="initial-value" for="initial"></output></label>
            <input id="initial" type="range" min="0" max="80" step="any" value="0">
          </div>
          <div class="control">
            <label for="time"><span>Zeitpunkt <i>t</i></span> <output id="time-value" for="time"></output></label>
            <input id="time" type="range" min="0" max="18" step=".1" value="1">
          </div>
          <div class="control">
            <label for="step"><span>Intervalllänge Δ<i>t</i></span> <output id="step-value" for="step"></output></label>
            <input id="step" type="range" min=".05" max=".65" step=".05" value=".5">
          </div>
          <div class="presets" role="group" aria-label="Startfälle mit Zufuhr">
            <button type="button" data-start="below">Unterhalb</button>
            <button type="button" data-start="equal">Im Gleichgewicht</button>
            <button type="button" data-start="above">Oberhalb</button>
            <button type="button" id="reset">Zurücksetzen</button>
          </div>
        </div>
      </div>
    </section>

    <section id="bilanz" aria-labelledby="balance-title">
      <h2 id="balance-title">Bilanz im Zeitintervall</h2>
      <p class="section-intro">Verkleinere Δ<i>t</i>. Wie nähert sich die mittlere Änderungsrate der momentanen Steigung <i>u′(t)</i>?</p>
      <div class="balance-grid">
        <div class="panel balance">
          <h3>Zwischen <span id="interval-start"></span> und <span id="interval-end"></span> ZE</h3>
          <div class="bar-label"><span>Zufuhr βΔ<i>t</i></span><strong id="gain"></strong></div>
          <div class="track" aria-hidden="true"><div class="bar" id="gain-bar"></div></div>
          <div class="bar-label"><span>Zerfall λ<i>u(t)</i>Δ<i>t</i> (Näherung)</span><strong id="loss"></strong></div>
          <div class="track" aria-hidden="true"><div class="bar decay" id="loss-bar"></div></div>
          <dl class="readout">
            <dt>Änderung aus der Bilanznäherung</dt><dd id="estimate"></dd>
            <dt>Exakte Änderung Δ<i>u(t)</i></dt><dd id="actual"></dd>
          </dl>
        </div>
        <div class="panel balance">
          <h3>Von der Sekante zur Steigung</h3>
          <p>Die orange Sekante verbindet <i>u(t)</i> und <i>u(t + Δt)</i>. Ihre Steigung ist die mittlere Änderungsrate im gewählten Intervall.</p>
          <dl class="readout">
            <dt>Mittlere Rate Δ<i>u(t)</i> / Δ<i>t</i></dt><dd id="secant"></dd>
            <dt>Momentane Rate <i>u′(t)</i></dt><dd id="derivative"></dd>
            <dt>Betrag des Unterschieds</dt><dd id="rate-error"></dd>
          </dl>
        </div>
      </div>
    </section>

    <section id="herleitung" class="derivation" aria-labelledby="derivation-title">
      <h2 id="derivation-title">Herleitung</h2>
      <p class="section-intro">Überlege zuerst, wie die beiden Prozesse von der vorhandenen Menge abhängen. Klappe dann die Rechenschritte auf.</p>
      <details class="panel">
        <summary>Wie entsteht die Differentialgleichung?</summary>
        <p>In der Zeit Δ<i>t</i> kommen βΔ<i>t</i> hinzu. Vom Bestand <i>u(t)</i> zerfällt in dieser Zeit ungefähr der Anteil λΔ<i>t</i>. Für ein kleines Intervall ergibt sich deshalb</p>
        <p class="math-note">Δ<i>u(t)</i> = <i>u(t + Δt)</i> − <i>u(t)</i> ≈ βΔ<i>t</i> − λ<i>u(t)</i>Δ<i>t</i>.</p>
        <p>Teile durch Δ<i>t</i> und lasse Δ<i>t</i> gegen null gehen. Der Differenzenquotient konvergiert gegen die Ableitung und der Fehler der Näherung der Änderungsrate verschwindet.</p>
        <p class="math-note"><i>u′(t)</i> = β − λ<i>u(t)</i>.</p>
      </details>
      <details class="panel">
        <summary>Warum ist der Vorrat stabil?</summary>
        <p>Im Gleichgewicht gilt <i>u′(t)</i> = 0, also <i>u*</i> = β/λ. Unterhalb davon überwiegt die Zufuhr und die Menge steigt. Oberhalb davon überwiegt der Zerfall und die Menge sinkt.</p>
        <p>Die homogene Gleichung hat die Lösung <i>C</i> e<sup>−λ<i>t</i></sup>. Mit dem Ansatz <i>u(t)</i> = <i>C(t)</i> e<sup>−λ<i>t</i></sup> folgt <i>C′(t)</i> = β e<sup>λ<i>t</i></sup>. Integrieren und den Anfangswert einsetzen liefert</p>
        <p class="math-note"><i>u(t)</i> = <i>u*</i> + (<i>u</i>(0) − <i>u*</i>) e<sup>−λ<i>t</i></sup>.</p>
        <p>Der Abstand zum Gleichgewicht schrumpft um den Faktor e<sup>−λ<i>t</i></sup>. Für λ &gt; 0 geht dieser Faktor gegen null. Damit nähert sich jeder Anfangswert dem gleichen stabilen Vorrat β/λ.</p>
      </details>
    </section>
  </main>

  <script>
    "use strict";

    const byId = (id) => document.getElementById(id);
    const controls = [...document.querySelectorAll("input[type=range]")];
    const number = new Intl.NumberFormat("de-DE", { maximumFractionDigits: 2 });
    const format = (value) => number.format(Math.abs(value) < .005 ? 0 : value);
    const detailFormat = new Intl.NumberFormat("de-DE", { maximumFractionDigits: 4 });
    const smallFormat = new Intl.NumberFormat("de-DE", { notation: "scientific", maximumFractionDigits: 2 });
    function formatDifference(value) {
      if (value !== 0 && Math.abs(value) < .00005) {
        return smallFormat.format(value);
      }
      return detailFormat.format(value);
    }

    const canvas = byId("chart");
    const context = canvas.getContext("2d");
    const colors = {
      ink: "#526278",
      grid: "#e5ebf3",
      solution: "#315fd4",
      equilibrium: "#795496",
      interval: "#a74b29"
    };
    const horizon = 20;

    function readModel() {
      const [beta, lambda, initial, time, step] = controls.map((input) => input.valueAsNumber);
      const equilibrium = beta / lambda;
      const offset = initial - equilibrium;
      // expm1 erhält bei kleinen Intervallen die Genauigkeit von e^x − 1.
      const amount = (t) => initial * Math.exp(-lambda * t) - equilibrium * Math.expm1(-lambda * t);
      const actual = offset * Math.exp(-lambda * time) * Math.expm1(-lambda * step);
      return {
        beta, lambda, initial, time, step, equilibrium, offset, amount, actual,
        derivative: -lambda * offset * Math.exp(-lambda * time),
      };
    }

    function draw(model) {
      if (!context) return;
      const width = canvas.clientWidth;
      const height = canvas.clientHeight;
      if (width === 0 || height === 0) return;
      const pixelRatio = window.devicePixelRatio || 1;
      canvas.width = Math.round(width * pixelRatio);
      canvas.height = Math.round(height * pixelRatio);
      context.setTransform(pixelRatio, 0, 0, pixelRatio, 0, 0);

      const left = 43;
      const right = width - 18;
      const top = 26;
      const bottom = height - 33;
      const yStep = Math.max(.5, Math.ceil(Math.max(model.initial, model.equilibrium) * .28));
      const x = (time) => left + time / horizon * (right - left);
      const y = (amount) => bottom - amount / (4 * yStep) * (bottom - top);

      function line(points, color, lineWidth, dash = []) {
        context.beginPath();
        points.forEach(([px, py], index) => {
          if (index === 0) context.moveTo(px, py);
          else context.lineTo(px, py);
        });
        context.strokeStyle = color;
        context.lineWidth = lineWidth;
        context.setLineDash(dash);
        context.stroke();
        context.setLineDash([]);
      }

      context.font = "13px system-ui, sans-serif";
      context.fillStyle = colors.ink;
      context.textAlign = "right";
      for (let tick = 0; tick <= 4; tick += 1) {
        const amount = tick * yStep;
        line([[left, y(amount)], [right, y(amount)]], colors.grid, 1);
        context.fillText(format(amount), left - 7, y(amount) + 4);
      }

      const timeTick = width < 440 ? 5 : 2;
      for (let time = 0; time <= horizon; time += timeTick) {
        line([[x(time), top], [x(time), bottom]], colors.grid, 1);
        context.textAlign = "center";
        context.fillText(format(time), x(time), bottom + 16);
      }
      context.textAlign = "left";
      context.fillText("u(t) [g]", left, 15);
      context.textAlign = "right";
      context.fillText("t [ZE]", right, height - 2);

      const xStart = x(model.time);
      const xEnd = x(model.time + model.step);
      const yStart = y(model.amount(model.time));
      const yEnd = y(model.amount(model.time + model.step));
      const yEquilibrium = y(model.equilibrium);
      context.fillStyle = "#fff1e9";
      context.fillRect(xStart, top, xEnd - xStart, bottom - top);
      const samples = Array.from({ length: 201 }, (_, index) => {
        const time = index / 200 * horizon;
        return [x(time), y(model.amount(time))];
      });
      line(samples, colors.solution, 3.3);
      line([[left, yEquilibrium], [right, yEquilibrium]], colors.equilibrium, 1.8, [6, 5]);
      line([[xStart, yStart], [xEnd, yEnd]], colors.interval, 3.5);
      for (const [px, py] of [[xStart, yStart], [xEnd, yEnd]]) {
        context.beginPath();
        context.arc(px, py, 4, 0, 2 * Math.PI);
        context.fillStyle = colors.interval;
        context.fill();
        context.lineWidth = 1.3;
        context.strokeStyle = "#fff";
        context.stroke();
      }
    }

    function update() {
      const model = readModel();
      const { beta, lambda, initial, time, step, equilibrium, offset, amount, actual, derivative } = model;
      const text = {
        "beta-value": format(beta) + " g/ZE",
        "lambda-value": format(lambda) + " /ZE",
        "initial-value": format(initial) + " g",
        "time-value": format(time) + " ZE",
        "step-value": format(step) + " ZE",
        "interval-start": format(time),
        "interval-end": format(time + step),
      };
      for (const input of controls) {
        input.setAttribute("aria-valuetext", text[input.id + "-value"]);
      }
      const trend = Math.abs(offset) < 1e-10
        ? "Die Menge bleibt konstant."
        : offset < 0 ? "Die Menge steigt." : "Die Menge sinkt.";
      const status = "Bei t = " + format(time) + " ZE sind " + format(amount(time)) +
        " g vorhanden. " + trend + " Gleichgewicht: " + format(equilibrium) + " g.";
      if (byId("status").textContent !== status) byId("status").textContent = status;

      const gain = beta * step;
      const loss = lambda * amount(time) * step;
      const scale = Math.max(gain, loss) || 1;
      text.gain = formatDifference(gain) + " g";
      text.loss = formatDifference(loss) + " g";
      text.estimate = formatDifference(derivative * step) + " g";
      text.actual = formatDifference(actual) + " g";
      text.secant = formatDifference(actual / step) + " g/ZE";
      text.derivative = formatDifference(derivative) + " g/ZE";
      text["rate-error"] = formatDifference(Math.abs(actual / step - derivative)) + " g/ZE";
      for (const [id, value] of Object.entries(text)) byId(id).textContent = value;
      byId("gain-bar").style.width = (100 * gain / scale) + "%";
      byId("loss-bar").style.width = (100 * loss / scale) + "%";
      canvas.setAttribute("aria-label", "Zeitverlauf von 0 bis 20 ZE. Start: " +
        format(initial) + " g. Ende: " + format(amount(horizon)) + " g. " + status);
      draw(model);
    }

    for (const input of controls) input.addEventListener("input", update);
    for (const button of document.querySelectorAll("[data-start]")) {
      button.addEventListener("click", () => {
        if (byId("beta").valueAsNumber === 0) byId("beta").value = byId("beta").defaultValue;
        const { equilibrium } = readModel();
        const values = { below: 0, equal: equilibrium, above: equilibrium * 1.5 };
        byId("initial").value = values[button.dataset.start];
        byId("time").value = "0";
        update();
      });
    }
    byId("reset").addEventListener("click", () => {
      for (const input of controls) input.value = input.defaultValue;
      update();
    });
    new ResizeObserver(() => draw(readModel())).observe(canvas);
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
        default=Path(__file__).with_name("aufgabe25.html"),
        help="Pfad der Ausgabedatei (Standard: aufgabe25.html neben dem Skript)",
    )
    output = parser.parse_args().output
    output.write_text(PAGE, encoding="utf-8")
    print(output.resolve())


if __name__ == "__main__":
    main()
