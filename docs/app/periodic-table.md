# Periodic table

![The periodic table at pH 7 and 0 V](../assets/screens/periodic-table.png#only-light)![The periodic table at pH 7 and 0 V](../assets/screens/dark/periodic-table.png#only-dark)

The periodic table shows, for each element with data, the species with the lowest transformed Gibbs energy at one
point. The point is set by the pH, potential and temperature at the top. The table uses the metal concentration,
model and ligands of the [element view](settings.md), so both describe the same conditions.

## Controls

| Control | Sets |
|---|---|
| pH | From −2 to 16 |
| U, vs SHE or vs RHE | The potential. On the RHE scale it moves with pH |
| T | The temperature of all elements. The data are for 25 °C; 0 to 100 °C is an approximation (see [System → Temperature](settings.md)) |
| Ligands | Turns the buffered ligands on or off for all elements, here and in the element view |
| Color by | What the tiles show, and optionally a second quantity in the lower-right half of each tile (see below) |
| 3D | Raises the table into columns, and shows what sets their height: the stability margin or annual production |
| Sweep | Shows controls that run the table through a range of pH or potential |

## Color modes

With *Stable species category*, the tile color gives the kind of stable species: dissolved or gas, oxide,
hydroxide, the element itself as a solid or liquid, or another solid. Clicking a category in the legend
highlights those elements, and clicking it again removes the highlight.

With *Stability margin*, the color gives how far the stable species lies below the next species, in kJ per mole
of metal.

![The periodic table colored by stability margin](../assets/screens/periodic-table-margin.png#only-light)![The periodic table colored by stability margin](../assets/screens/dark/periodic-table-margin.png#only-dark)

With *Share of a pH–potential window*, you set a window and a criterion, and each tile shows the fraction of the
window where the criterion holds, from 0 to 1.

| Criterion | Holds where |
|---|---|
| Metal stable (immunity) | The element itself is stable |
| Solid compound stable (passivation) | A solid compound is stable |
| Dissolved (corrosion) | A dissolved species is stable |
| Any solid or liquid stable | Any condensed phase is stable |

The window is set by its pH and potential limits. With a minimum margin, the criterion only counts where its
species lie at least that far below all others.

![The share of a window where a solid compound is stable](../assets/screens/periodic-table-window.png#only-light)![The share of a window where a solid compound is stable](../assets/screens/dark/periodic-table-window.png#only-dark)

With *Production* and a year, the color gives the element's annual global production in that year, on a logarithmic
scale from 1 t to 10 Gt. Grey tiles have no production value. The values and their sources are in the table
`element_production` (see the [data dictionary](../DATA_DICTIONARY.md#element-production)); no calculation reads
them.

### Two colors

The second selector next to Color by adds a second quantity. Each tile is then split along its diagonal: the upper-left
half shows the first quantity and the lower-right half the second, and the legend has a row for each, marked with
the half it describes. For example, *Stable species category* with *Production 2025* shows at a glance which
elements are both stable as a solid and produced at scale. Choose *No second color* to return to whole tiles.

![Tiles split by stable species category and annual production](../assets/screens/periodic-table-split.png#only-light)![Tiles split by stable species category and annual production](../assets/screens/dark/periodic-table-split.png#only-dark)

## Tiles

When you hover over a tile, the card at the top of the table shows the element's category, its stable species and
phase, the margin to the next species in kJ per mole of metal, and the citation for the stable species' Gibbs
energy. In window mode, the card also gives the fraction of the window and the smallest margin in it, and with a
production color it gives the production, what was measured and how the value was obtained. Clicking a
tile opens the element.

A dashed outline marks an element with species left out because they have no recommended Gibbs energy. The card
gives the number, and the legend counts these elements under "Some species are left out for missing data". If
Materials Project estimates are filling the gaps (System → Evidence policy), the card says so.

## 3D

![The periodic table in 3D](../assets/screens/periodic-table-3d.png#only-light)![The periodic table in 3D](../assets/screens/dark/periodic-table-3d.png#only-dark)

In 3D, each element is a column whose height is its stability margin, on a logarithmic scale up to 1000 kJ mol⁻¹
of metal. Drag to rotate, scroll to zoom and double-click to reset the view. Pressing 3D again lowers the table
back to 2D.

![Columns as tall as annual production, at pH 0 and 1.6 V](../assets/screens/periodic-table-3d-production.png#only-light)![Columns as tall as annual production, at pH 0 and 1.6 V](../assets/screens/dark/periodic-table-3d-production.png#only-dark)

The selector next to the 3D button changes the height to the annual global production of a year, on a logarithmic
scale where one tile width of height is a factor of 1000, so 1 kt, 1 Mt and 1 Gt stand one, two and three tile
widths tall. Each year in the package has its own entry. The color still follows the table. An element without a
production value stays flat, and hovering over it gives the reason. Stages differ between elements, so hovering
also shows what was measured and how the value was obtained. With two colors, the top of each column is split in
the same way as the tiles.

## Sweep

The Sweep button shows a second row of controls. Choose pH or potential, a start value, an end value and the
number of frames, then press ▶ Play. The table, in 2D or 3D, then steps through the range. With Loop it runs back
and forth until you press ■ Stop. When the sweep stops, the last frame becomes the current pH or potential.
