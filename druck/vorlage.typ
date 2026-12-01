#let trainingsblatt(daten) = {
  set page(paper: "a4", margin: 16mm)
  set text(size: 10pt, lang: "de")
  text(size: 19pt, weight: "bold", daten.titel)
  v(5pt)
  text(weight: "bold", "Ziel")
  par(daten.ziel)
  v(6pt)
  table(
    columns: (10mm, 13mm, 1.25fr, 32mm, 1.5fr),
    inset: 5pt,
    align: (center, center, left, left, left),
    table.header([], [Min.], [Übung], [Umfang], [Hinweis]),
    ..daten.zeilen.map(z => (rect(width: 3mm, height: 3mm, stroke: 0.7pt), ..z)).flatten()
  )
  v(7pt)
  text(weight: "bold", "Anpassung")
  par(daten.anpassung)
  v(5pt)
  text(weight: "bold", "Erfolgskriterien")
  par(daten.erfolg)
  v(7pt)
  text(weight: "bold", "Notizen")
  v(5pt)
  line(length: 100%, stroke: 0.5pt)
  v(12pt)
  line(length: 100%, stroke: 0.5pt)
}
