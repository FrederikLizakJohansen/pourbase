# Database tables

`src/pourbase/data/pourbase.sqlite` is the database distributed with this publication. All
thermochemical quantities use one formula unit as the molar basis.

The [species representation contract and review](database-representation.md)
specify which columns use controlled values, numbers, identifiers, concise labels
or provenance text. The accompanying CSV records the checks for every species.

The [28 October CHNOSZ follow-up](sources/chnosz-first-batch.md) adds
63 observations and 17 species from a finite 47-record review. The database
now has 1,788 species and 5,206 observations; the unchanged default policy
selects 1,340 G, 1,310 S and 1,366 H values. Original CC BY data, CHNOSZ
corrections and USGS public-domain evaluations retain their own attribution.
All earlier evidence remains; unresolved source and reference-state holds
are listed in the [candidate decisions](sources/chnosz-first-batch.csv).

The [28 October JANAF release review](sources/nist-janaf-redistribution.md)
archives 100 directly sourced observations and 54 superseded source-less rounded
representations privately. All independently eligible alternatives remain.
The policy now selects the existing USGS plattnerite triplet and original
alpha-TiO entropy. Thirteen properties on five species remain unavailable,
with explicit warnings and their completed source/phase reviews. No source
permission is inferred from the unanswered NIST request. The older dated
review descriptions below retain their historical scope.

| Table | Contents |
|---|---|
| `metadata` | Dataset version, database role, reference temperature, pressure, and water Gibbs energy |
| `species` | Stable record ID, displayed species, ASCII formula, phase, charge, atom counts, ligand encoding, formal metal oxidation state, and signed electron coefficient for the metal/water reaction |
| `selected_thermochemistry` | Derived when the database is opened: recommended Gibbs energy, entropy, formation enthalpy, scientific status, uncertainty, source ID, and exact source locator |
| `reported_thermochemistry` | Every retained thermochemical observation, with status, source, uncertainty, locator and supersession link |
| `computational_fallbacks` | Opt-in 300 K Materials Project SISSO Gibbs estimates for experimental gaps, with phase mapping, confidence, identifiers, versions, and warnings |
| `element_coverage` | One row for every element, recording whether it is supported, a reference component, deferred, or outside the current curated scope |
| `element_production` | One row for every element and production year: global annual production with its source, or an explicit gap. No calculation reads this table |
| `sources` | Full scientific citations, URLs, general locators, and access dates |
| `phases` | Experimental phase label, identity status, polymorph candidates, space group, and evidence summary |
| `warnings` | Readable cautions for estimates, absent recommended values, and phase-identity limitations |
| `materials_project_matches` | Accepted links between an experimental solid phase and a Materials Project structure |
| `materials_project_energies` | Published method-specific Materials Project energy records and calculation provenance |
| `ligands` | Free-ligand and buffered-component reference states |
| `additional_components` | Further independent buffered references per species, beyond the first reference in `species` (schema 9) |

## NEA-TDB permission and selected-data extension

The latest 24 October 2026 checkpoint contains **1,296 species and 3,974 observations**
across 75 supported systems, with **1080/1057/869 selected G/S/H properties**.
NEA-TDB data are available under OECD data terms following written clarification.
The metadata key `source_permission_NEA_TDB` records the permission ID,
evidence hash, terms URL, applicable source IDs and downstream acknowledgment
requirement. See [the source instructions](sources/nea-tdb-reuse.md) and
[distributed notices](https://github.com/FrederikLizakJohansen/pourbase/blob/main/THIRD_PARTY_NOTICES.md). Check source-specific
additional restrictions; other sources retain their own permission status.

R11b adds 71 NEA selenium observations across 29 species, including 22 new
species. It fills 52 properties and changes 19 existing selections under the
unchanged policy. All earlier observations remain. The volume-specific metadata
key is `source_permission_NEA_TDB_Se_2005`. Eleven gases require explicit phase
selection and fixed external fugacity; three polyselenide ions retain their
full formula units and are excluded from closed mononuclear balances.
Three crystals retain H only. The selected-table selenite entropy sign and
its discussion discrepancy are documented in [the review](sources/nea-selenium.md).

R11c adds 28 observations and 14 metal-bearing selenium species, two free
references, and a documented selenite-reference update to its preferred NEA
observation. Every earlier reported observation and preferred ID remains.
Six observations retain Appendix E's unreviewed-auxiliary qualification; one
FeSeO3+ formation G is a local estimate with explicit input IDs and unavailable
total uncertainty. Its 296 K experimental ancestry follows NEA's stated
standard-condition approximation. The prior NBS selenite observation and full
reference pin remain available in the evidence/history metadata.
See [the metal-selenium review](sources/nea-metal-selenium.md).

NEA02g3b adds three original-study gas enthalpy observations to existing
ZrO/ZrO2 records: two at 298.15 K and one at 0 K. The latter has an explicit
selection exclusion; source pressures remain NULL where unspecified. The
original articles' author abstracts were verified through publisher Crossref
deposits. Individual numerical-fact reuse is recorded separately from NEA
permission. All preferred values and 74 default phase maps remain unchanged;
a full thermal/G/S upgrade stays open. See [the source review](sources/nea-zirconium-gas-upgrade.md).

NEA02g4 retains 24 observations and 11 mixed-metal zirconium species, adding
20 usable 298.15 K properties. Schema 9 represents separate secondary-cation
and silica/phosphate reservoirs in `additional_components`, alongside the
first reference in `species`. Runtime `components` includes both once; every
required activity must be supplied. Closed balances conserve the primary Zr
inventory, with secondary components externally buffered. Three observations
retain their actual 323.15 K temperature and are excluded from 298.15 K
selection. `ReportedValue.temperature_K` and `.pressure_bar` expose source
conditions. One same-evaluation NASICON alternative is retained with a
reasoned preference for the internally consistent selected-table value.
Twenty-five original zirconium holds are admitted; ZrH and an inconsistent
calcium formula remain admission holds. The three temperature calculation
holds and gas source-upgrade route remain separate. Schema 7/8 files remain
readable. See [the source and component review](sources/nea-zirconium-mixed-components.md).

The NEA02g4a calcium follow-up keeps the formula/molar-basis hold. The
published G reconstructs the printed stoichiometry within rounding; changing
Si3 to Si4 changes the derived value by 5.61 kJ/mol. The original article
pages remain necessary for a corrected assignment. Counts and selected values
are unchanged. See [the source review](sources/nea-calcium-silicate-formula.md).

NEA02g3 reviews four disputed rows and adds nine observations and three
species, preserving earlier preferred values. ZrO(g)/ZrO2(g) retain qualified
historical estimates with the later NEA critique and explicit optional-gas
scope. ZrS1.5 follows the mutually consistent selected tables; conflicting
discussion values stay in the external ledger. ZrH remains a bulk-model hold.
Fourteen original rows are admitted and 13 remain held; gas reassessment is
a separate source-upgrade follow-up. See [the source review](sources/nea-zirconium-disputed-evaluations.md).

NEA02g2 resolves six further zirconium holds with 16 observations and six
species, preserving all earlier preferred values. Three neutral elemental
references support fixed Te/graphite activity and an external N2 gas buffer.
The `ligands` table holds these prescribed component chemical potentials;
direct activity assignments describe their phase states. ZrC retains the
source-reviewed thermal estimate based on ZrC0.96, and ZrTe3O8 has H only.
Eleven of the original 27 zirconium holds are resolved; 16 remain. See
[the elemental reference and reaction review](sources/nea-zirconium-element-reservoirs.md).

NEA02g1 resolves five zirconium holds with nine observations and three species.
Two hydrolysis Gibbs values use the existing water-subtracted component basis;
the source hydroxo formulas and physical zirconyl caveat remain explicit.
New open NBS free-selenite and neutral silica component references support
Zr(SeO3)2 enthalpy and zircon G/H/S. Neutral silica uses direct free H4SiO4
activity at unit water activity. Zr(g) uses explicit optional-gas selection.
Every earlier observation is retained; 22 zirconium holds remain. See
[the component and source review](sources/nea-zirconium-hydrolysis.md).

NEA02f adds all nine selected G/H/S observations for Ni(g), Ni(l) and
SnH4(g). The two new gases have `optional_gas_phase` annotations in `warnings`:
this key is a calculation-scope setting, separate from thermochemical evidence
eligibility. `load_system(..., include_optional_gases=True)` includes them;
the default returns `optional_gas_not_selected` exclusions. All values remain
selected and accessible through the evidence API. Existing default closed
balances and strict completeness are preserved. Formal Sn(IV) uses signed
electron/proton coefficients -4 in the metal/water reaction. The liquid has
unit activity and a distinct species identity. See [the phase review](sources/nea-adjacent-phases.md).

NEA02e adds one selected Ni(OH)3(-) Gibbs evaluation in the existing HNiO2(-)
water-component basis: -590519 - (-237129) = -353390 J/mol. Charge and the
metal/water reaction coefficients are preserved at unit water activity.
The source interval9735J/mol and all older alternatives remain stored;
independent H/S estimates keep their source identities. Re-normalize if the
water convention changes. See [the targeted derived-route crosswalk](sources/nea-derived-crosswalk.md)
for the finite inventory, scientific checks and remaining source routes.

All 28 originally requested NEA values already matched stored observations.
Six source locators and 34 observation locators now record the clarified reuse
status. Scientific-gap records keep their existing eligibility. The further
iron/nickel/tin selected-table import adds 25 observations and six aqueous
species, fills 15 properties and changes ten earlier selections under the
unchanged policy. Every earlier numerical observation is preserved.

The NEA02a continuation reviews all 103 solid rows in the three selected
Table III-1 sets (printed pp. 44–47), adding 158 observations and 48 species.
It fills 115 properties and changes 42 earlier selections under the same
policy. The added beta-Sn entropy is now selected after the separately cited
CODATA observation was removed in the [reference-state corrections](sources/reference-state-corrections.md).
Four previously retained NEA phase triplets are linked
without duplication. Thirty rows retain chemistry or identity holds, and
three have selected heat capacity only; their complete evidence stays in the
external ledger.

Amorphous SnO2 and cassiterite, alpha/beta tin, maghemite/hematite,
lepidocrocite/goethite and mackinawite/troilite retain separate identities.
Half-integral hydrate amounts and large formula units remain complete.
NiS2 stores formal Ni(II) with a four-electron reaction coefficient against
free sulfide; mean oxidation states in nickel subsulfides and Sn2S3 describe
formula balance. Enthalpy-only records remain unavailable to Gibbs calculations.
Heat capacities are retained externally for R18 and supply no entropy values.
Dehydrated silicates require a compatible representation with the present
H3SiO4- ligand and non-negative residual core atom counts, so they stay held.

The NEA02b continuation adds one distinct fixed-composition Fe0.932O phase
and three `source_verified_estimate` observations: G = −244,593 ±1,906 J/mol,
H = −265,800 ±1,900 J/mol and S = 56.690 ±0.490 J/(mol K), per complete
Fe0.932O formula unit. The record stores 0.932 Fe, one O, 1.932 atoms and
mean Fe oxidation/electron coefficient 2/0.932. Energies normalize per mole
Fe during calculations. The source gives the ambient average cubic Fm-3m
structure; defect superstructures and a new Materials Project match are
unassigned.

The phase is quenched and metastable at298.15K relative to Fe and magnetite.
The source H is a third-law estimate with a bridging heat-capacity model.
Its S is the calorimetric entropy increment with an unknown residual
configurational contribution omitted; the same convention underlies source G.
These qualifications and the chapter's broadened composition uncertainty
remain in three warnings and exact observation locators. The existing
stoichiometric FeO record, all earlier selections and NIST request coverage
are preserved. Fixed composition supplies one evaluated point in a
nonstoichiometric phase field; the calculator has no continuous solid-solution
or defect-population model.

Each reported observation exposes its own `source_locator` through the API,
falling back to the general source locator when absent. NEA uncertainty
intervals retain the source's total-interval interpretation (in principle 95%
confidence); they have no inferred one-sigma conversion. New polynuclear ions
retain full formula units and metal counts. Fixed-activity diagrams support
these records; closed metal balance excludes and reports polynuclear aqueous
species under the current model.

The NEA02c continuation reviews all 50 remaining ligand-bearing aqueous,
gas and liquid rows in the same three selected tables. It adds 86 observations
and 45 species, fills 82 properties and changes four existing selections.
The 15 available free-ligand references include three new open NBS PDR rows:
SCN⁻, P2O7⁴⁻ and AsO4³⁻. Protonated complexes retain residual hydrogen;
pyrophosphate uses its own reference, separate from orthophosphate.

Formation values retain their source conventions. Combining them with the
project's ligand references can yield reaction constants different from NEA's
auxiliary set. The nickel cyanide and pyrophosphate warnings quantify substantial
differences; no source value is shifted to fit a different reference evaluation.
All earlier observations remain stored. The two FeCl species with charges +2
and +1 have one and two chlorides, respectively. Aqueous SnCl4²⁻ is distinct
from neutral SnCl4 gas and liquid; the selected liquid has only enthalpy.
Gas-containing systems use fixed fugacity and the closed metal-balance solver
rejects them. Ligand species remain excluded away from 298.15 K by the current
temperature extension.

The NEA02d zirconium continuation inventories all 97 rows of volume 8,
Table III-1, printed pp. 48–53. It adds 148 observations and 63 species from
68 rows, filling 137 properties and changing 11 existing selections. Every
earlier SQL row is preserved. A new metadata entry,
`source_permission_NEA_TDB_Zr_2005`, extends the existing NEA permission record
to this selected-data source, with the same OECD acknowledgment requirement.

Sixteen free-ligand references now include free SO3²⁻, G = −486,500 J/mol,
from the open NBS PDR CSV logical record 573. Five new polynuclear zirconium
ions keep their full formula units and metal counts. Fixed-activity calculations
include them; closed metal balance excludes and reports them. Formal Zr(II)
in epsilon-ZrH2 accompanies a reaction coefficient of −2. The selected ZrS2
and ZrS3 evaluations retain the source's third-law and entropy-analogy estimates;
ZrS3 uses formal Zr(IV) and a six-electron reaction against free sulfide.

The external inventory preserves 27 specific scientific/model holds and two
heat-capacity-only rows. These include source hydration/zirconyl reconciliation,
the mixed-phase ZrH correlation, a conflicting ZrS1.5 description, gases
questioned by the later NEA thorium review and unsupported component models.
The bare Zr gas also retains a separate integration review, preserving the
gas-free default closed balance. Optional halide gases use explicit fugacity.
These holds carry the original values and source locations for later review.

## Element production

`element_production` is built by `scripts/add_element_production.py` from one source file per
production year, `data/production/element-production-<year>.csv`. A new year is a new source file;
rerunning the script rebuilds the table with every year, and earlier years stay.
`ThermodynamicDatabase.element_production(year)` returns a year (the latest by default),
`ThermodynamicDatabase.production_years()` lists them, and `pourbase.load_element_production(path)`
checks a source file. No calculation reads these values.

The 2025 values only values taken or calculated from U.S. Geological Survey publications whose
production figures carry no third-party attribution, so the values have no redistribution condition.
Other elements are gaps, with the reason in `notes`.

| Column | Meaning |
|---|---|
| `atomic_number`, `symbol` | The element, as in `element_coverage`; one row for each of the 118 elements in every year |
| `production_year` | The production year, from the source file's name; with `atomic_number`, the primary key |
| `production_t_per_year` | Global production in metric tons of contained element per year; NULL for a gap |
| `range_low_t_per_year`, `range_high_t_per_year` | Stated range, where one is available |
| `reference_year` | Year of the value; it can differ from `production_year` where the latest figure is older |
| `measured_as` | What was measured, such as mine output or primary metal |
| `value_basis` | `reported`; `converted` (from a compound or ore by a fixed factor); `assumed` (converted with an assumed grade, purity or range midpoint); `proxy` (one commodity only); `modelled`; or `gap` |
| `source_value`, `source_unit`, `conversion_factor` | The figure as published and the factor applied to it |
| `source_citation`, `source_url`, `source_locator` | The publication, a link and the page or table |
| `reuse_basis` | The reuse status of the source |
| `notes` | Assumptions and limits, or the reason for a gap |

Stages differ between elements, so compare `measured_as` before comparing values. USGS totals are
usually rounded to two significant figures, and converted values are rounded the same way.

## Units

| Suffix | Unit |
|---|---|
| `_J_mol` | joules per mole of formula units |
| `_J_mol_K` | joules per mole of formula units per kelvin |
| `_eV_atom` | electronvolts per atom |
| `_K` | kelvin |
| `_bar` | bar |

## Thermochemical status

- `defined_reference_state`: an elemental standard state with formation Gibbs energy or formation enthalpy zero by definition. Nonzero absolute entropies retain their source evidence status.
- `verified`: a recommended value supported by the cited source.
- `source_verified_estimate`: a published or evaluated estimate, including a derived formation
  enthalpy whose source locator and warning describe the derivation and reference properties.
- `terminal_evidence_gap`: the source investigation did not establish a defensible value for the
  exact species, phase, and reference state.
- `accepted`: a formation enthalpy or an absolute entropy taken from a published compilation without a
  separate check against the cited table.
- `not_available`: no admitted value is present for the property.

The file stores evidence only. `reported_thermochemistry` holds every reported value with its
source, status and, where it differs from the general locator in `sources`, a value-specific
`source_locator`. The recommended value of each species and property is derived when the
database is opened: the selection policy `src/pourbase/data/selection-policy.toml`, or another
policy the user loads, chooses one eligible reported value. The package presents the result to
every connection as the temporary table `selected_thermochemistry`, with one row per species and, for each
property, the value, status, uncertainty, source, locator and `value_id` of the chosen reported
value. A property without an eligible value has status `terminal_evidence_gap` when a reported row
records the gap and `not_available` otherwise. Schema 7 files, which store a `thermochemistry` table and the
flag `selected_as_recommended`, remain readable.

Reported rows are observations and source records, not an automatically averaged population.

The final MINES R05 import adds 92 observations and 35 species. These include
individual USGS mineral evaluations and original fitted outputs from Gysi et al.
(2018) and Gysi and Harlov (2021). Existing non-empty preferred properties are
preserved. Copied JANAF/CODATA cells, missing original tables, unresolved native
variants and reaction-anchor derivations remain in the external source review.
Entropy-only records retain an empty formation Gibbs energy.

Realgar uses the full As₄S₄ formula unit: source AsS properties and uncertainty
intervals are multiplied by four. Sphalerite and wurtzite have separate ZnS phase
records. For FeS₂, formal Fe oxidation state +2 accompanies a four-electron
reaction coefficient when the two sulfur atoms are represented by free S²⁻.

The `phosphate-po4` ligand uses the explicitly open NBS PDR reference for free
PO₄³⁻, G = −1,018,700 J/mol at 298.15 K and 1 bar. Its activity is specified
directly. Total-phosphate concentrations, phosphate protonation and mineral solid
solutions require their own models. Ideal beta-Ca₃(PO₄)₂ and hydroxyapatite use
their full formula units; natural substituted whitlockite is a separate composition.

The rare-earth phosphate and monohydroxo fit outputs have status
`source_verified_estimate`. Modes I and II use different coupled calibrations;
each output carries its mode, original table locator and reported Monte Carlo
dispersion. The retained 2021 Fit 2 entropies and Fit 3 enthalpies are distinct
constrained estimates. A preferred triplet assembled from these outputs does
not establish a thermodynamically consistent joint model. Warnings describe
these dependencies, and existing aqueous-ion preferences remain in place.

Verified NBS observations and the USGS plattnerite evaluation remain available
to the selection policy, with property-specific table or CSV locators, standard
states and reuse attribution. The USGS plattnerite triplet supplies the current
recommendations after JANAF archival. Reported USGS uncertainty intervals retain
their source interpretation, with no inferred covariance or one-sigma convention.

VO₂ retains seven alternative federal evaluations: G/H/S from the open NBS PDR
release and NBS Technical Note 270-5 (1971), Table 54(2), plus the entropy
reevaluation in Bureau of Mines Bulletin 672 (1982), page 459. Every source uses
V₂O₄; all retained properties are divided by two to match the stored VO₂ formula
unit. The PDR values retain 1 bar, and the older evaluations retain 1 atm as
1.01325 bar. Their individual uncertainties are unavailable. Shared NBS ancestry
and the identical Bureau of Mines/NBS 1971 formation enthalpy are documented;
that repeated enthalpy is linked to the NBS observation.

The source α phase maps to the existing monoclinic M1 record through its
340 K transition branch and independently cited structural studies. Each locator
identifies this as a cross-source inference; the original calorimetry specimen's
diffraction record remains a follow-up. Existing preferred properties and the
phase row are preserved. The Bureau of Mines formation G retains a JANAF
elemental-reference hold in the external review. These additions cover the
three previously unresolved VO₂ permission requests as retained alternatives.

`computational_fallbacks` never overwrites `selected_thermochemistry`. The package reads it only under the
explicit `experimental_then_mp` energy policy, and only when the recommended experimental Gibbs
field is empty.

`metal_oxidation_state` describes the metal's formal chemical oxidation state.
`electron_coefficient_per_metal` describes the signed number of electrons on the product side of
the formation reaction used by the Pourbaix calculation. A negative value means that the reaction
consumes electrons. These values differ for metal hydrides. For example, TiH2 stores oxidation state
+2 and electron coefficient -2.

The TiH₂ source review adds structural and provenance warnings. The original
Padurets et al. (1999) X-ray study identifies TiH₁.₉₉ as cubic at 298 K and
tetragonal at 288 K. Its specimen provides structural evidence for the existing
phase assignment; a link to the specimens underlying the preferred thermochemistry
remains unverified. The cubic/tetragonal phase names are cross-referenced explicitly.

Three open NBS PDR candidates remain in the external review ledger because the
generic crystalline row lacks specimen composition and polymorph evidence. The
Bulletin 674 TiH₂ entry explicitly cites JANAF (reference 7), so it remains an
inherited source hold. This review adds two source records and three warnings;
all reported observations, preferred properties and species/phase rows are preserved.

The anhydrous Sr(OH)₂ review adds four source records and four warnings.
The original NBS powder standard identifies orthorhombic Pbnm material and
flags an older pattern labelled anhydrous as the monohydrate. Its diffraction
specimen is separate from the thermochemical evaluations. The original NBS
Table 95:Sr formation enthalpy remains external pending specimen/evaluation
mapping; its Gibbs-energy and entropy cells are empty. Konings et al. (1988)
provides an original formation-enthalpy candidate whose auxiliary numerical
inputs still need review. Konings et al. (1990) provides a low-temperature
calorimetry lead; its numerical entropy table has not been retrieved. This
review adds zero numerical observations. Existing preferred values, statuses,
source IDs and phase/species records are preserved.

The anhydrous Ba(OH)₂ review adds four source records and five warnings. The
existing α-phase assignment retains its structural crosswalk to deuterated
Ba(OD)₂. The open NBS formation enthalpy remains in the external review ledger
pending an α/β polymorph assignment. Djamali's (2009) original α-phase calorimetry
provides a further enthalpy candidate whose extrapolation and auxiliary numerical
inputs still require verification.

The archived JANAF entropy has an estimated origin: its source describes additive
cation/anion entropy constants. Its source evidence remains in the private archive;
Ba(OH)₂ currently has no selected G/H/S triplet. Powers and Blalock's
original ORNL-1653 calorimetry supplies high-temperature heat-content increments
and heat capacities. Those quantities remain distinct from the requested
298.15 K formation properties and absolute entropy. This review admits zero
numerical observations. Its independent source and specimen holds remain in force.

## Retained aqueous research evaluations

The remaining Shock1997 Table 7/10 batch adds 67 observations and 26 species:
eight fitted Gibbs energies, 51 fitted/correlated entropies and eight explicitly
NBS-derived enthalpies. Seventeen existing original evaluations are linked once.
Original-paper identities establish neutral HGaO₂ and singly negative YO₂⁻,
correcting charge errors in the native release. Original Table 10 entropy source
ambiguities for CdO₂²⁻, ZrO²⁺ and HfO²⁺ remain external. Earlier non-empty preferred
properties and sources are preserved; each available property has one preference.

Twenty-five new species retain entropy only. Strict calculations report these
missing Gibbs energies; `allow_incomplete=True` calculates with the available
Gibbs values and lists exclusions. The available-G-only diagrams for all 74 systems
match the prior database on the checked grid. Existing closed-mass-balance support
continues to require systems without a gas phase.

The Shock et al. (1997) Fe/Ni/Sn/Pb continuation retains 35 observations: 11 original
Gibbs energies, 14 original fitted/correlated entropies and ten newly calculated
NBS-reference enthalpies. Both original Table 7 iron regressions retain their own
G/S pairs and derived H. Hydrated formulas explicitly add open NBS water properties.
Every earlier non-empty preferred property and source is preserved.

Table 7 and Table 10 disagree on NiO(aq) and PbOH⁺ entropy. Their entropy and
dependent enthalpy candidates remain external, with database warnings. Original
correlation estimates retain their calibration dependencies; inherited hydrolysis
formation values and native Cox/Glushko/Wagman-derived enthalpies remain held.
Total uncertainty and covariance are unavailable. The general Table 7 entropy
interval is recorded in locators with its unspecified confidence convention.

New aqueous Fe(OH)₃, Ni(OH)₄²⁻ and Sn(OH)₂ have entropy only. They remain
inspectable in `species_records`. Calculations omit them with
`allow_incomplete=True`; strict mode reports the missing Gibbs energies. The strict
periodic screen calculates 56 systems, or 59 with the six solid MP fallbacks.
Allowing incomplete systems calculates all 74 supported systems.

Miron (2016, 2017) model evaluations retain their publication year, exact property locator,
evidence status and reported uncertainty. Alternate evaluations remain in
`reported_thermochemistry`; calculations use the single preferred value for each available
species/property. Published/data-file discrepancies retain both representations with a warning.
Existing preferred Gibbs energies are preserved. Original fits and correlation estimates use
`source_verified_estimate`; Monte Carlo standard deviations describe parameter dispersion.

The Miron continuation retains 14 additional Gibbs evaluations and three original conductance-fit
entropies republished in the 2017 paper. Dehydrated silica, silicate and potassium aluminate
formulas are normalized to the stored hydrated formulas with explicitly cited open NBS liquid-water
Gibbs energy. Each locator gives the original value, added water count and resulting value.
The source-defined NBS HSi(OH)6⁻ record retains its separate identity.

Eighteen formation enthalpies are explicitly calculated from verified original Miron G/S and open
NBS elemental reference entropies using `H=G+298.15*(S-sum(n_i*S_element_i)+q*S_H2/2)`.
Their sources contain `NBS-derived`, identify every input and label the result
`source_verified_estimate`. These calculated estimates have unavailable total uncertainty and
G/S covariance. They fill missing enthalpy fields; existing preferred values are preserved.
Native MINES enthalpies with unresolved original reference ancestry remain in the external review.
The NaCl and HSiO3⁻ appendix/download entropy discrepancies remain held, with database warnings.

MINES metal-complex evaluations retain individually verified G, H and S from Akinfiev and Zotov
(2001), Liu and McPhail (2005), and Akinfiev and Tagirov (2014), with a separately verified older
AuCl evaluation from Sverjensky et al. (1997). Each available property has one preferred value;
existing preferences are preserved. Derived enthalpies and correlation estimates retain their
estimate status and unavailable uncertainty. Source/data-file discrepancies awaiting verification
are identified by warnings.

The Au(OH)2- native MINES enthalpy is exactly reproduced from its stored Gibbs energy,
entropy and Au/H/O/charge reference entropies using `H=G+298.15*(S-foS)`. The warning
records this calculation difference and preserves the original 2001 published enthalpy
as preferred. Admission of the native variant requires complete original provenance for
its H/O reference records; its numerical representation is retained in the external review.

Original nickel and iron solubility fits from González-Siso et al. (2018) and Fürst et al.
(2025, 2026) provide derived Gibbs estimates with explicit parent-ion and water references.
New aqueous Ni(OH)2, crystalline Fe(OH)2 and aqueous Fe(OH)4²⁻ records have one preferred
Gibbs estimate. Existing-species evaluations remain alternatives. Warnings record crystallite
size, nominal temperature and pressure, fitted-model dependencies and unavailable total uncertainty.

The retained Sander (2023) nitrogen triplet is derived from its CC BY 4.0 numerical supplement,
with open NBS molar-mass and gas-entropy references. Its absolute entropy includes N2(g)
reference entropy. The existing preferred entropy's formation/absolute convention defect is
identified by `absolute_entropy_convention_issue`; existing fallback preferences are preserved.

The dehydrated source formulas ZnO(aq) and HZnO2⁻ correspond to the existing Zn(OH)2(aq) and
Zn(OH)3⁻ representations after adding one H2O(l) formula unit. Their property locators document
the original value, exact calorie conversion, water adjustment and openly licensed NBS water
reference. Every normalized property uses the species formula stored in `species`.

The `carbonate-co3` ligand reference uses the existing NBS CO₃²⁻ formation energy. Its complexes
are available when a buffered free carbonate activity is supplied. This activity is distinct from
a total dissolved carbonate concentration, which also depends on protonation and mass balance.

The `silicate-h3sio4` and `aluminate-aloh4` ligand references use the selected H₃SiO₄⁻ and
Al(OH)₄⁻ Gibbs energies, respectively, with their source attribution. Their complexes require an
explicit buffered free-ligand activity. Closed mass-balance calculations conserve the selected
active metal; total silicon or aluminum as a ligand component requires additional acid/base
speciation and component balances. Each complex records its complete formula, ligand count,
formal charge and electron coefficient.

The MINES continuation retains original Migdisov (2009) rare-earth chloride and fluoride
model evaluations. The 14 singly chlorinated species have two entropy fits: Table 7 supplies
the preferred entropy, consistent with the authors' 2016 Table 3, and Table 5 remains available
as an alternative. Shared Gibbs energies republished across tables and versions represent one
evaluation. Source calories are converted using exactly 4.184 J/cal.

Fifty-six formation enthalpies are explicitly derived from those original G/S fits and open
NBS elemental entropies. They retain `source_verified_estimate`, their input locators, the
conventional proton-reference correction and unavailable total uncertainty. The two entropy
fits also produce two separately labelled enthalpy estimates. Native MINES enthalpies retain
their own source-resolution requirements.

The fluoride ligand reference matches the existing preferred F⁻ Gibbs energy, −278790 J/mol,
and cites NBS PDR CSV logical record 119. Fluoride complexes use a supplied free-fluoride
activity. Modeling total fluoride requires its acid-base speciation and component balance.

Crystalline EuF₃ has a preferred Gibbs estimate derived from the original Migdisov
(2009) Table 2 solubility extrapolation, `log10 Ksp = -19.28`, and open NBS Eu³⁺/F⁻
reference energies. Its dissolution reaction, `EuF3(cr)=Eu3+(aq)+3F-(aq)`, retains all
three fluoride ions. The extrapolation uses the authors' disclosed solid entropy and
heat-capacity calibration. Total uncertainty and the source-specific condensed-phase
pressure correction are unavailable; the exact polymorph remains unspecified.
EuF₃ also retains two alternatives from Bureau of Mines Bulletin 674 (1984),
page 213: formation H = −1584062.4 J/mol and estimated S = 107.1104 J/(mol K).
Both retain 298.15 K and the source's original 1 atm pressure as 1.01325 bar;
their uncertainties are unavailable. H is the government critical evaluation
citing Kim and Oishi (1979); S is explicitly marked as an estimate. The original
parent's numerical tables and measurement ancestry remain follow-ups. These rows
remain alternatives pending source, phase and standard-state reconciliation with
the existing nominal 1 bar calculation record. Its preferred Gibbs estimate and
unassigned H/S fields are preserved. The source's calculated formation G retains
a JANAF ancestry hold: its elemental fluorine entropy comes through Bulletin 672.
The low-temperature branch label and the separate 920 K EuF₃ transition are
recorded without assigning a crystal structure to the solubility-study sample.

The original 2016 Table 11 omits EuF₃. Native MINES G differs from this reference-anchored
estimate; native S and calculated H retain their original-source follow-ups. The
anhydrous solid and the existing H-only EuF₃·H₂O record have separate identities.
Calculations activate the anhydrous solid when a free-fluoride reservoir is supplied.

La(OH)₃ and Nd(OH)₃ retain nine additional observations alongside their preferred
calorimetric/critical evaluations. These include the open NBS crystalline La(OH)₃
enthalpy, the original 2016 Wood-based Nd(OH)₃ G/S model, Wood's original 2002
formation-enthalpy estimate, and separately labelled estimates using open NBS anchors.
Each derivation records every input and its reference; total derived uncertainty is
unavailable. Wood's published H interval remains ±5000 J/mol. His dissolution-reaction
properties are converted to formation properties with explicit aqueous/water references.
Rounded reaction entropy limits cross-property consistency. The NBS La row specifies
crystalline material without a named polymorph; its source and phase uncertainty remain
explicit. Original 1980 calorimetric entropies round to the existing preferred values and
are linked in the source review. Native MINES enthalpies retain their original-reference
follow-up. The preferred calculation values remain selected.

The `sulfide-s` ligand reference uses the open NBS S²⁻ Gibbs energy, **+85800 J/mol**,
CSV logical record 526, DOI 10.18434/M32124. Monoclinic acanthite Ag₂S enters calculations
when a buffered free S²⁻ activity is supplied. Its balanced reaction is
`2Ag(cr)+S²⁻(aq)=Ag₂S(cr)+2e⁻`; each formula unit contains two active silver atoms.
The metal balance conserves silver. Total sulfide requires H₂S/HS⁻ protonation and a
separate sulfur component balance.

Acanthite retains preferred USGS Bulletin 2131 formation G = −39700 ± 1000 J/mol
and H = −32000 ± 1000 J/mol, with exact property columns and original 1951/1988
electrochemical/calorimetric ancestry. These are the government critical evaluations;
the parent papers' full numerical tables remain source follow-ups. Original Grønvold–Westrum
**1986** calorimetry supplies preferred S = 142.89 ± 0.44 J/(mol K). The MINES year 1985
is corrected to the published year. The original entropy's pressure is unspecified and
remains `NULL` in its reported row; calculations use nominal 1 bar with an unquantified
condensed-phase correction. Source uncertainty intervals retain their reported meaning.
The USGS rounded entropy 142.9 ± 0.3 links externally to the same original evaluation.

A fourth observation retains the separately labelled new estimate
`G=H−298.15*(S−2S(Ag,cr)−S(S,rhombic cr))` = −39748.9185 J/mol, with open NBS elemental
entropies and unavailable total uncertainty/covariance. All three available properties
have one preferred value; earlier records and preferences are preserved. Rights follow
the government evaluation, explicit open NBS licence and individually cited original
research-fact routes. The university deposit supplies access to the copyrighted 1986
paper. Its article licence remains separate from reuse of its individual numerical fact.
The conflicting open NBS alpha phase label “orthorhombic” and distinct beta phase values
retain identity holds outside this monoclinic record. Heat capacity, thermal enthalpy
increments, Gibbs functions and transition properties remain external model candidates.

Galena retains eight observations for anhydrous cubic crystalline PbS: open NBS G/H/S,
Bureau of Mines Bulletin 689 G/H/S, and USGS Bulletin 2131 formation G/H. Preferred
G = −96800 ± 2000 J/mol and H = −98300 ± 2000 J/mol are the USGS critical evaluations;
preferred S = 91.2 J/(mol K) comes from open NBS PDR CSV logical record 3275.
Each property has one preferred value. The warning identifies this mixed evaluation
triplet and overlapping source ancestry; uncertainties retain their published meaning.

The Bureau of Mines alternatives retain their original 1 atm pressure as 1.01325 bar
and exact calorie conversions, with an unquantified condensed-phase pressure correction.
The USGS/native entropy 91.7 J/(mol K) keeps its JANAF ancestry hold in the external
review. Formation properties carry their own property-specific research references.
Galena uses one Pb and one buffered free S²⁻ in `Pb(cr)+S²⁻(aq)=PbS(cr)+2e⁻`.
Total sulfide speciation, additional property models and exact space-group details
retain their separate follow-ups. All earlier observations and preferences are preserved.

Cotunnite retains eight observations for anhydrous orthorhombic PbCl₂. Preferred
G = −314100 J/mol, H = −359410 J/mol and S = 136.0 J/(mol K) come from explicitly
open NBS PDR CSV logical record 3241, at 298.15 K and 1 bar. Their uncertainties
are unavailable. Bureau of Mines Bulletin 674 formation G/H alternatives retain
their original 1 atm pressure as 1.01325 bar. Bulletin 592 supplies three separate
entropy evaluations with their published intervals and unspecified pressure (`NULL`).
Its adopted entropy also appears in Bulletin 674; that source repetition is linked
in the review notes. Shared ancestry and pressure differences are documented.

The USGS/MINES PbCl₂ thermochemical representations keep their JANAF source holds
in the external review. The original USGS phase description corroborates cotunnite;
its uncertainties are kept separate from the open NBS evaluation. Cotunnite uses
one Pb and two buffered free Cl⁻ in `Pb(cr)+2Cl⁻(aq)=PbCl₂(cr)+2e⁻`. The existing
chloride reference is corroborated by open NBS logical record 174. Total chloride
conservation, other property models and exact space-group details remain follow-ups.

Litharge retains five additional source representations alongside its earlier values:
USGS Bulletin 2131 G = −188900 ± 800 J/mol and H = −219000 ± 800 J/mol, and
Bureau of Mines Bulletin 672 G/H/S at the original 1 atm pressure (1.01325 bar).
All five are alternatives; existing preferences, phase identity and earlier observations
are preserved. The USGS formation values cite the NBS evaluation already retained
from the open PDR. Their rounding and published uncertainty intervals remain attached
to the USGS representation. Source overlap is documented; values are kept individually.

The Bureau of Mines formation H and 298.15 K entropy cite the older NBS technical
note. Its low-temperature heat-capacity citation points to King reference 128, while
the bibliography identifies the relevant lead-oxide paper as 129. The database
records this mismatch and the government table's actual G/H/S ancestry. Original
experimental tables, heat-capacity models and pressure corrections remain follow-ups.

Anglesite retains six alternative G/H/S observations from the original NBS Technical
Note 270-2 (1966), Table 27(4), and USGS Bulletin 1259 (1968), pages 22 and 197.
Both sources retain their original 1 atm pressure as 1.01325 bar. The USGS observations
carry their published intervals; the NBS observations have no supplied uncertainty.
Their shared ancestry is recorded: USGS entropy cites Gallagher et al. (1960), and
formation G/H cite the 1966 NBS evaluation. Each source representation is kept with
its own precision and interval. All existing preferred properties and phase records
are preserved. Preferred anglesite G/H/S are corroborated by open NBS PDR logical
record 3277. The later USGS/MINES and Bureau of Mines representations that cite
CODATA retain their source-rights holds in the external review.

Minium retains seven additional federal observations for crystalline Pb₃O₄: G/H/S
from NBS Technical Note 270-2 (1966), Table 27(1), and USGS Bulletin 1259 (1968),
page 18, plus the entropy recalculation in Bureau of Mines Bulletin 592 (1961),
page 58. All retain the original 1 atm pressure as 1.01325 bar. Bulletin 592 states
this entropy convention on page 4. Its S = 211.292 ± 6.6944 J/(mol K) includes
a disclosed low-temperature extrapolation; the later USGS evaluation has the same
rounded entropy with its own interval ±6.276 J/(mol K). Each interval remains
attached to its source. NBS supplies no uncertainty. Shared evaluation ancestry
and the difference between the older formation G representations are documented.

All existing minium observations, preferred values and tetragonal phase identity
are preserved. The later USGS/MINES and Bureau of Mines minium representations
retain their JANAF ancestry holds in the external review. The full formula unit
contains three Pb and four O atoms: `3Pb(cr)+4H₂O(l)=Pb₃O₄(cr)+8H⁺+8e⁻`.
Original experimental tables and additional property models remain follow-ups.
The newly verified Bulletin 592 pressure convention also supplies evidence for the
three earlier cotunnite entropy rows whose pressure is currently `NULL`; a warning
records this evidence and their separate metadata reconciliation follow-up.

Forty-one additional USGS Bulletin 2131 properties retain their property-specific reference
columns and source uncertainty intervals. Boehmite and diaspore have separate AlOOH species
and phase records. Adding diaspore changes the aluminum equilibrium diagram where it becomes
the lowest-energy phase. Existing preferred fields remain selected. New values inherited from
JANAF or unresolved CODATA compilations are held in the source review.

The sulfate continuation retains 118 crystalline properties from the openly released NBS
PDR, DOI 10.18434/M32124, and nine USGS properties with individually reviewed ancestry.
Each source identifies the exact CSV record or printed table row. Hydrates retain every water
in their formula unit; distinct calcium sulfate forms and green tetragonal nickel hexahydrate
have separate phase records. The original NBS notes for thenardite, mirabilite and arcanite
state that their G-H-S constraint was relaxed. These reported properties remain independent
selections. All prior preferences are preserved; each available property has one preferred value.

Eleven additional crystalline hydrate records retain their available NBS formation enthalpies.
Seven now also have sourced entropies and derived Gibbs estimates, described below. The other
four retain `not_available` G and S and require a sourced Gibbs energy for equilibrium calculations.
The blue monoclinic nickel
hexahydrate retains its own enthalpy and identity separately from green tetragonal retgersite.

Fifteen rare-earth monosulfate Gibbs estimates use the original Schijf and Byrne (2004)
Table 3 constants extrapolated to zero ionic strength. Their locators record
`G_complex=G_metal+G_sulfate-R*T*ln(10)*log10(beta1)` and every open NBS parent reference.
The source constant precision describes the reaction; total Gibbs uncertainty is unavailable.
Ambient laboratory pressure is represented as nominal 1 bar with an unquantified correction.
The preserved yttrium-ion preference differs from the NBS parent used in its derivation;
a warning records the resulting shift in the implied constant. Entropy and enthalpy remain
unavailable for these complexes. The 2016 neodymium constant discrepancy and the original
2008 disulfate constants measured at 100 bar retain separate source/state holds.

One crystalline ferric sulfate Gibbs estimate uses open NBS formation enthalpy, independently
sourced USGS entropy and open elemental entropy references. Its locator gives the complete
`G=H-T*formation_entropy` derivation and labels the total uncertainty unavailable. The native
USGS H/G evaluation retains its separate ancestry review. Sulfate species participate when
a buffered free sulfate activity is supplied; the existing model conserves the active metal.

Seven sulfate hydrates retain individual DeKock (1982), Bureau of Mines IC 8910 entropy
evaluations or estimates: MnSO4 with one, four, five or seven waters, FeSO4 with one or four
waters, and NiSO4 with four waters. Source calories are converted using exactly 4.184 J/cal.
Their Gibbs energies are explicit estimates from the preserved open NBS enthalpies and
elemental reference entropies: `G=H-298.15*(S-sum(n_i*S_element_i))`. Every locator records
the full hydrate formula and all input references. The source entropy pressure is 1 atm;
its correction to nominal 1 bar is unquantified. Total uncertainty and covariance are
unavailable. Updated warnings record the filled properties and preserve the original H source.
The report's native G/H values retain their separate CODATA/SRD ancestry review.

Thirteen crystalline rare-earth trifluorides retain individually verified original solubility-fit
Gibbs estimates from Migdisov et al. (2009), as published in the authors' 2016 Table 11.
Each source identifies its formula row, G column and J/mol units. Calibration dependencies
on Konings/Kovacs entropy and heat capacity are recorded; those copied handbook properties
retain their separate source holds. The native MINES G differences have warnings. LuF3 uses
the original LuF3 row; the native Lu-labelled YbF3 formula conflict remains documented.
Synthetic crystalline phases have the original XRD evidence and no inferred spacegroup.

Open NBS independently supplies four trifluoride enthalpies and CeF3 entropy. One CeF3
enthalpy is explicitly derived from its original G fit and open NBS entropy references,
with estimate status and unavailable total uncertainty. Independent property evaluations
can disagree with each other; no G-H-S consistency constraint is imposed.
Seven separate rare-earth trifluoride monohydrates retain their open NBS enthalpies.
Their unavailable G and S remain explicit. Fluoride solids enter calculations when a
buffered free fluoride activity is supplied, and complete hydrate formulas retain every water.

Two ferrihydrite records retain the original Majzlan et al. (2004) nominal Fe(OH)3 models,
distinguished by their 2-line and 6-line XRD character. Each retains the original formation
enthalpy, both published Gibbs bounds and both estimated entropy bounds. Bound observations
share a physical/model range; they are not independent measurements or a statistical sample.
The source's enthalpy uncertainty is propagated two standard deviations of the mean. Its
Gibbs uncertainty omits unknown entropy error, and the entropy range has no scalar uncertainty.
The ±0.6 entropy estimate for hypothetical ordered Fe(OH)3 is distinct from ferrihydrite.

Each phase has two explicit NBS-reference Gibbs estimates from `G=H-298.15*(S-S_elements)`,
using open NBS Fe(cr), H2(g) and O2(g) entropies. Lower-bound S=122.2 supplies the preferred
G as an explicitly labelled least-stable limiting case; the upper-S result remains an
alternative. This selection expresses a calculation policy, with no claim of a measured
central value. Derived Gibbs uncertainty and covariance are unavailable. Source H/S are
represented at nominal 298.15 K/1 bar with unquantified ambient-state corrections. Original
published G bounds retain unspecified pressure as `NULL` in `reported_thermochemistry`.
Their exact source conditions and interpretation are recorded in each source locator.

The distinct Gysi–Stefansson (2011) Psat model, borrowed Holland–Powell volume/heat capacity
and native MINES Gibbs variant retain separate source/state holds. Existing preferred values
are preserved. Both nominal ferrihydrite phases have balanced three-oxygen/three-hydrogen
formula units and formal Fe(III). They remain metastable to the existing goethite/water
reference across the tested bounds; omitting more stable solids exposes their range-sensitive
precipitation boundaries. Natural ferrihydrite with differing hydration, adsorbates,
substitution or aggregation requires its own phase model.

Two aqueous yttrium fluoride records distinguish YF²⁺ (one fluoride, charge +2) and
YF₂⁺ (two fluorides, charge +1). Their Gibbs energies and entropies are individually
verified author-published model outputs in Migdisov et al. (2016), Table 5, manuscript
p. 46 / OSTI PDF p. 47, attributed to Loges et al. (2013). Exact calorie-to-joule
conversions use 4.184 J/cal. The conventional HKF reference state is represented at
nominal 298.15 K/1 bar on the conventional ionic entropy scale. Full original 2013
fit methods, calibration references and numerical uncertainties remain source follow-ups.
The measured high-temperature constants retain their saturated-vapor-pressure state.

Both enthalpies are separately labelled new NBS-reference estimates from
`H=G+298.15*(S-S(Y,cr)-nF*S(F2,g)/2+q*S(H2,g)/2)`.
The positive-ion charge term accounts for the conventional `S(H+)=0` scale. NIST is
acknowledged; the derivations date from 6 October 2026 and use open NBS PDR data,
DOI 10.18434/M32124. Total uncertainty and covariance are unavailable. All six
observations have `source_verified_estimate` status and exact source/input locators.
Native MINES rounded G/S representations remain in the external ledger; native H
and its unresolved reference anchors retain their hold. Existing preferences are
preserved. These article-derived values use the individually cited research-fact
route; neither article is represented as an openly licensed database. The complexes
enter calculations when buffered free fluoride is selected.

The Perry–Gysi (2020) carbonate-source review adds independent anhydrous crystalline
NBS evaluations for Y₂(CO₃)₃, Sm₂(CO₃)₃, Nd₂(CO₃)₃ and La₂(CO₃)₃ Gibbs energies,
and Tb₂(CO₃)₃ and Pr₂(CO₃)₃ enthalpies. Each observation cites its exact row and column
in the openly released NIST PDR, DOI 10.18434/M32124, at 298.15 K/1 bar. Values use
the full two-metal/three-carbonate formula unit. NIST is acknowledged; kJ-to-J
conversions date from 6 October 2026. Source uncertainties and polymorph details are
unavailable, with no inferred crystal structure. The two enthalpy-only records retain
unavailable Gibbs energy and entropy and are excluded from equilibrium calculations.
The four Gibbs records enter calculations when buffered free carbonate is selected.

Perry–Gysi Appendix A.2 identifies its carbonate G/H values as inherited compilation
or separately cited calorimetry inputs; those native representations keep their source
holds in the external review. Its new Table 6 Gibbs models describe calcite solid-solution
endmembers at 200 °C/15.5 bar. Its carbonate heat capacities require separate property
and temperature-model support. These source states and model identities are retained
in the external candidate ledger. The independent NBS entries preserve all existing
preferences and do not assign an anhydrous evaluation to a hydrate or solid solution.

Nineteen Akinfiev–Diamond (2003) observations retain independent model evaluations for
aqueous CH₄, CO₂, N₂, NH₃ and H₂S. Six separately cited Table 1 Henry-solubility fits
produce Gibbs energies and absolute entropies through the rounded 298.15 K/1 bar
relations in Appendix A.4, using explicitly open NBS gas references. Six enthalpies
are new estimates from `H=G+298.15*(S-S_elements)` with open NBS elemental entropies.
Both H₂S fit ranges are retained separately, together with the original printed
below-200 °C entropy output, 29.96 cal/(mol K), converted using 4.184 J/cal.

All 19 observations have `source_verified_estimate` status and remain alternatives;
existing preferred values are preserved. Sources identify every fitted coefficient,
gas and elemental reference row, molal standard state, derivation and conversion date.
Entropy includes the gas entropy; the model's mole-fraction-to-molality conversion
is applied once. Published coefficient rounding limits precision, and total uncertainty
and covariance are unavailable. NIST is acknowledged for the open NBS PDR references,
DOI 10.18434/M32124. The original model's Hill/Glushko solvent-calibration dependency
is disclosed; no separate restricted calibration entries or copied Table 2 inputs
are added. These individually cited research facts do not confer an open licence
on the copyrighted paper. Native MINES reference variants remain externally held.

Verified aqueous benzene entropy is retained in the external candidate ledger pending
an eligible Gibbs energy, preserving carbon-screening coverage. Hydrogen, oxygen and
argon model outputs await component support; their values and source decisions are
also retained externally. Preferred calculations and periodic-screen coverage are
unchanged by this batch.

Eleven Wolery–Jové Colón (2017) observations retain new research evaluations for
Al³⁺, gibbsite and corundum, DOI 10.1016/j.gca.2016.09.028. Table 23 supplies two
recomputed mineral formation Gibbs energies. Table 24 supplies separate G/H/S
triplets for corrections to the Pokrovskii–Helgeson (1995) and Tagirov–Schott (2001)
models. These corrections preserve the gibbsite dissolution reaction G and S while
updating water and elemental references. Table 25 supplies a separate calorimetric
reevaluation of Al³⁺ G/H/S. Exact citations identify the public author manuscript's
pages 54–55, tables, rows and columns; G/H use the column-header kJ/mol units.

The calorimetric uncertainties remain the source's reported two-standard-deviation
intervals: 1623 J/mol for G, 862 J/mol for H and 4.610 J/(mol K) for S. Corrected
model rows have unavailable uncertainty. All observations have
`source_verified_estimate` status. The calorimetric H fills the previously missing
preferred Al³⁺ enthalpy; existing preferred properties are preserved. A warning
identifies the mixed preferred Al³⁺ G/S/H evaluations, which must be assessed
separately from each internally related source triplet.

These individually cited original research outputs follow the project's research-fact
route. Public manuscript access establishes access to evidence; article and report
licences require their own assessment. The numerical evaluations retain disclosed
USGS, SUPCRT92, CODATA and calorimetric dependencies. Unchanged inherited comparison
rows and calibration tables remain external, including the corundum H/S inputs.
The recomputed corundum G coincides with CODATA because its H/S inputs coincide.
Original Tagirov–Schott (2001) fluoride tables still await direct source verification;
the new corrected evaluations are attributed to Wolery–Jové Colón (2017).

Four silica models retain the Wolery–Jové Colón (2017) Table 20 reference corrections
to the Rimstidt (1997), Gunnarsson–Arnórsson (2000), Stefánsson (2001) and
Apps–Spycher (2004) evaluations. Eleven new corrected properties are attached to the
existing neutral aqueous H₄SiO₄ record. Their sources identify manuscript page 50,
each model row and property column, and the supporting calculation worksheets.
They use the authors' quartz, water and elemental reference convention at
298.15 K/1 bar, with `source_verified_estimate` status and unavailable total uncertainty.

Rimstidt's original G/H/S solubility-fit outputs are retained separately, verified
against the original publisher abstract, DOI 10.1016/S0016-7037(97)00103-8. Their
reported one-standard-deviation intervals are 610 J/mol for G, 542 J/mol for H and
0.49 J/(mol K) for S. The abstract's numerical content was retrieved through the
indexed publisher page; full original methods remain a source follow-up. Its
nominal 298.15 K/1 bar standard state is corroborated by the later original research
paper. The unchanged Rimstidt entropy in Table 20 links to this original observation.
The corrected G/H evaluations carry their own uncertainty interpretation.

The table's SiO₂(aq) columns represent the same models with two liquid-water formula
units removed. Their 12 property cells remain linked in the external review ledger
to the H₄SiO₄ observations. This preserves their source representation and avoids
adding a duplicate aqueous solute. The correction preserves quartz dissolution G/S
and recalculates final formation H from G/S. Related evaluations share source inputs
and must be assessed as models with dependencies. All 14 admitted observations
remain alternatives; existing preferred values and calculation results are preserved.
They follow the individually cited original research-fact route, with reference
dependencies disclosed and article licences assessed separately. Copied compilation
inputs and tentative silica-dimer corrections retain their external source holds.

KO₂ retains four additional federal evaluations: open NIST PDR formation G/H and
entropy at 298.15 K/1 bar, and the Bureau of Mines Bulletin 672 (1982), page 208,
formation H at 298.15 K/1 atm. Each is per mole of the full KO₂ formula unit.
The Bureau of Mines enthalpy cites D'Orazio–Wood (1965) and Gilles–Margrave (1956)
and equals the existing preferred enthalpy numerically; shared ancestry remains
possible. Its JANAF-derived entropy and formation G remain outside this import.

The historical NBS entropy is 116.7 J/(mol K), compared with the preferred
122.499 J/(mol K). The difference is close to the spin-½ entropy R ln 2.
Todd's original calorimetry began near 50 K; the full low-temperature integration
and magnetic correction remain under review. A warning records this hypothesis
and the convention limitation on the retained historical G/S evaluations.
Their `verified` status establishes the reported source values. Compatibility as
replacements requires a further review of their entropy basis. All preferred
values and the tetragonal I4/mmm phase record are preserved. The room-temperature
bulk-phase mapping is an explicit cross-source inference; historical specimen
identity remains open. A separate warning tracks the legacy formal oxidation
metadata; the balanced reaction retains four electrons and four protons per K.

The α-TiO record retains the original Beyer et al. (1982) entropy evaluation,
34.26 ± 0.07 J/(mol K), as an alternative. The Bureau of Mines study reports
the calorimetric sample's O/Ti ratio as 1.006 ± 0.002 and identifies its monoclinic
structure by powder XRD after one week of vacuum annealing at 1180 K. The authors
use their measured entropy for nominal α-TiO in the discussion on page 965.
The source locator preserves this nominal composition mapping, the sample-based
molar mass, and the published uncertainty interval. A correction to exact O/Ti=1
and a separate composition-mapping uncertainty remain unavailable.

Table 5 reports S(T)−S(0); page 965 explicitly uses the measured value as absolute
entropy. The authors extrapolate heat capacities below 5 K and omit the negligible
superconducting contribution below 1 K. Standard-state pressure is unspecified
and remains NULL; the calorimeter's helium backfill is recorded as apparatus
information. The CDC archive labels the study Public Domain; this import retains
one individually cited original research value. Its formation H/G results inherit
JANAF formation enthalpy and remain outside this import. The NBS TiO G/H/S
alternatives retain their original-specimen and evaluation-ancestry holds.
All preferred values, source IDs, species fields and phase records are preserved.

On 12 October 2026, the database gained 19 USGS Bulletin 2131 observations for
seven pure carbonate minerals: calcite, aragonite, vaterite, siderite,
rhodochrosite, strontianite and witherite. Printed pp. 25–26 give formation
Gibbs energies for all seven and entropies and formation enthalpies for six;
vaterite's missing properties in this table remain explicit. Each observation is at 298.15 K
and 1 bar, per mole of the full MCO₃ formula unit. Energy values and their
uncertainty intervals were converted from kJ/mol to J/mol. Entropies retain
J/(mol K). Source locators preserve the evaluation's numbered numerical parents.

The published uncertainty intervals are stored as reported. The source describes
calorimetric intervals as typically twice the standard deviation of the mean;
these intervals should retain their source-specific interpretation in uncertainty
analyses. Calcite, aragonite and vaterite remain separate phase records.

These minerals use the existing `carbonate-co3` reference and a buffered free
CO₃²⁻ activity. Enable that ligand to include them in calculations. A total
dissolved carbonate concentration requires a separate carbonate speciation model.
The balanced reaction has two electrons, no protons and one carbonate per metal.
Solubility products calculated with the selected aqueous-ion and ligand references
combine those evaluations with the USGS solid values. Native PHREEQC reaction
constants remain subject to their own source and standard-state review.

The default policy selects all 19 new properties. Earlier evidence and selections
are preserved. The resulting snapshot has 792 species and 2,588 observations,
with 700 selected Gibbs energies, 670 entropies and 520 formation enthalpies
before the following derivation batch.

The native carbonate reaction review adds six separately calculated G/H/S
alternatives for aragonite and vaterite from the original Plummer and Busenberg
(1982) solubility-fit equations. For dissolution to the same Ca²⁺ and CO₃²⁻
products, the aqueous reference terms cancel:
`G_phase − G_calcite = RT ln(K_phase/K_calcite)`.
Differentiating the original temperature expressions gives
`S_phase − S_calcite = −d(G_phase − G_calcite)/dT` and
`H_phase − H_calcite = (G_phase − G_calcite) + T(S_phase − S_calcite)`.
The reviewed USGS calcite G/H/S provide the separate formation anchors.

These estimates use a stated local constant-volume model for the 1 atm to
1 bar transfer. Original solid volumes give a relative G/H correction below
0.004 J/mol; the model assumes temperature-independent volumes and zero entropy
transfer. Source locators record the complete equations, coefficients, anchors
and pressure assumption. Fit-coefficient, shared-model and anchor covariance
are unavailable, so total uncertainty remains NULL. The derived aragonite entropy
differs from calorimetry and stays an alternative.

All six observations have `source_verified_estimate` status and class E under
the unchanged default policy. Vaterite gains estimated H and S; its selected
G remains the USGS point evaluation, 233.2 J/mol below the paired derived G.
These selected properties represent distinct evaluations, with a warning that
they do not establish a single fitted thermodynamic triplet. Earlier reported
values and selections are preserved. The current snapshot has 792 species,
2,594 observations, 700 selected Gibbs energies, 671 entropies and 521 formation
enthalpies. Default and carbonate-enabled diagrams and metal balances are
unchanged because the selected Gibbs energies are preserved.

The subsequent Sr/Ba anchor batch adds two verified NBS ion formation enthalpies
and 18 original-fit formation estimates for strontianite, witherite and aqueous
SrCO₃, BaCO₃, SrHCO₃⁺ and BaHCO₃⁺. The two bicarbonate complexes are new species.
NBS CSV logical records 9635/9932 supply Sr²⁺/Ba²⁺ G/H/S; records 1661/1673
supply CO₃²⁻/HCO₃⁻ G/H/S. Each source locator records the original rows,
columns, values, units and reference conventions.

The original 1984/1986 reaction fits use 1 atm. The new estimates explicitly
assume a locally pressure-flat balanced reaction (`ΔV_r(T) = 0`) over the
1.01325-to-1 bar interval. Reaction pressure corrections to G/H/S are zero
in this approximation. The sensitivity of G to an actual constant reaction
volume is −0.001325 J/mol per cm³/mol; the locator's 100 cm³/mol example
is illustrative, with no certified bound on the pressure error. Actual
reaction-volume temperature dependence and total fit/reference covariance
remain unavailable, so uncertainty is NULL. This assumption covers local
298.15 K/1 bar estimates. Exact native pressure transfers stay in the external
review. Original-study metal-ion reevaluations are separate from these NBS anchors.

For each fitted reaction, `ΔG = −RT ln K`, `ΔH = RT² d(ln K)/dT` and
`ΔS = (ΔH − ΔG)/T`. Association formation properties add the reaction
properties to the ion/ligand anchors; mineral dissolution subtracts them.
Balanced charges preserve the conventional aqueous H⁺ reference. Bicarbonate
complexes use one `carbonate-co3` ligand and one core hydrogen, giving two
electrons and −1 proton per metal in the transformed formation reaction.
The original association constants are reproduced with the NBS carbonate
protonation reference under this local approximation.

All earlier evidence is retained. The unchanged default policy selects the
original-fit estimates over correlations for aqueous SrCO₃/BaCO₃, changing
six preferred G/H/S fields. Eight previously absent preferred fields become
available: Sr²⁺/Ba²⁺ H and both bicarbonate-complex G/H/S triplets. Selected
solid mineral values stay unchanged. The 74 default ligand-free diagrams
are unchanged; carbonate-enabled Sr/Ba diagrams incorporate the new complexes
and selected association fits. Their aqueous ratios and closed-metal balances
are checked against the original rounded point constants. Current totals:
794 species, 2,614 observations, and 702/673/525 selected G/S/H fields.

The Fe/Mn original-source checkpoint retains four further observations.
Open NBS CSV logical records 5804/6291, column 7 (zero-based), supply Fe²⁺
and Mn²⁺ formation enthalpies of −89.1 and −220.75 kJ/mol, converted to
−89,100 and −220,750 J/mol. Both apply at 298.15 K/1 bar, with the
conventional aqueous H⁺ reference and unavailable uncertainty. The Fe²⁺
preferred G/S remain the later Parker/Khodakovskii values; its new NBS H
belongs to a separate evaluation. Each property's source stays visible.

Original USGS calorimetry in Robie, Haselton and Hemingway (1984), pp. 353–354,
Tables 5–6, reports pure-endmember entropies of 98.03 ± 0.10 J/(mol K)
for rhodochrosite and 95.47 ± 0.15 J/(mol K) for siderite. The authors
corrected the measured specimens' minor carbonate impurities before integrating
and smoothing their heat capacities. These source-verified observations retain
their published precision and intervals. Their pressure is unspecified (NULL);
the 5 kPa helium calorimeter fill is recorded as apparatus information.
They share an experimental lineage with the stored later critical evaluations,
whose explicit-1-bar entropies remain preferred. The source warning records
that covariance and uncertainty conventions are source-specific.

The accompanying native-source register distinguishes crystalline siderite
(WATEQ species 94) and rhodochrosite (564) from separate synthetic/disordered
evaluations (9 and 190). A blank reaction enthalpy retains its missing-evidence
status. The original Nordstrom1990 abstract specifies 1 bar; its numerical
chapter tables and per-property upstream ancestry remain held outside the
release. Reaction H is kept distinct from formation H in this review.

All previously stored rows and preferred values are preserved; two missing
ion H fields become available. All 74 default diagrams and six carbonate-enabled
Fe/Mn diagrams and metal balances are unchanged. The current snapshot has
794 species, 2,618 observations and 702/673/527 selected G/S/H fields.

The calcium aqueous-association continuation adds seven observations: the
missing Ca²⁺ formation enthalpy (−542,830 J/mol, open NBS CSV logical record
9196) and six original-fit G/H/S alternatives for existing CaCO3(aq) and
CaHCO3+ records. Plummer and Busenberg (1982), original numerical abstract
equations 4–5, supply the association functions. Their exact printed
bicarbonate coefficient is 0.31294. Fit derivatives give reaction H/S;
open NBS ion and ligand properties give the separate formation anchors.
These class E estimates use the documented local pressure-flat approximation
and NULL total uncertainty. Miron formation recommendations remain preferred.

WATEQ4F (1991), printed p. 26, lists the same association functions with
reaction-enthalpy point entries of 5.410 kcal/mol for CaHCO3+ and 4.030 kcal/mol
for CaCO3(aq). The function derivatives at 298.15 K give approximately
2.692 and 3.545 kcal/mol respectively. Their source-specific discrepancy is
recorded; the new estimates consistently use the original fit derivatives.
Current native WATEQ4F/Tipping_Hurley files instead list approximately 2.69
and 3.545 kcal/mol. Native pressure, reference-component and model variants
remain separate from the admitted NBS-anchored formation estimates.

All prior observations and recommendations are preserved. Ca²⁺ H fills one
missing field; all default and checked carbonate diagrams remain unchanged.
Current totals: 794 species, 2,625 observations and 702/673/528 selected G/S/H.

The magnesium carbonate checkpoint adds four pure mineral records with all
12 G/H/S properties from USGS Bulletin 2131, p. 25, at 298.15 K/1 bar:
magnesite MgCO3, nesquehonite MgCO3(H2O)3, hydromagnesite
Mg5(CO3)4(OH)2(H2O)4 and artinite Mg2(CO3)(OH)2(H2O)3. Properties are
per complete formula unit. Their metal/carbonate counts are 1/1, 1/1, 5/4
and 2/1; core oxygen/hydrogen counts are 0/0, 3/6, 6/10 and 5/8.
These produce two electrons per metal and proton coefficients 0, 0, 0.4
and 1 per metal. Hydration water therefore cancels against the water reference
in the transformed potential. Formula units and water terms are checked using
independently balanced dissolution boundaries and closed-metal concentrations.

Three original entropy alternatives retain the published precision, experimental
lineage and unspecified source pressure (NULL): magnesite 65.09 ±0.13 J/(mol K),
nesquehonite (46.76 ±0.14) ×4.184 J/(mol K), and hydromagnesite
(120.38 ±0.37) ×4.184 J/(mol K). The original hydromagnesite authors assumed
zero residual entropy for an ordered compound; this absolute-entropy interpretation
has `source_verified_estimate` status. The later USGS critical entropies remain
preferred. Original and later representations share calorimetric lineage;
their covariance is unavailable.

Open NBS Mg²⁺ H of −466,850 J/mol fills a missing field. Open NBS MgHCO3+ G
of −1,047,200 J/mol becomes preferred under the unchanged policy's class B
family ordering; the earlier Miron G of −1,048,857 J/mol remains stored.
The selected complex G/H/S combine distinct evaluations and carry a source-basis
warning. No policy override or exclusion is introduced.

This checkpoint adds 17 observations and 13 missing selected properties while
preserving every earlier row. The 74 ligand-free diagrams are unchanged.
Carbonate-enabled magnesium mass balances include the four new solids and can
change precipitation substantially; the independently checked formula-unit,
hydration and proton balances remain conserved. Native four-Mg hydromagnesite,
mixed Ca/Mg phases, isotope models, association originals and exact native
pressure/reference transfers remain separate source/model follow-ups.
Current totals: 798 species, 2,642 observations and 706/677/533 selected G/S/H.

The subsequent magnesium mineral-variant checkpoint adds seven observations and
two crystalline compositions. Original artinite absolute entropy is
(55.67 ±0.16) ×4.184 = 232.92328 ±0.66944 J/(mol K), with unspecified pressure.
The authors add a 1.38 cal/(mol K) configurational residual term to the measured
54.29 cal/(mol K) increment and assume that disorder persists to zero temperature.
The absolute value has `source_verified_estimate` status; the calorimetric increment
stays external. The critical artinite entropy remains selected. The two existing
USGS artinite energy locators now correctly identify parent reference 169 as
Hemingway and Robie (1973), USGS Journal of Research 1, 535–541.

Open NBS supplies three magnesite properties and Gibbs energies for nesquehonite,
lansfordite and the crystalline composition Mg4(CO3)3(OH)2(H2O)3. The last two
are new species with G only. Lansfordite has five hydration waters, metal/carbonate
counts 1/1 and core O/H counts 5/10. The four-Mg composition has counts 4/3 and
core O/H 5/8; its crystal structure and mineral name remain unspecified. It is
stored separately from the five-Mg hydromagnesite record. Both use their complete
source formula units and two electrons per metal.

The unchanged class B ordering selects older NBS magnesite G/H/S and nesquehonite
G over the stored USGS values. Magnesite G changes from −1,029,500 to −1,012,100
J/mol, H from −1,113,300 to −1,095,800 J/mol and S from 65.1 to 65.7 J/(mol K).
Nesquehonite G changes from −1,723,800 to −1,726,100 J/mol. All earlier numerical
evidence remains stored. The Mg table was prepared in 1967; source-network
dependencies and missing uncertainties remain explicit. This retention does not
establish that the older values improve the later critical evaluations.

With the same selected ion and carbonate references, the magnesite dissolution
log10 K changes from −8.21477 to −5.16642. The 74 ligand-free diagrams are
unchanged, while carbonate-enabled magnesium precipitation changes substantially.
Independent dissolution-boundary and closed-metal checks verify full hydration,
basic-carbonate proton terms and conservation. Current totals: 800 species,
2,649 observations and 708/677/533 selected G/S/H.

The original 1973 formation-input review adds four local H/G estimates for
nesquehonite and five-Mg hydromagnesite. The source's oxide-formation heats at
298.15 K are −29,780 and −120,310 cal/mol. Multiply by 4.1840 J/cal and add
the stoichiometric enthalpies of MgO(cr), CO2(g) and H2O(l) from the open NBS
PDR release: −601,700, −393,509 and −285,830 J/mol. The resulting full-formula
enthalpies are −1,977,298.52 and −6,515,063.04 J/mol.

G = H −TΔfS uses the original compound entropy with licensed elemental S values
for Mg, graphite, O2 and H2: 32.68, 5.740, 205.138 and 130.684 J/(mol K).
The corresponding G estimates are −1,723,798.819996 and −5,864,394.767348 J/mol.
All four have `source_verified_estimate` status and NULL total uncertainty.
They explicitly assume condensed-phase reaction H and mineral S are pressure-flat
over 1 atm to 1 bar; ideal-gas H is pressure-independent. The original entropy
and specimen/temperature-correction assumptions and shared covariance remain
explicit. Existing higher-ranked mineral properties remain selected.

The original printed formation outputs remain outside this import: the 1968
MgO auxiliary H/G references combine Coughlin with JANAF, and elemental Mg
entropy points to the commercial Hultgren compilation. Artinite has additional
reaction-cycle conflicts: corrected solution heats sum to −43,227 cal/mol at
303.15 K, versus the reported −43,329; the abstract's −45,132 cal/mol at 298.15 K
also differs from the main text's −43,132. Artinite reconstructions stay held.

The original 1973 authors identify the four-Mg hydromagnesite formula as incorrect
and use the five-Mg composition. The historical four-Mg NBS row remains stored;
its phase identity is `reported_composition_disputed`. A source-specific policy
exclusion prevents calculation use pending independently verified evidence for
that exact crystalline composition. There are now 43 overrides and three
exclusions; policy fingerprint `f77a781b3168`. All earlier numerical evidence is
preserved. Current totals: 800 species, 2,653 observations and 707/677/533 selected
G/S/H. The 74 default diagrams and five checked magnesium carbonate diagrams and
closed-metal balances are unchanged by this checkpoint.

The complete 1965 magnesite report supplies a separate apparent-solubility
alternative. Its Eq. 21 uses MgCO3(cr) + CO2(g) + H2O(l) = Mg²⁺ + 2HCO3⁻,
K = 6.3×10⁻⁶ at 298.15 K and 1 atm CO2. The local reconstruction uses
ΔrG(1 atm) = −RT ln K and ΔrG(1 bar) = ΔrG(1 atm) + RT ln(1.01325), with
an exact ideal-CO2 reference term of 32.630478 J/mol. Condensed and aqueous
standard Gibbs terms are assumed pressure-flat over this small pressure interval;
exact reaction-volume evidence is unavailable.

Open NBS Mg²⁺, HCO3⁻, CO2(g) and water G values of −454,800, −586,770,
−394,359 and −237,129 J/mol give local MgCO3 G = −1,026,570.044041 J/mol.
The observation has `source_verified_estimate` status and NULL total uncertainty.
Robie explicitly cautions that agreement with decomposition results may be
fortuitous because aqueous MgCO3 complexing matters. The stored alternative
therefore retains the source's apparent free-ion model and outstanding specimen,
ionic-strength and complete activity/speciation review.

The original decomposition fit remains held for new admission because its CO2
thermal functions cite JANAF. The source's later Eq. 22 and Eq. 25 K/G pairs
are numerically inconsistent and supply no input to this reconstruction.
Every earlier row and preferred value remains intact; all 74 default diagrams
and five checked carbonate diagrams/metal balances are unchanged. Current totals:
800 species, 2,654 observations and 707/677/533 selected G/S/H.

The original Christ and Hostetler (1970), American Journal of Science 268,
439–453, DOI 10.2475/ajs.268.5.439, supplies additional context for magnesite.
Its experimental activity-product pK is 9.1 ±0.3 at approximately 90°C;
the assigned interval encompasses specimen differences. The calculated values
are 9.29 at 90°C and 8.09 at 25°C. Table 3 adopts the solid formation G,
so the 25°C result provides a forward consistency calculation. It supplies no
independent 298.15 K formation-energy observation.

The experimental CO2-pressure calculation uses CRC water-vapour data, and the
adopted solid G inherits the previously reviewed JANAF-dependent 1965 fit.
These outputs remain in the external source review pending eligible independent
supporting inputs and a compatible temperature/pressure reconstruction. The
charge-balance argument concerns dilute 90°C experimental solutions and supplies
no fitted MgCO3(aq) or MgHCO3+ association constant. The earlier apparent-solubility
complexing caveat remains applicable. This review adds zero thermochemical rows;
the database counts, recommendations and paper numbers above are preserved.

The magnesium association source review traces Nordstrom et al. (1990),
DOI 10.1021/bk-1990-0416.ch031, Table 2 III, to Siebert and Hostetler (1977),
American Journal of Science 277, 697–715 and 716–734. Both original studies
were recovered. Their Mg²⁺ activity-coefficient calibrations use MgCl2 data
from the commercial Harned and Owen (1958) compilation. The carbonate study
also uses ion-size parameters from Klotz (1964) and the bicarbonate model.
These supporting inputs remain excluded from new copying under the open-source
import rules. Licensed formation anchors alone leave this calibration ancestry
unresolved; the original fits and six candidate formation estimates stay external.

At 298.15 K, the later carbonate and bicarbonate association functions give
log10 K = 2.9796605 and 1.06821589. Their derivatives give reaction enthalpies
of +11,351.293 and +3,288.207 J/mol. The original authors' electrostatic-model
dissociation enthalpies, with their sign reversed for association, are +8,439
and +4,987.3 J/mol. Preserve these as distinct evaluations with separate model
ancestry. The carbonate paper prints a Mg²⁺ size parameter of 5.5 Å, while the
bicarbonate paper prints 6.5 Å; an independent reconstruction must resolve
this difference. The original raw measurements and source uncertainties are
kept in the external review.

Malmberg and Maryott (1956), original NBS Journal of Research 56, 1–8,
DOI 10.6028/jres.056.001, supplies an independently recovered water-dielectric
polynomial. This resolves retrieval of that supporting source. The activity
calibration, exact later refit, uncertainty and native pressure/reference models
remain follow-ups. All 21 reviewed native association representations retain
explicit holds. This checkpoint adds zero observations and preserves the
800-species, 2,654-observation database, selected properties and paper numbers.

The NEA02g3a original hydride review confirms that bulk ZrH quantities belong
to a multiphase assemblage at 298.15 K. They remain in the external ledger
until a validated representation is available. The existing epsilon-ZrH2
record and all release counts are preserved. See [the source review](sources/nea-zirconium-hydride-assemblage.md).

NEA02g4b adds three original 323.15 K sodium-zirconosilicate G observations
alongside the three NEA evaluations. Original intervals and unspecified
pressures are preserved. Six observations across three species remain
excluded from 298.15 K selection; no thermal conversion or new preferred
property is claimed. See [the review](sources/nea-zirconium-temperature-review.md).

R11d adds two local nickel hydrosulfide formation-G estimates from original
PSI evaluations with retained NEA/NBS ion anchors. NiHS+ keeps its preferred
NEA observation; Ni(HS)2(aq) fills one missing property.
`source_reuse_R11d_PSI_hydrosulfide` records the individual-numerical-fact
route, independently open NBS input and carried NEA input terms.
`R11d_nickel_hydrosulfide_derivations` retains reaction constants, stated
widths, full input IDs, standard-state assumptions and the HS-/S2- conversion.
See [the source review](sources/psi-nickel-hydrosulfides.md).

R11e adds eleven observations: selected NEA annabergite G/H/S, qualified
local bicarbonate/silicate G estimates and two complete local pyrophosphate
G/H/S variants. The latter preserve alternative G observations while filling
H/S gaps. `source_reuse_R11e_PSI_nickel`,
`source_permission_NEA_TDB_Ni_R11e` and `R11e_nickel_derivations` retain
separate reuse bases, complete inputs, approximate-source qualifications and
reference-cycle differences. Every previous row and preferred value remains.
See [the ten-route source review](sources/psi-nickel-carbonate-silicate.md).

R11f adds seven observations: four historical tin G alternatives and an original
crystalline burtite G/H/S triplet. Metadata `R11f_tin_derivations` retains full
formulas, native water normalization, original reaction widths and local inputs.
`source_reuse_R11f_tin_original_results` records the separate isolated-original-
numerical-facts basis and carried NEA input obligations. The burtite article is
CC BY-NC-ND; publication expression stays external. See [tin source routes](sources/tin-original-routes.md).

R11g adds eight local palladium G observations on six new aqueous species, with
two historical hydrolysis alternatives retained. `R11g_palladium_derivations`
records original steps, native water normalization, open NBS anchors and local
medium approximations. `source_reuse_R11g_original_palladium` records the limited
original-facts route and separate chloride/solid holds. One neutral free-ammonia
reference matches the existing preferred open NBS NH3 observation. Two justified
policy overrides select substantive 2023 hydrolysis revisions while preserving
their 2002 alternatives; the policy now has 46 overrides and 10 exclusions.
See [palladium source routes](sources/palladium-original-routes.md).

R11h adds six original-evaluation local europium G observations: crystalline
hydroxide, two fluoride alternatives, nominal crystalline hydroxycarbonate, and
two monosilicate variants. Two species and two preferred G properties become
available; four alternatives remain. `R11h_europium_derivations` retains inputs,
source intervals and native/full water transformations;
`source_reuse_R11h_original_europium` records reuse scope and precise
amorphous-source/simple-carbonate-hydration holds. See
[europium source routes](sources/europium-original-routes.md).

R11i retains four nominal ferrihydrite model alternatives from NEA2013: two
adjusted formation enthalpies, six-line entropy, and local six-line formation G
from calculated solubility. All are `source_verified_estimate`; NEA explicitly
qualifies these suggestions as outside its normal selected set. Metadata
`source_reuse_R11i_iron` and `R11i_ferrihydrite_derivations` preserve OECD terms,
phase scope, exact inputs, shared model ancestry and separate native-route holds.
The unchanged policy chooses three H/H/S alternatives; existing G overrides remain.
See [iron source routes](sources/iron-hydrolysis-carbonate-routes.md).

MP17a adds the corrected open NBS HCoO2- Gibbs observation, -345500 J/mol,
from logical CSV record 5482, column 9. The source asterisk marks the 1989
erratum correction. The unchanged policy selects this class-B value and retains
the Shock1997 G/S observations; coverage counts remain unchanged. Metadata
`source_reuse_MP17_cobalt_check` preserves the exact cell, open licence,
correction trail, historical values and the separate hafnium source hold.
See [cobalt and hafnium source review](sources/mp-cobalt-hafnium-check.md).

R11j adds 27 original silicate observations, five species and one H2SiO4(2−)
free reference, filling seven properties while preserving all earlier preferred
IDs. NEA selected auxiliary G/H/S and original PSI/Nagra reaction estimates
retain separate source terms and reference bases. The alkaline-Al 20°C/1.2M
constant stays held. Metadata `source_reuse_R11j_silicates` and
`R11j_silicate_observations` record the sources and arithmetic.
See [the silicate source review](sources/silicate-original-routes.md).

R11k adds 12 observations for two aqueous diphosphate ions, filling six
properties. It aligns the existing free-pyrophosphate reference with preferred
NEA2003 G while preserving the old NBS pin in metadata and as an observation.
All prior observations and preferred IDs remain. Metadata
`source_reuse_R11k_pyrophosphate`, `R11k_pyrophosphate_observations` and
`R11k_pyrophosphate_reference_history` preserve sources, cycles and the reference
change. See [the pyrophosphate review](sources/pyrophosphate-original-routes.md).

R11l reviews the final 13 original-source routes and adds 46 observations,
10 species and 26 available properties. Radium becomes the 75th supported
system. The unchanged policy now selects NEA G for sulfide and iodic acid;
their former NBS observations remain. Free sulfide and cyanide references align
with selected physical-ion G; metadata `R11l_reference_history` preserves both
complete former pins. `source_reuse_R11l_original_routes`,
`R11l_original_route_observations` and `R11l_coverage_history` retain source
conditions, derivations, alternatives and the previous radium coverage row.
CN/HCN require an explicit N2 reservoir. Nb2O5 retains the NBS high-temperature
phase label. Native finite-I niobium and synthetic MnCO3 remain separate
scientific holds. See [all 13 decisions](sources/final-original-routes.md).

R11m adds a distinct precipitated MnCO3 record with two observations: original
Garrels1960 solubility-derived G, normalized from 1 atm to 1 bar with the NEA
standard-state prescription, and open NBS precipitated-material H. The raw G,
original pressure, +48.94571697 J/mol correction, specimen limitations and
mixed-source scope remain in metadata `R11m_precipitated_MnCO3_observations`.
`source_reuse_R11m_precipitated_MnCO3` and `R11m_native_route_history` preserve
reuse and route decisions. Earlier rows, preferred IDs and policy remain.
The later native reaction constant retains its original-table follow-up.
See [the synthetic manganese carbonate review](sources/synthetic-manganese-carbonate.md).

R11n adds twelve original Peiffert2010 fitted-model G/H/S observations at infinite
dilution, including three new hydroxylated ions. The neutral Nb(OH)5 evaluation
is normalized by subtracting two source-water properties to the existing HNbO3
identity. All earlier observations remain. Three finite-I NBS G observations are
preserved and excluded from standard-state selection; no I=1 to I=0 correction
is inferred. Metadata `R11n_niobium_observations`, `source_reuse_R11n_niobium` and
`R11n_niobium_route_history` record exact source cells, model intervals, water
normalization, original numerical-facts reuse and the source's oxide-reference
assumption. Source intervals retain their quoted meaning. The old solid identity
is retained separately. See [the niobium review](sources/niobium-standard-state.md).

R11t qualifies niobium phase identity with the original Peiffert XRD footnote
and independent Waring1973 B-phase measurements. Metadata
`R11t_niobium_phase_review` records the reported cells, source/reuse evidence,
unresolved absolute B reference and the archived original NBS phase note.
Five warnings expose the nomenclature conflict. One phase evidence summary
is corrected; the source label and unresolved identity remain. Thermochemical
observations, preferred values and policy rules are unchanged.

R11u adds four class-E supplemental hexaniobate G estimates on four aqueous
records with six Nb atoms each. All previous observations and preferred
values remain. Metadata `R11u_alkaline_niobium_review`,
`R11u_hexaniobate_observations` and `R11u_alkaline_niobium_holds` retain
original PSI author SIT outputs, the pinned neutral/water inputs and the
weak absolute-link, source-condition and uncertainty qualifications.
The existing mass-balance solver explicitly excludes these polynuclear
aqueous species. Conditional sodium-salt thermochemistry and broader closed
alkaline balances remain open. See [the alkaline-niobium review](sources/niobium-alkaline-models.md).

R11o adds two locally derived G alternatives from Brown/Matyskin/Ekberg2022
Table1 evaluated solid solubilities under its verified CC BY4.0 licence.
The current open NBS Ra2+/anion inputs, exact AOP/PDF locators, partial logK
intervals and pressure-flat approximation are retained in metadata
`R11o_radium_observations`. `source_reuse_R11o_modern_radium` records credit,
licence/change notices and reference ancestry; `R11o_radium_source_holds`
keeps the original2019 full-table/thermal follow-up and other holds separate.
The policy selects the modern carbonate alternative; sulfate retains NBS G.
Every earlier row remains. See [the modern radium review](sources/modern-radium-fits.md).

R11p adds one qualified nominal-endmember G estimate adapted from the CC BY4.0
main article by Matyskin et al.2023, Table6. Metadata
`R11p_radium_carbonate_observations` preserves the two identical fit labels,
fit and systematic-adjusted intervals, sample composition limits, actual bath
and nominal table temperatures, and open ionic anchors. The total G interval
remains unavailable. `source_reuse_R11p_experimental_radium_carbonate`
separates the main-article licence from the excluded CC BY-NC4.0 supplement;
`R11p_radium_carbonate_holds` records exact-phase, thermal and refit follow-ups.
All prior alternatives remain; ordinary class E ranking selects the2023 estimate.
See [the experimental carbonate review](sources/experimental-radium-carbonate.md).

R11q adds four historical radium-solid H/S estimates after verifying the
explicit dissolution-enthalpy sign correction in Hummel etal.2002, pp300–301.
The original1985 magnitudes and same-evaluation logK values are combined
with checked open non-SRD NBS ionic anchors. Metadata
`R11q_radium_solid_thermal_observations` retains inputs, equations and source
locators; `source_reuse_R11q_radium_solid_thermal` records the carried scoped
individual-numerical-facts route. Neither complete publication is asserted
open licensed. Carbonate gains preferred H/S; every earlier preferred ID
remains, including modern carbonate G. The historical entropy uses the
original G variant; no new temperature model is established by the mixed
selected properties. `R11q_radium_solid_thermal_holds` carries modern phase,
thermal and independent-source holds. See [the signed-enthalpy review](sources/radium-solid-enthalpies.md).

R11r adds four qualified higher-aluminium-fluoride H/S estimates and one
open NBS Al3+ enthalpy observation. Metadata
`R11r_aluminium_fluoride_thermal_observations` retains the exact cumulative
calorimetric basis, finite-medium-to-I0 assumption, reference cells, existing
G observation IDs and derived entropy equations. Original mixed-medium
entropy values are excluded. Total H/S intervals remain unavailable.
`source_reuse_R11r_aluminium_fluoride_thermal` records the carried original
numerical-facts route, exact source access basis and open non-SRD NBS release.
The AlF5/AlF6 additions fill four fields; Al3+ H changes under ordinary class B
ranking while earlier estimates remain. Every prior G/S preferred ID remains.
`R11r_aluminium_fluoride_thermal_holds` records rigorous finite-medium/interval
and original full-resolution article follow-ups separately. See
[the higher-AlF thermal review](sources/aluminium-fluoride-thermal.md).

R11s adds one synthetic-MnCO3 G alternative from the original selected
logKsp=-10.39, checked in original indexed1990 chapter text and the retrieved
primary USGS1991 report. Metadata `R11s_native_synthetic_manganese_observations`
retains the source acid polynomial, native.06115 reconstruction, source-equivalent
bicarbonate reference, current-reference residual and open ionic anchors.
The nominal synthetic material remains distinct from crystalline rhodochrosite.
The new G becomes preferred; every earlier observation and other preferred ID
remains. `source_reuse_R11s_native_synthetic_manganese` records the carried
USGS numerical-fact/federal-evaluation and open NBS routes;
`R11s_native_synthetic_manganese_holds` retains exact specimen and original
full-resolution archive requirements. No synthetic reaction H, S or thermal
fit is inferred. See [the native synthetic-material review](sources/native-synthetic-manganese.md).

R08 adds 250 observations and 116 species, filling 198 fields. Original
NASA atomic entropies, open neutral-atom NBS observations, two local G
estimates and nominal Fe0.947O alternatives remain separate observations.
Metadata `R08_NASA_source_review`, `R08_NASA_observations` and
`R08_NASA_source_holds` retain licence scope, exact cells, corrected formula
evidence and source/range holds. New gases require explicit inclusion;
charged-gas energies remain missing. All previous preferred values remain.
See [the NASA source review](sources/nasa-thermochemistry.md).


## R09 Cemdata18 hydrate evaluations

R09 adds 153 original, source-linked observations and 53 species, filling
153 missing properties under the unchanged policy. Metadata
`R09_Cemdata18_source_review`, `R09_Cemdata18_observations` and
`R09_Cemdata18_source_holds` preserve original Table 1 locations, complete
formulas, fixed-endmember assumptions, buffered references and reuse routes.
All earlier observations and preferred values remain. The external ledger
classifies 822 direct/reaction property slots; joint solid solutions and
inherited support data retain separate holds. See [the source review](sources/cemdata18.md).


## R10 Heracles original-source routes

R10 adds 60 observations and 25 species, filling 60 properties under the
unchanged policy. Original NEA selected selenide G/H/S remain distinct from
Heracles-derived Gibbs energies and missing selected cells. The new neutral
`elemental-se-cr` buffer pins an existing standard-state observation;
secondary Se remains externally buffered. A separate original 2024 RuTe2
EMF evaluation retains its extrapolation and unresolved-polymorph
qualifications. Metadata `R10_Heracles_source_review`,
`R10_Heracles_observations` and `R10_Heracles_source_holds` preserve source
versions, bibliography, full formulas and independent reuse routes. The
external ledger classifies 2,664 slots across 888 records. See [the source
review](sources/heracles.md).

## R11 completed PSI/Nagra inventory and original USGS minerals

R11v adds eight observations and two species: original USGS G/H/S for ordered
dolomite and kaolinite, plus two original 1994 dolomite G/H alternatives.
Six additional properties become available. All earlier evidence and preferred
values remain under the unchanged selection policy. The finite 3,830-slot,
440-reaction inventory has explicit source and scope decisions; unresolved
original-property, version, phase and scientific holds remain separate.

The new records use existing free Ca/carbonate and aqueous-silica reservoirs,
full formula units, and primary Mg/Al inventory balances. The USGS public-domain
route, source pages, shared experimental ancestry, quoted widths and component
limits are recorded in metadata `R11v_PSI_Nagra_completion`,
`R11v_USGS_observations` and `R11v_source_and_scientific_holds`.
See [the source and reaction review](sources/psinagra-completion.md).

## R12 SUPCRT versions and original USGS mineral evaluations

R12 compares all eight pinned SUPCRT variants: 11,350 record representations,
34,050 G/H/S slots and 28 version pairs. Every distinct representation has
an original-source and scope decision, with completed R06 reviews carried.
Molar-basis differences, including doubled enstatite and ferrosilite formulas,
remain explicit. Direct bulk numerical rights and original source holds stay
separate from compatible mirror comparisons.

The batch adds 75 original USGS observations and 25 named phases, making
75 properties available. All earlier rows and preferred values remain under
the unchanged policy. Twenty phases have named SUPCRT counterparts; five
are adjacent original USGS additions. Complete formulas, distinct polymorphs,
quoted intervals and property-specific ancestry are retained. Existing silica,
Ca and Na reservoirs support the component minerals; primary inventories
remain closed with secondary activities externally prescribed. All 75 default
maps and uncertainty masks remain. See [the source and version review](sources/supcrt-versions.md)
and metadata `R12_SUPCRT_version_review`, `R12_USGS_observations` and
`R12_source_and_scientific_holds`.

## R13 specialized PHREEQC review and open NBS salt properties

R13 classifies all 4,524 scoped reactions and 15,298 noncomment lines across
five specialized files and model sections in the other nine pinned files.
Interaction, isotope, surface, humic, exchange and kinetic parameters remain
linked to their original files. No specialized parameter is imported as a
formation property. Existing source reviews and independent holds carry forward.

The batch adds 26 independently verified open non-SRD NBS observations on
12 crystalline salt records, filling 26 properties. Five records retain H only;
missing G/S stays explicit. All previous rows, preferred values, 75 default
phase maps and uncertainty masks remain under the unchanged policy. Hydrate
water, full formula units, source conditions and unresolved crystal identities
are retained. Existing chloride/sulfate/Na reservoirs remain externally
prescribed. See [the source and model review](sources/phreeqc-specialized.md)
and metadata `R13_PHREEQC_specialized_review`, `R13_NBS_observations` and
`R13_source_and_model_holds`.

## R14 ThermoHub release review and NEA ancillary observations

R14 pins the v1.2.0 archive, tag and repository against a 24 October 2026
catalog cutoff. All 23 graph collections are byte-identical; nine substance
families contain 9,039 records and 27,117 G/H/S slots. The explicit repository
GPL route and discrepant deposit CC BY metadata remain separate from
original numerical-source decisions. No graph scalar enters this batch.

Fourteen independently verified NEA2024 Table III-1 p.47 observations add
six solids and fill four G, four S and six H properties. All earlier SQL
rows and selections remain. The selected borax and KHCO3 enthalpies retain
missing G/S; quoted approximately 95% uncertainty widths retain their
interpretation. Complete source formulas, phase identities, buffered
carbonate/phosphate/sodium references and OECD downstream acknowledgment
requirements accompany the observations. No reference, policy or runtime
model changes. Metadata keys are `R14_ThermoHub_release_review`,
`R14_NEA15_observations` and `R14_source_and_version_holds`.
See [the source review](sources/thermohub-releases.md).

## R15 hydrosulfide observations and sulfur representation

R15 adds 38 observations on nine new aqueous species and existing Zn2+,
filling 28 properties (9 G, 9 S and 10 H). Original 2001 and verified 2010
author fits retain all genuine variants; unchanged repetitions are
deduplicated. The unchanged policy selects 2001 where eligible under its same-author
earliest-publication tie-break. AgHS H selects 2010 because its 2001 derived
H is held. Three independent PSI 2023 zinc regressions
yield nine local G/H/S estimates with open NBS anchors. Missing Zn2+ H
is added directly from logical record 4023. The disputed 2001 AgHS H and 2010 AuHS H remain outside production.

All sulfur uses the unchanged free-S2− reference. Residual H and charge
preserve exact HS stoichiometry. Current S2−/HS− G imply pKa
19.028524733842467 at 298.15 K; fixed free and one-acid unbound reservoirs
retain their documented scope. Primary balances keep sulfur externally
prescribed. Native Zn charges 16/23/30, unverified 2014 numerical cells,
full closed sulfur and ligand thermal models retain explicit holds.
Source-specific numerical-facts/NBS routes and existing OECD downstream
terms remain separate. Metadata keys: `R15_hydrosulfide_source_review`,
`R15_hydrosulfide_observations`, `R15_chemistry_support` and
`R15_source_and_model_holds`.
See [the source and calculation review](sources/hydrosulfide-complexes.md).

## R16 Thermoddem rights review and independent NBS chloride cells

R16 adds 64 original open non-SRD NBS observations on 24 crystalline source
rows, adding 15 species and filling 44 properties (14 G, 14 S and 16 H).
Nine Fe/Ni records retain earlier observations and preferences. FeCl2 dihydrate
gains a missing enthalpy; CoCl2 monohydrate remains H-only. Exact source formula
units include CdCl2·2.5H2O. All 15 new structure assignments remain unresolved.
Existing chloride buffers and primary-metal balance scope remain unchanged.

All 1,790 Thermoddem reaction blocks remain rights/source held. No native
Thermoddem number enters production. Recorded restriction wording,
its original URL and failed current retrievals are preserved separately from
the independent NBS licence route. Metadata keys are
`R16_Thermoddem_rights_review`, `R16_open_NBS_observations`,
`R16_source_and_model_holds` and `R16_source_reuse`.
See [the rights and original-source review](sources/thermoddem-original-routes.md).

## Further NEA ancillary evaluations

R14e retains 63 original NEA 2024 nonbold selections on 23 Al/Mg/Ca records,
adding four species and nine properties. The unchanged policy selects 54 new
preferred observations and preserves every earlier alternative. Bayerite and
NEA α-MgSO4 remain H-only; the generic earlier magnesium sulfate keeps its
identity separately from the new α/β records. MgSO4(aq) uses the sulfate buffer.
Gypsum and beta-calcium-phosphate retain full hydrate/multi-Ca formula units.

Metadata keys are `R14e_NEA2024_source_review`, `R14e_NEA2024_observations`
and `R14e_source_and_model_holds`. Exact table/PDF pages, original values,
units, approximately 95% uncertainty meaning, phase and source-specific OECD
obligations accompany each observation. Directly copied bold CODATA cells
retain their separate hold. Other ancillary observations and R18 model work
continue separately. See [the source review](sources/nea-ancillary-expansion.md).

## Remaining NEA ancillary formation properties

R14e2 retains 60 further own selected NEA observations across 24 records,
adding 12 species and 26 properties. The unchanged policy selects 33 new
preferred observations, retains every earlier alternative and keeps the existing
H3SiO4 G override. All 137 populated own selected Table III-1 G/H/S cells are
retained across R14/R14e1/R14e2; 23 copied bold CODATA cells remain held, and
20 source slots contain no selected value.

New source-defined silicate oligomers retain complete multi-Si formula units
and charge. G-only oligomers retain missing H/S and thermal exclusions.
The existing closed-Si solver excludes polynuclear aqueous species explicitly;
fixed-activity diagrams retain them.
Chrysotile uses the silica buffer; fluorapatite combines phosphate and fluoride.
Colemanite/inyoite retain the source CaB3 formula units, structural OH and hydrate
waters, with Ca externally buffered. The existing ordered dolomite identity and
all earlier phase alternatives remain. Vitreous silica carries no crystal symmetry.
Metadata keys are `R14e2_NEA2024_source_review`, `R14e2_NEA2024_observations`
and `R14e2_source_and_model_holds`. OECD downstream obligations and all earlier
independent source/model holds continue. See [the source review](sources/nea-remaining-ancillary.md).

## Further original NBS crystalline chlorides

R16d1 reconciles 157 original chloride/hydrate rows across 66 systems:
210 added observations, 95 linked earlier cells and 166 empty G/H/S slots.
It adds 111 species and fills 201 properties (45 G,46 S,110 H). The new records
retain 44 full triplets,65 H-only rows and two S-only rows; no missing G is
inferred. All new structures remain unresolved, with source phase/color labels
preserved. Full formula units, hydrate water and the existing chloride buffer
remain explicit. The policy changes only earlier halite S,72.1 to72.13;
all previous observations and other preferred candidates remain.

Metadata keys are `R16d1_NBS_chloride_source_review`,
`R16d1_NBS_chloride_observations` and `R16d1_source_and_model_holds`.
Each observation retains its exact original CSV cell,source value/unit,
298.15 K/1 bar conditions,NULL uncertainty and critically evaluated source type.
ReCl3 and RaCl2 dihydrate retain original printed values and explicit cycle
consistency warnings. Default diagrams,masks and strict completeness remain
unchanged. Independent source permission holds and broader chloride/brine/thermal
models continue separately. See [the source review](sources/nbs-crystalline-chlorides.md).

## NEA 2020 silicon source versions

R11j3 adds 11 older own selected silicon G/H/S observations on existing records.
Iron Part 2 Table IV-1 retains the original 1992 evaluation; four of its 15
populated cells already exist. The second 2020 update Table 8-1 carries the
forthcoming ancillary evaluation: all 15 populated cells match the retained
2024 values and uncertainty widths. These 19 repeated cells receive links.
Across both volumes, the 78 silicon G/H/S slots comprise 11 additions, 19 links,
24 empty own-selected slots and 24 copied bold CODATA/reference cells with a
separate source decision. No new property or species is created.

Metadata keys are `R11j3_NEA2020_silicate_version_review`,
`R11j3_NEA2020_earlier_observations` and `R11j3_source_and_model_holds`.
Each new observation retains original units, full formula unit, conditions,
source uncertainty meaning and the exact source location. All preferred values,
policy overrides, pinned free-silicate references and model exclusions remain.
OECD citation and downstream acknowledgment obligations accompany the data.
Other own selected 2020 auxiliary candidates continue separately.
See [the source-version review](sources/nea2020-silicate-versions.md).

## Own NEA 2020 vanadium selections

R11j3a retains four own selected observations on existing aqueous records:
VO2+ G/H/S and VO4(3−) G. VO2+ gains its missing formation enthalpy. The
unchanged policy selects all four observations and changes three prior preferred
values, preserving every earlier alternative. Stored VO2+ S is the conventional
absolute ionic entropy −38.0 J/(mol K); the printed formation entropy −206.5 is
a separate quantity. Complete formula units, charge, standard molal conventions,
298.15 K/1 bar and approximately 95% total source uncertainty remain explicit.

Metadata keys are `R11j3a_NEA2020_vanadium_review`,
`R11j3a_NEA2020_vanadium_observations` and `R11j3a_source_and_model_holds`.
The 0.51 kJ/mol difference between the selected formation-G reaction cycle and
the separately printed reaction 14.6 value remains a source qualification.
VO4 H/S retain their earlier estimated observations and model scope. Six copied
CsCl/CsBr candidates stay held; other own auxiliary solid selections continue
separately. OECD citation and downstream acknowledgment obligations accompany
the additions. See [the source review](sources/nea2020-vanadium-reanalysis.md).

## NEA auxiliary oxides and original NBS alternatives

R11j3b adds crystalline SrO and BaO with ten observations and six G/H/S
properties. Four own revised NEA2020 G/S outputs coexist with six independent
original open NBS G/H/S cells. The unchanged policy selects NEA G/S and NBS H;
every earlier observation and preferred candidate remains. The two exact
structures remain unresolved, with source crystalline labels and full MO formula
units retained. NEA total uncertainty widths retain their approximately 95%
meaning; missing NBS uncertainties stay NULL.

Metadata keys are `R11j3b_NEA2020_oxide_review`, `R11j3b_oxide_observations`
and `R11j3b_source_and_model_holds`. Source locations, values, units and
298.15 K/1 bar conditions accompany each observation. Existing thermal rules
use same-G-source S before H from a different source. All default diagrams and
uncertainty masks remain unchanged in the reviewed grid. OECD citation and
downstream acknowledgment apply to NEA material; NIST credit and its open-release
warranty statement apply to the independent NBS cells. Other auxiliary species,
phase correspondence and earlier source/model holds continue separately.
See [the source review](sources/nea2020-auxiliary-oxides.md).

## Selected sodium/calcium vanadates

R11j3c adds crystalline NaVO3 and Ca(VO3)2 with ten observations and six G/H/S
properties. Four own selected NEA2020 G/H outputs coexist with six independent
original open NBS G/H/S cells. The existing policy selects NEA G/H and NBS S;
every earlier observation and preferred candidate remains. The calcium salt
retains two V atoms per reported formula unit, with its original NBS CaO·V2O5
notation recorded. Each salt buffers one sodium/calcium cation and reduces by
five electrons per V. Exact structures remain unresolved.

Metadata keys are `R11j3c_NEA2020_vanadate_review`,
`R11j3c_vanadate_observations` and `R11j3c_source_and_model_holds`. Source
uncertainty meaning, bibliography discrepancies for informational entropy,
full formula units and exact source cells remain explicit. No informational
NEA S/Cp cell is imported by this batch. The existing ligand thermal exclusions
continue; closed sodium/calcium inventories remain separate. All default maps
and uncertainty masks remain unchanged. OECD citation/downstream obligations
and the original NBS open-release credit/warranty conditions accompany the data.
See [the source review](sources/nea2020-vanadate-solids.md).

## Selected V2O5 and magnesium pyrovanadate

R11j3d retains nine observations: six own selected NEA V2O5/Mg2V2O7 G/H/S
outputs and three independent original open NBS Mg2V2O7 alternatives. It adds
one crystalline species and three properties. The unchanged policy selects the
NEA outputs, changes three earlier V2O5 preferred values and preserves all
previous observations. V2O5 retains its adopted IVTAN-evaluation ancestry and
the source formation-entropy sign qualification; stored S remains absolute S.
Mg2V2O7 retains the full two-V/two-Mg formula unit and unresolved exact structure.

The fixed `magnesium-mg2` reference reuses the retained eligible NEA2024 Mg2+ G,
with its original value ID, locator and 786 J/mol quoted width in metadata.
It creates no new reported observation. The existing fixed-buffer model treats
reference chemical potentials as fixed; reference uncertainty propagation,
closed Mg inventories and ligand thermal functions remain separate work.
All 30 earlier references retain their values and source identities.

Metadata keys are `R11j3d_NEA2020_vanadium_review`,
`R11j3d_vanadium_observations` and `R11j3d_source_and_model_holds`.
All 14 own selected Table14-1 scalar G/H/S cells are retained across
R11j3a/R11j3c/R11j3d. Informational/Cp cells and remaining borate/auxiliary
source decisions continue separately. OECD citation/downstream obligations
and independent NBS open-release credit/warranty conditions accompany the data.
See [the source review](sources/nea2020-vanadium-oxide-pyrovanadate.md).

## NEA borate auxiliaries and original open alternatives

R11j3e retains nine observations on two crystalline borate records: three own
selected/recalculated NEA CaB2O4 G/H/S outputs and six independent original
open NBS CaO·B2O3/NaBO2 G/H/S cells. Six properties become available. The
policy selects NEA G/H/S for calcium borate and NBS G/H/S for sodium borate,
preserving every earlier observation and preferred candidate. Complete two-B
calcium and one-B sodium formula units, existing cation references and three
electrons per B remain explicit. Exact structures remain unresolved.

All 15 Table14-2 G/H/S slots have decisions: three own CaB2O4 cells admitted,
two defined references with no new observation and ten copied or mixed-state
cells held separately. The row labelled B(OH)3(aq) combines aqueous G with
crystalline H/S, as the original 2003 table confirms; it supplies no new aqueous
observation. Earlier independent boric-acid data remain. Quoted NEA total
uncertainty widths retain their source meaning; missing NBS uncertainties stay NULL.

Metadata keys are `R11j3e_NEA2020_borate_review`, `R11j3e_borate_observations`
and `R11j3e_source_and_model_holds`. Existing ligand thermal exclusions and
source-specific OECD downstream/NIST open-release obligations continue.
Other auxiliary versions, source holds and model work remain separate.
See [the source review](sources/nea2020-borate-auxiliaries.md).

## Original NEA oxide evaluation history

R11j3f adds six original own NEA1992 SrO/BaO G/H/S observations on existing
records. Six identical 2003 reprint cells and two unchanged 2020 H cells link
to that original evaluation. No new species or property is created. Original
1-bar conventions, source confidence widths and shared experimental ancestry
remain explicit; all earlier NBS and 2020 alternatives remain eligible.

The existing policy selects all six earlier observations. NEA H outranks NBS H
by class. The first-author `original_publication` heuristic also selects 1992
G/S over independent 2020 revisions because both citations begin with Grenthe.
R11j3f1 tracks that specific policy limitation. A temporary recency-first view
verifies the newer G/S choices while production retains the existing policy.
No citation or evidence status is changed to force a preference.

Metadata keys are `R11j3f_NEA_oxide_history_review`,
`R11j3f_oxide_history_observations` and `R11j3f_source_and_model_holds`.
All earlier SQL rows, phase metadata and 31 fixed references remain. The current
thermal rules use the selected original H/G triplets; all reviewed default maps
and masks remain unchanged. OECD citation and downstream acknowledgment apply.
See [the source-history review](sources/nea-oxide-evaluation-history.md).

## Remaining NEA 2020 auxiliary source inventory

R11j3g inventories all 243 Table8-1 rows and 729 scalar G/H/S slots: 102 linked
completed same-evaluation cells, 87 defined references, 358 copied bold CODATA
cells held, nine identified Glushko cells held, 109 nonbold cells with named
source/identity follow-ups and 64 blanks. The 121 Cp cells remain in external
R18 model/schema work. All numerical values and quoted widths reconcile with
the original PDF text; raw tables and font evidence stay outside the distribution.

This checkpoint changes no SQL row, recommendation or paper number. The next
numerical group is Sr/Ba auxiliary ions/salts and elemental entropy references.
Existing reviews, policy follow-up R11j3f1 and all independent source/model holds
carry forward. See [the source inventory](sources/nea2020-auxiliary-inventory.md).

## Original NEA Sr/Ba auxiliary selections

R11j3h adds 17 own NEA1992 selections and three independent open NBS alternatives,
including a new crystalline Sr(NO3)2 record with G/H/S. Fourteen existing preferred
IDs change under the existing policy. Old observations and source-specific fits
remain, as do all 31 fixed free-component references. The nitrate uses two existing
nitrate components, zero core O/H and two electrons per Sr; structure is unresolved.

Metadata keys are `R11j3h_NEA_Sr_Ba_review`, `R11j3h_Sr_Ba_observations`
and `R11j3h_source_and_model_holds`. Seventeen unchanged 2020 reprints link to
the original evaluation. Source confidence conventions, exact locations and reuse
conditions accompany each observation. See [the source review](sources/nea-sr-ba-auxiliaries.md).

## NEA halogen and sulfur auxiliary versions

R11j3i retains 21 observations on seven existing aqueous records: 17 original
NEA1992 selections and four distinct NEA2003 internal numerical/uncertainty
revisions. Nineteen current inventory cells link to exact source versions,
including two previously retained HIO3/S²− cells. The formal H2SO3(aq) cell
remains a scientific identity/water-reference follow-up, R11j3i1.

Metadata keys are `R11j3i_NEA_halogen_sulfur_review`,
`R11j3i_halogen_sulfur_observations` and `R11j3i_source_and_model_holds`.
All prior observations, exact identities and 31 fixed free references remain.
The policy changes 17 preferred IDs; no species or property fill is created.
See [the source review](sources/nea-halogen-sulfur-auxiliaries.md) for full-formula
HF2 normalization, source-specific equilibrium constants, thermal routes and reuse.

## NEA phosphorus auxiliary observations

R11j3j adds 19 observations: nine NEA selections and ten independent open NBS
alternatives. Three new aqueous diphosphates gain G/H/S, and amorphous red P
gains H, for four records and ten available properties. Its missing G makes the
strict P inventory incomplete: strict periodic counts are 54 experimentally and
57 with computational fallbacks; the available-data screen still calculates 75.
Five earlier inventory cells
link to completed R14e2/R11k reviews. All 14 phosphorus cells are reconciled.

Metadata keys are `R11j3j_NEA_phosphorus_review`,
`R11j3j_phosphorus_observations` and `R11j3j_source_and_model_holds`.
Full two-P formula units, crystalline white P references, original NBS cycle
warnings and closed-primary polynuclear exclusions remain explicit. Earlier
preferred values and all 31 fixed references are preserved. See
[the source review](sources/nea-phosphorus-auxiliaries.md).

## NEA arsenic auxiliaries and water representations

R11j3k retains 46 observations: 33 NEA selections or revisions, seven independent
open NBS alternatives and six local water-representation conversions. Three new
records gain seven properties. All 35 inventory cells are reconciled through 32
direct source links and three verified conversions onto existing canonical records.
The six conversions also retain the older AsO2− representation from the original review.

Metadata keys are `R11j3k_NEA_arsenic_review`, `R11j3k_arsenic_observations`
and `R11j3k_source_and_model_holds`. Original interim NBS selection scope,
broad NEA confidence, complete As4O6/As6O20H10 units and the NBS gas cycle
warning remain explicit. Converted alternatives enter class E with unknown total
width; original raw quantities and open water inputs remain in their locators.

All previous observations, resolved phase identities and 31 fixed free references
remain. The existing policy changes 25 earlier preferred IDs (eight numerical
changes). The H-only hydrate makes strict As completeness fail: 53 experimental
systems or 56 with fallbacks; available-data calculations still cover all 75.
See [the source review](sources/nea-arsenic-auxiliaries.md).

## Remaining NEA auxiliary observations

R11j3l retains 36 reported observations: 18 NEA selected/evaluated properties
and 18 original open NBS alternatives. Five new species gain 15 properties;
the existing Ni entropy review is linked without duplication. Twelve earlier
preferred records change, including eleven numerical changes. All earlier
observations, fixed references and phase identities remain.

Metadata keys are `R11j3l_NEA_auxiliary_review`, `R11j3l_auxiliary_observations`,
`R11j3l_source_and_model_holds` and `R11j3l_H2O2_reference_observations`.
The last preserves four reference-only context properties, excluded from reported
observation and preferred-property counts. New HCN gas requires optional-gas
selection, fixed fugacity and an external N2 reference. SCN− is primary S with
one buffered CN− reference and zero electron coefficient. NaNO3/KBr/KI use
one free-anion component each. Source-specific uncertainties and qualifications
remain explicit. Three direct copied Glushko NaF cells stay held.

The default phase maps remain unchanged; N/Tl uncertainty masks are updated.
Strict coverage stays 53 experimental systems or 56 with fallbacks, with
available-data calculations covering 75. The finite nonbold auxiliary source
review is complete; independent source and model holds remain tracked.
See [the source review](sources/nea-other-auxiliaries.md).

## Original open NBS bromide/iodide Gibbs-bearing rows

R16d2a retains 175 observations across 57 new crystalline records and fills
169 properties. Fifteen original-evaluation cells already present are linked
without duplication. All earlier preferred values and observations remain.
Metadata keys are `R16d2a_NBS_halide_source_review`,
`R16d2a_NBS_halide_observations` and `R16d2a_source_and_model_holds`.

The source CSV's NaI hydrate multiplier is corrected from the printed table
to NaI·2H2O. Raw source labels, complete hydrate units and correction evidence
remain in observation locators. NaI/NaI·2H2O cycle discrepancies and the
publisher's relaxed constraint are explicit. Polyhalide formal alkali oxidation
states and net reaction electron coefficients are stored separately. Existing
free-component references, phase identities, default maps and strict coverage
remain. The remaining 90 preview rows stay tracked for the next batch.
See [the source review](sources/nbs-crystalline-bromides-iodides.md).

## Remaining open NBS bromide/iodide enthalpies

R16d2b retains 88 enthalpy observations, adding 80 H-only crystalline records
and eight alternatives on existing records. All earlier preferred values and
observations remain. The two source-empty rows have explicit dispositions;
they create no empty species. Metadata keys are `R16d2b_NBS_halide_source_review`,
`R16d2b_NBS_halide_observations` and `R16d2b_source_and_model_holds`.

Full hydrate units, fractional hydration and distinct formal oxidation/net
electron coefficients for polyhalides are retained. Missing G/S and confidence
remain explicit. Enabling the corresponding halide includes missing-G records
in the completeness report; available-data calculations omit them. Default
maps, masks and strict 53/56 periodic counts remain unchanged.
The full 154-row inventory is reconciled: 263 new observations, 15 original-cell
links, 184 source blanks, 137 new records and 249 newly available properties.
See [the source review](sources/nbs-crystalline-bromides-iodides.md).

## Formal sulfurous-acid water representation

R11j3i1 retains two local derived Gibbs alternatives on the existing neutral
SO2(aq) record, preserving raw 1992/2003 H2SO3 source versions and confidence
intervals in the locators. The explicit unit-water convention subtracts the
unchanged open liquid-water anchor. Combined confidence remains NULL because
the water input supplies no uncertainty/covariance. Class E and
`source_verified_estimate` distinguish the local conversions. Every preferred
value and species identity remains; no independent acid population is added.

Metadata keys are `R11j3i1_sulfurous_acid_review`,
`R11j3i1_water_converted_observations` and `R11j3i1_SO2_water_convention`.
The scientific identity hold is resolved; nonunit-water and new thermal
component models remain separate. See
[the source review](sources/nea-sulfurous-acid-water.md).

## Reviewed evaluation lineage and selector identity

Reported-value provenance can include an `evaluation_lineage` object in its
JSON `source_locator`. Version 1 requires nonempty `evaluation_id` and
`derivation_id` strings; `reprint_of_value_id` is an optional observation link.
The same evaluation and derivation identify one evaluated result. Independent
revisions receive distinct evaluation identities; changed reference inputs
receive distinct derivation identities. Equal numbers or shared authors alone
do not establish these identities. Source citations, uncertainty and status
retain their scientific meanings.

`ReportedValue.evaluation_lineage` and `Candidate.evaluation_lineage` expose
the reviewed identities, including through record export. Unannotated locators
remain supported. Explicit reprint links must reference an observation of the
same species, property, evaluation and derivation; missing, incompatible and
cyclic links raise an error. Policy exclusions do not erase the linked original.
This optional provenance uses the existing schema 9 observation locator and
requires no table migration.

Selector `2-explicit-evaluation-lineage` applies `original_publication` within
the reviewed evaluation and derivation. Independent revisions proceed to the
remaining tie-breaks. Original-publication precedence, evidence classes,
family ranking, exclusions and explicit overrides remain separately defined.
The compatibility stage retains the historical first-author/year rule between
unannotated observations. Further groups need their own evaluation histories.

Policy fingerprints include the selector version as well as the configuration;
`selection.describe` reports `selector_version`. At the R11j3f2 checkpoint, the default fingerprint
was `f8ee0083e857`, and the recommendation fingerprint was `ae3314cf312519c9`.
The R11j3f2 batch annotates ten previously reviewed SrO/BaO observations and
changes four preferences to the independent 2020 G/S revisions. Original 1992 H
stays preferred, and all 4,889 observations remain. It adds no source, species
or previously missing property. The thermal model now uses the entropy from
the revised Gibbs source for these two oxides. Metadata
`R11j3f2_explicit_evaluation_lineage` records the compatibility scope.
See [the evaluation history](sources/nea-oxide-evaluation-history.md).

## Original NBS crystalline fluorides

R16d3a retains 80 original observations and 25 crystalline records, supplying
71 previously missing properties. All earlier preferred values remain.
Original phase descriptions, full hydrate units, missing widths and separate
G-only records are explicit. Structured observation provenance exposes the
original NBS evaluation and SI derivation. CrF3 retains a printed-source
consistency qualification. Fluoride uses the unchanged buffered component;
new thermal, brine and closed-fluoride models remain separate.
See [the source review](sources/nbs-crystalline-fluorides.md).

R16d3b completes the original fluoride inventory with 19 H and four S
observations on 23 records. Their absent Gibbs energies remain explicit;
calculations omit and report them when fluoride is requested. Beta-cristobalite
BeF2 remains separate from alpha-quartz; fractional hydrates preserve their
molar basis. The complete 64-row source inventory accounts for all 192 slots:
103 new observations, 15 retained original cells and 74 blanks. All earlier
preferences, fixed references and independent source/model holds remain.

## Original NBS Gibbs-bearing sulfides

R16d4a retains 99 original observations and 27 records, with 83 previously
missing properties including pyrite G/H. Full primary and sulfur counts
preserve the molar basis. The S2−-referenced electron coefficient 2nS/nPrimary
is distinct from formal oxidation, including PdS2 and Na2S2. New source phase
labels remain; four unresolved phase rows stay external. Seven preferences
change through the existing family ranking. Three documented overrides retain
the reviewed later USGS molybdenite triplet; older NBS alternatives remain.
At the R16d4a checkpoint the policy had 49 overrides and 13 exclusions,
fingerprint `586e3da17300`; recommendation fingerprint `8b7deec3f6d62880`. All earlier
observations, fixed references and independent source holds remain.
See [the source review](sources/nbs-crystalline-sulfides.md).


## Remaining original NBS sulfide H/S

R16d4b adds 48 observations and 42 source-defined records: 46 enthalpies and
2 entropies, including six alternatives for existing phases. Forty-two missing
properties become available; all earlier preferred values remain. Gibbs energy
stays missing for the new H/S-only records. As2S2 H −142.7 kJ/mol converts to
−285400 J/mol per stored As4S4. Its published-source discrepancy with USGS is
explicit. Four documented H rules preserve the previously reviewed coherent
realgar, wurtzite, marcasite and tungstenite triplets and their source intervals.
All NBS alternatives remain eligible. Full primary counts, fractional hydrate
waters and net electron coefficients retain their distinct meanings. Five H/S
rows need source-phase or formal-state evidence and remain external, along with
the four Gibbs-bearing phase holds. Current policy: 53 overrides, 13 exclusions,
fingerprint `544b421b7f1c`; recommendation `f304af9ea86db5bf`.
See [the source review](sources/nbs-crystalline-sulfides.md).


## NBS sulfide source definitions: R16d4c

One original Ce3S4 enthalpy, −1661000 J/mol per full formula unit, becomes
available after review of its formal Ce(III) definition. The published ionic
model includes one conduction electron per Ce3S4 unit; the balanced buffered
S2− reaction independently uses 8/3 net electrons per Ce. G/S and uncertainty
remain missing; the exact NBS specimen structure remains unresolved. All prior
values and preferred choices stay. Eight source rows/16 numeric cells retain
specific phase or bonding holds. Policy `544b421b7f1c` is unchanged;
recommendation fingerprint is `868726936e6d92c1`.
See [the source review](sources/nbs-crystalline-sulfides.md).


## USGS cobalt sulfide selections: R16d5a

Six original USGS selections add G/H/S for cattierite CoS2 and linnaeite
Co3S4. All earlier observations and choices remain. Full formula units retain
one/two Co/S atoms for CoS2 and three/four for Co3S4. The net buffered-S2−
electron coefficients are4 and8/3 per Co, respectively; formal Co in CoS2
is+2. Named mineral identities are resolved; exact specimen space groups remain
unassigned. Source intervals, shared ancestry and specimen qualifications stay
explicit. Policy `544b421b7f1c` is unchanged; recommendation fingerprint
`cfe67366d3a4a32d`. The eight NBS source-definition holds remain separate.
See [the source review](sources/usgs-cobalt-sulfides.md).


## USGS copper sulfide selections: R16d5b

Nine original USGS G/H/S selections add nominal anilite Cu1.75S, digenite
Cu1.80S and djurleite Cu1.95S records. Each retains its full source empirical
molar unit, fractional Cu count and quoted interval. Per-Cu energies divide by
that count once; buffered S2− reaction electrons are2/x per Cu. Conventional
formula-average formal states are recorded without assigning individual atomic
charges. The named source phases are identified; exact structures remain
unassigned. All earlier values and choices stay. Under current Cu2S/CuS endpoint
selections, each new source value lies above the balanced mixture; this diagnostic
stays separate from measured uncertainty and physical stability claims. Policy
`544b421b7f1c` is unchanged; recommendation `db8a6770212f9101`.
See [the source review](sources/usgs-copper-sulfides.md).


## NEA2020 main iron sulfides: R16d6

Twenty-one observations add four source-defined phases and ten available
properties. Full Fe11S12/Fe9S10/Fe7S8 units scale the source cells by12/10/8.
Ordered pyrrhotites stay distinct from legacy ordering-unspecified Fe7S8.
Own intermediate combinations and the marcasite table/body uncertainty variants
remain as alternatives. Policy118f85cc935a prefers the explicit final selections;
seven earlier choices change and every earlier observation remains. OECD
attribution and downstream acknowledgment apply. See
[the source review](sources/nea-iron-sulfides-2020.md).


## NEA own adjusted sulfide alternatives: R16d6b

Fifteen review-adjusted H observations retain individual experimental ancestry,
full formula units and printed uncertainty intervals. Distinct 3C pyrrhotite
and quenched FeS records add H only. One 2014 comparison result has an explicit
scientific selection exclusion. All earlier observations and choices remain.
Policy4ffe2d63a073 has58 overrides/14 exclusions; recommendation3344748823f9fcb1.
See [the source review](sources/nea-iron-sulfide-adjustments.md).


## NEA iron phosphates and arsenates: R16d6c

Twenty-two main-table observations add14 records and19 eligible properties.
Three nominal kankite observations retain exact scientific selection exclusions
for unresolved calorimetric phase history. Two metaphosphate entropy cells stay
external for component representation. Full source units,waters,charges and
formal/net-electron coefficients remain explicit; one strengite entropy is a
source-verified estimate. All prior evidence/choices and31 component references
remain. Policy5bbebf8f20e9 has58 overrides/17 exclusions; recommendation879bd59b140b9c99.
See [the source review](sources/nea-iron-phosphates-arsenates.md).


## NEA iron selenium and tellurium: R16d6d

Nineteen observations add five species and 12 missing properties. Two unchanged
entropy cells link to existing evidence. Five preferred properties change under
the newer evaluation, with every alternative retained. Empirical Fe1.042Se and
Fe1.111Te units, nominal FeSe1.95, formal and net electron coefficients, and the
trihydrate's three waters remain explicit. Policy `7a2a7d316094` has 61 overrides
and 17 exclusions; the recommendation fingerprint is `f4557b983700eeda`.
All 31 fixed references remain. See the
[source review](sources/nea-iron-selenium-tellurium.md).


## NEA iron silicates and nickel ferrite: R16d6f

Nine observations add two phases and four missing properties. Fayalite G/H
preferences follow the original NEA2013 evaluation, with all older alternatives
retained. Gamma-Fe2SiO4 stays S-only. Nickel ferrite uses the new Ni2+ buffered
reference, copied from an existing reviewed NEA2005 observation; all 31 earlier
references remain, giving 32 in total. Its entropy includes a source-qualified
configurational estimate. Chromite remains external pending a suitable open
chromium reference. See the [source review](sources/nea-iron-silicates-ferrite.md).


## NEA cyanide/thiocyanate closing batch: R16d6g

Twenty-seven observations add 11 species and 26 selectable properties. One
literal KFe(CN)6(3−) entropy is reported with an exact scientific exclusion for
a source reaction-cycle discrepancy. Conditional fit errors remain qualified
metadata; the uncertainty field keeps the reported total interval or NULL.
Five additional-component rows encode complete potassium counts. The new K+
reference reuses an existing open NBS observation; all 32 prior references remain.
All earlier observations and preferred values are preserved. See the
[source review](sources/nea-iron-cyanide-thiocyanate.md) and the
[closing summary](database-expansion-closure.md).
