# Comic Sans Math development notebook

## Reference and scope

The four cuts of Comic Sans MS served as visual and metric references during development. The outlines here are independently drawn with a flexible marker. Version 2 builds entirely from drawings in src. The repository retains STIX Two Math as a historical comparison font. No Windows installation is needed. See the [licence breakdown](README.md) before reusing the tools.

## Marker experiment

1. The source of a letter is a pen path. Work at 1000 units per em, with strokes around 96 units wide for ordinary variables. A wobble comes from an individual cubic and its endpoints. Random noise makes long integrals and adjacent repeated symbols look unstable.
2. In marker.py, displace the cubic along its normal and fit both displaced edges as piecewise cubics with end tangents. Use quarter and midpoint deviation to subdivide. A deliberately sharp pen turn ends one stroke and starts the next with a round cap. Boolean union resolves the overlap. Smooth circuits use an outer and a reversed inner contour.
3. A self-crossing eight filled one loop because a single circuit had opposing winding. Draw the two bowls separately. The same applies to infinity. Very tight turns in B, e and delta left tiny isolated contours near the radius of curvature. Filter fragments after overlap removal and verify the result after grid rounding. Inspect both normal and bold m, because an extra-wide nib can close one of its entry gaps.
4. The first proof used identical 45-unit sidebearings. The full alphabet was within 1% of the text reference yet the i was 68 units short and l was 78 short. Inspect words such as “minimum”, “giggling” and “velocity” alongside algebra. Fit letters by the open space along their height. Reference figures have a narrow one. The math set gives one a full tabular advance for matrices and decimal alignment.
5. The double-struck set uses the difference of two widths of the same pen. Put a smaller counter inside the dot itself. Draw terminal variants separately where loops meet. Recheck counters after scaling to scripts.
6. In fences.py the rounded bottom of the surd and its approach to the rule have independent widths. Set the last horizontal section to the mathematical rule thickness. For very tall material, slice a new master with straight portions through all possible overlap positions. Check the stroke widths on either side of the splice.

## Calligraphic capitals

Review [the capital sheet](proofs/Capitals.pdf) at text size and zoom in on A, G, I, J, L, Q, V and W. The default script in src/cursive.py follows the writing direction with continuous changes of stroke weight. The alternate in src/roundhand.py applies extra pressure on downward strokes and eases off through a turn. In both hands the direction of a path affects the shape. Reversing a centre line changes which strokes carry the weight.

Check the regular and bold loops after the outline reaches the output grid. The counter test checks each capital for detached strokes and accidental pinholes. The shaping test exercises both selectors and ss01. The spacing test measures all 676 ordered pairs in each hand and weight.

The shared paths in src/strokes.py define the centre lines of recurring marks such as arrowheads, triangles and relation signs. Pass a scale to the pen when the reduced mark should retain the same nib width.

## Lessons from proofing

## 1. Identify the design problem

Decide which text cut has to sit next to a 10 pt inline expression. Keep a paragraph in that face in every proof. Record the source version, UPM, character map, GSUB alternates, slant, cap and lowercase heights, figure styles, and the actual bounds of representative outlines. Include any licence text with the working notes. A reference can inform new drawing without contributing font software.

## 2. Establish the pen and the space it occupies

Use a 1,000-unit design grid with positive y up. Measure the printed centre of plus, equals, minus, a lowercase bowl and a lining figure. Compare the weight of an H crossbar, a thin curve and a solid stem. Pick one mathematical axis by eye. Prototype x, f, j, Q, alpha, beta, a parenthesis, the four arithmetic signs, a sum, an integral and a root. Set these together before extending the repertoire. Check a fraction in both text and display style.

The specimen should answer three questions. Can the letters still be distinguished at 8 pt? Does the expression have the same colour as its sentence? Do curves meet cleanly at 100 pt? Whole-page thumbnails alone hide bad joins.

## 3. Draw and encode

* Collect named cubic outlines and advances by glyph name. Treat Unicode encoding as a separate map. Check actual ink for variant Greek, including beta, theta and phi. Mathematical alphabets have exceptions scattered through Letterlike Symbols. In particular italic h and the seven double-struck capitals C H N P Q R Z occupy historical positions.
* Work in coordinated families. Reuse an arrowhead and a shaft. Define the inner and outer edges of a root in the same frame. Give the join with the typesetter's horizontal rule a little overlap. Match the thickness of the minus sign to the arrow shaft for TeX's long arrows.
* In CFF, keep outer contours counterclockwise and counters clockwise. Resolve contour intersections before final grid rounding. A winding fix applied to a group of mixed-direction holes can leave some of them black. Orient each hole separately. Insert extrema before conversion and inspect the compiled result.
* For double-struck letters, map every downstroke before cutting. Look at both bowls of B, both stems of H, M's stressed diagonal, the oval and return of Q, and small shapes such as the ear of g. Fit the channel to the local curve. A straight slot left only about 4 units of ink in b and x even though both passed validation. Treat the two sides of a curved letter independently. Let small counters follow the pen turn, including terminal bulbs, wedge ends and the dots of i and j. Review a line of digits beside the letters.
* Track provenance for every drawing, including unencoded pieces. A complete repertoire often needs a secondary source. Keep its notices, inspect the weight next to the newly drawn symbols, and report which parts remain.

## 4. Set mathematical spacing

Fit the body first. Consider the distance from the ink at each height rather than just the bounding box. Keep advance, italic correction, accent position and corner kern separate. For a swash Q, centre the accent on its bowl and tuck the superscript over the tail. Test Qj, Qf, (j), (y), (f), xy, f prime, Q with both scripts, and a numerator containing nested scripts.

Build actual script and scriptscript substitutions. Test GSUB in the math script with HarfBuzz. Check dotless substitution both before and after script substitution. Ensure the acute, hat, tilde and vector point at the top of the ink. Use flatter accents for capitals when needed.

Order the variants by measured size. Grow bowls, hooks and stems separately. Keep the final connector portions straight and identical on neighbouring parts. Try a short expression, a stacked fraction, a matrix that uses the largest fixed variant, then a taller one that forces assembly. Check zero, one and several repeats in each assembly. Enlarge the joints in a vector PDF.

## 5. Try to break it

1. Reopen the compiled font. Check all distinct code points in the installed unicode-math table for nonempty outlines. Check glyphs and features by shaping. Validate the font with OpenType Sanitizer and run FontForge on every glyph.
2. Run independent geometry checks. Sample left and right ink profiles, and test the distance between engraved cuts and neighbouring contours. This suite examines 27,398 letter pairs and the topology of 2,406 drawings. A threshold is specific to the pen and size.
3. Compile Typst with an equation-specific show rule and fallback disabled. Setting the body font alone can leave a default math font in the PDF. Inspect pdffonts output. Compile the same TeX source with LuaLaTeX and XeLaTeX. Inspect logs and embedded fonts even when compilation succeeds.
4. Parse the active DeclareMathSymbol commands in amssymb.sty, then typeset every one without loading the legacy fonts. Unicode coverage alone missed 34 names here. The companion package supplies aliases and access to private slots. Test it separately from the specimen.
5. Keep proofs of the alphabet, the script ladder, real prose, large operators and at least one full construction. Review updated pages after each correction. Verify the glyph ledger, licence notices and version fields. Build the archive from a narrow list of directories and verify the archive by extracting it to a new path and rebuilding. Keep the licence notices and make sure the archive builds from scratch with the output font removed. Keep comparison fonts and symlinks out of the archive.

## Repeating this release

Run make setup followed by make archive. Read src/build.py for drawing order. src/repertoire.py lists the public code points and glyph names. src/book.py follows the substitution and construction tables and reports any missing drawings before export. src/marker.py constructs contours from centre lines. src/hands.py fits and encodes the alphabets. src/cursive.py supplies the looped forms. src/fraktur.py draws regular and bold Fraktur at three optical sizes. src/classroom.py adds the second face in infinity. src/fences.py and src/stretch.py build the construction ladders. The font and all standard proofs build without a Windows installation. To test reproducibility, save the shipped [checksums](SHA256SUMS) outside a fresh extraction. Run `make setup` and `make archive` there and compare the font, glyph ledger and microscope with the saved hashes. The build regenerates the manifest.

For a new experiment, keep a fixed specimen and freeze its engine versions. Compare two values at a time and verify changes in actual typeset output. Distinguish invalid outlines, missing symbols, bad engine selection and aesthetic problems. A change to the nib can cure one letter while silently closing the counter of another. Re-run the contour test for all three styles. Re-run the alias sheet through both TeX engines. Keep evidence of the final OTF hash. Check that the release zip has no source-font links or developer paths.

## The research note

[Which primes can skip class?](proofs/Shtuka.pdf) is a seven-page mathematical specimen based on the [G0.6 proposal](https://github.com/tobiasosborne/absolute-shtuka-gauntlet/blob/072c6d5fe1b45ef032308c5cb1b3fab1833ee1d6/gauntlet/DEFINITION.md) and [G6](https://github.com/tobiasosborne/absolute-shtuka-gauntlet/blob/072c6d5fe1b45ef032308c5cb1b3fab1833ee1d6/gauntlet/G6.md). The short time-one argument relies on fixed endpoints. Keep the distinction between the proposed global object and the coarse model explicit.

Edit [the Typst source](specimens/Shtuka.typ) and run `make check`. The first two sheets render to PNG at 216 dpi for GitHub, so the README can link to previews that work without the font. Inspect the star labels, prime subscripts, the stacked bound on page 5 and the exceptional-set sum on page 7. Check the source links with `pdfinfo -url proofs/Shtuka.pdf`. These checks verify the typesetting and links. The mathematical argument still needs independent review.

## The outline microscope

Run the proof target to generate proofs/Microscope.html. This single file contains a snapshot of the exported paths and metrics, including unencoded pieces. It works offline. Select a character, step to another size with Other forms and enable Nodes. The square marks indicate on-curve points and circles indicate controls. The axis, height guides, accent attachment and advance use the compiled MATH, OS/2 and hmtx values. Drag in Ruler mode to measure or pan with that mode off. This viewer deliberately works on the finished OTF, so the pen's analytical drawing can be compared with its actual encoded contours.
