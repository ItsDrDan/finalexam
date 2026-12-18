# CHEM 3B Unit 5 (aldehydes and ketones): new original text-only questions, 2026-12-18.
# Why: Unit 5 was the smallest unit left in the shared bank (about 128 items), so Carbon Cosmos! repeated it.
# Each item: t, q, c (c[0] = key), h (hint), w (worked answer), x ("" + one reason per wrong choice), k 0, d 1-3, src.
# Run: python3 build.py  ->  carbonyls-3B.json, then: node tools/append_questions.js 3B tools/new-questions-2026-12-17-carbonyls/carbonyls-3B.json
import json, os

S = lambda n: '<sub>%s</sub>' % n
SRC = 'carbonyls-2026-12'
Q = []

def add(d, q, c, h, w, x):
    assert len(c) == 4 and len(x) == 3, q
    Q.append({'t': 'carbonyls', 'q': q, 'c': c, 'h': h, 'w': w, 'x': [''] + x, 'k': 0, 'd': d, 'src': SRC})

CH3 = 'CH' + S(3); CH2 = 'CH' + S(2)

# ---------- structure ----------
add(1, 'What is the functional group of every aldehyde and ketone?',
    ['The carbonyl group, C=O', 'The hydroxyl group, –OH', 'The carboxyl group, –COOH', 'The ether linkage, C–O–C'],
    'Both families have a carbon double-bonded to an oxygen.',
    'Aldehydes and ketones both contain the <b>carbonyl group, C=O</b>. They differ in what is bonded to the carbonyl carbon.',
    ['–OH is the group of alcohols (and phenols). Its O has only single bonds.',
     '–COOH is a carboxylic acid: a C=O with an –OH on the same carbon.',
     'C–O–C is an ether: the O has two single bonds and no C=O.'])

add(1, 'What is the difference between an aldehyde and a ketone?',
    ['An aldehyde has an H on the C=O carbon; a ketone\'s C=O carbon is bonded to two carbons.',
     'An aldehyde has a C=O; a ketone has a C–OH.',
     'An aldehyde has an –OH next to the C=O; a ketone does not.',
     'An aldehyde is always a ring; a ketone is always a straight chain.'],
    'Look at what is bonded to the carbonyl carbon.',
    'In an aldehyde the carbonyl carbon carries <b>at least one H</b> (–CHO), so it sits at the end of a chain. In a ketone it is bonded to <b>two carbons</b>, so it is inside the chain.',
    ['Both families have a C=O. A C–OH is an alcohol.',
     'An –OH on the C=O carbon would make a carboxylic acid, not an aldehyde.',
     'Both kinds can be chains or rings: cyclohexanone is a cyclic ketone.'])

add(1, 'What is the shape around the carbonyl carbon of an aldehyde or ketone?',
    ['Trigonal planar, about 120°', 'Tetrahedral, about 109.5°', 'Linear, 180°', 'Bent, about 104.5°'],
    'Count the electron groups on the carbonyl carbon. A double bond counts as one group.',
    'The carbonyl carbon has three electron groups (the C=O and two other bonds) and no lone pairs: <b>trigonal planar, 120°</b>.',
    ['Tetrahedral needs four electron groups, as in an sp<sup>3</sup> carbon with four single bonds.',
     'Linear needs only two electron groups, as in CO<sub>2</sub> or an alkyne carbon.',
     'Bent comes from lone pairs on the center atom, as in water. The carbonyl carbon has none.'])

add(2, 'Why is the C=O bond of a carbonyl group polar?',
    ['Oxygen is more electronegative, so O is δ− and C is δ+.',
     'Carbon is more electronegative, so C is δ− and O is δ+.',
     'The double bond has more electrons than a single bond.',
     'The oxygen has a full positive charge.'],
    'Compare the electronegativities of C (2.5) and O (3.5).',
    'ΔEN = 3.5 − 2.5 = 1.0, a polar covalent bond. <b>Oxygen pulls the shared electrons, so O is δ− and C is δ+</b>.',
    ['Oxygen (3.5) is more electronegative than carbon (2.5), not the other way around.',
     'The number of shared electrons does not make a bond polar; the electronegativity difference does. A C=C double bond is nonpolar.',
     'The oxygen has a partial negative charge (δ−), not a full positive charge.'])

add(1, 'Which condensed formula shows an aldehyde?',
    [CH3 + CH2 + 'CHO', CH3 + 'COCH' + S(3), CH3 + CH2 + 'OH', CH3 + 'COOH'],
    'In condensed formulas an aldehyde group is written –CHO.',
    '<b>CH<sub>3</sub>CH<sub>2</sub>CHO</b> ends in –CHO: the C=O carbon carries an H. It is propanal.',
    ['–CO– in the middle of a chain is a ketone (acetone).',
     '–OH with no C=O is an alcohol (ethanol).',
     '–COOH is a carboxylic acid (acetic acid).'])

add(1, 'Which condensed formula shows a ketone?',
    [CH3 + CH2 + 'COCH' + S(3), CH3 + CH2 + CH2 + 'CHO', CH3 + CH2 + 'COOCH' + S(3), CH3 + CH2 + 'OCH' + S(3)],
    'A ketone has the C=O inside the chain, written –CO– between two carbons.',
    '<b>CH<sub>3</sub>CH<sub>2</sub>COCH<sub>3</sub></b> has –CO– between two carbon groups: it is butanone.',
    ['–CHO at the end of the chain is an aldehyde (butanal).',
     '–COO– is an ester: the C=O carbon is also bonded to an O.',
     '–O– with no C=O is an ether.'])

add(2, 'Propanal (CH' + S(3) + 'CH' + S(2) + 'CHO) and acetone (CH' + S(3) + 'COCH' + S(3) + ') are related how?',
    ['They are structural isomers: both are C' + S(3) + 'H' + S(6) + 'O.',
     'They are the same compound written two ways.',
     'They are not isomers, because acetone has one more carbon.',
     'They are stereoisomers: same bonds, different 3-D arrangement.'],
    'Write each molecular formula.',
    'Both are C<sub>3</sub>H<sub>6</sub>O, but the C=O is at the end in propanal and in the middle in acetone. Same formula, different bonds: <b>structural isomers</b>.',
    ['They are different compounds: one is an aldehyde and the other is a ketone.',
     'Count again: both have three carbons.',
     'Stereoisomers have the same bonds. Here the atoms are bonded differently, so they are structural isomers.'])

# ---------- naming ----------
add(1, 'What is the IUPAC name of CH' + S(3) + 'CH' + S(2) + 'CH' + S(2) + 'CH' + S(2) + 'CHO?',
    ['Pentanal', 'Butanal', '1-Pentanone', 'Pentanol'],
    'Count every carbon, including the –CHO carbon. Aldehydes end in <span class="nw">-al</span>.',
    'Five carbons in the chain, counting the –CHO carbon, with the aldehyde ending <span class="nw">-al</span>: <b>pentanal</b>.',
    ['Butanal has four carbons. The –CHO carbon counts as part of the chain.',
     'A C=O at the end of a chain is an aldehyde, not a ketone, so the ending is <span class="nw">-al</span>.',
     '<span class="nw">-ol</span> means an alcohol (–OH). This compound has –CHO.'])

add(1, 'What is the IUPAC name of CH' + S(3) + 'COCH' + S(2) + 'CH' + S(2) + 'CH' + S(3) + '?',
    ['2-Pentanone', '4-Pentanone', '2-Pentanal', 'Pentanone-2-ol'],
    'Ketones end in <span class="nw">-one</span>. Number from the end that gives the C=O carbon the lower number.',
    'Five carbons with the C=O on C2 (numbering from the left): <b>2-pentanone</b>.',
    ['Numbering from the other end gives 4. Use the end that gives the C=O the lower number.',
     'The C=O is inside the chain, so it is a ketone (<span class="nw">-one</span>), not an aldehyde (<span class="nw">-al</span>).',
     'There is no –OH group, so "<span class="nw">-ol</span>" does not belong in the name.'])

add(1, 'What is the common name of methanal, HCHO, used as formalin to preserve tissue specimens?',
    ['Formaldehyde', 'Acetaldehyde', 'Acetone', 'Formic acid'],
    'Methanal is the one-carbon aldehyde.',
    'The one-carbon aldehyde, HCHO, is <b>formaldehyde</b>.',
    ['Acetaldehyde is ethanal, CH<sub>3</sub>CHO: two carbons.',
     'Acetone is propanone, a three-carbon ketone.',
     'Formic acid is HCOOH, a carboxylic acid with an –OH on the C=O carbon.'])

add(1, 'What is the IUPAC name of acetone, CH' + S(3) + 'COCH' + S(3) + ', the solvent in nail-polish remover?',
    ['Propanone', 'Propanal', 'Ethanone', '2-Propanol'],
    'Three carbons, ketone ending.',
    'Three carbons with a C=O in the middle: <b>propanone</b>. No number is needed, because C2 is the only place a ketone C=O can be in a three-carbon chain.',
    ['Propanal is the aldehyde CH<sub>3</sub>CH<sub>2</sub>CHO; its C=O is at the end.',
     'Count again: CH<sub>3</sub>, C=O, CH<sub>3</sub> is three carbons.',
     '2-Propanol is the alcohol CH<sub>3</sub>CH(OH)CH<sub>3</sub>, rubbing alcohol. It has an –OH, not a C=O.'])

add(2, 'Why is there no number in the name "butanal"?',
    ['The aldehyde carbon is always C1, so no number is needed.',
     'Aldehydes are never numbered, even when they have branches.',
     'Butanal has no carbonyl group to number.',
     'The C=O could be on any carbon, so the number is left out.'],
    'Where must the –CHO group be in a chain?',
    'An aldehyde\'s C=O carbon carries an H, so it is always at the end of the chain. <b>It is always C1</b>, and the 1 is left out of the name.',
    ['Branches on an aldehyde are numbered, as in 3-methylbutanal. Only the –CHO carbon itself needs no number.',
     'Butanal does have a carbonyl group: the –CHO at the end.',
     'The aldehyde C=O can only be at the end (C1), which is why the number is not needed.'])

add(2, 'What is the IUPAC name of (CH' + S(3) + ')' + S(2) + 'CHCH' + S(2) + 'CHO?',
    ['3-Methylbutanal', '2-Methylbutanal', '3-Methylpentanal', '2-Methylpropanal'],
    'Number from the –CHO carbon (C1). Find the longest chain that includes it.',
    'Longest chain through the –CHO: CHO (C1)–CH<sub>2</sub> (C2)–CH (C3)–CH<sub>3</sub> (C4), with a methyl on C3: <b>3-methylbutanal</b>.',
    ['Start numbering at the –CHO carbon. The branch is then on C3, not C2.',
     'The longest chain has four carbons, not five. The other –CH<sub>3</sub> is a branch.',
     'The longest chain has four carbons. 2-Methylpropanal, (CH<sub>3</sub>)<sub>2</sub>CHCHO, has one fewer CH<sub>2</sub>.'])

add(2, 'Methyl isobutyl ketone (MIBK), a paint solvent, is CH' + S(3) + 'COCH' + S(2) + 'CH(CH' + S(3) + ')' + S(2) + '. What is its IUPAC name?',
    ['4-Methyl-2-pentanone', '2-Methyl-4-pentanone', '4-Methyl-2-pentanal', '2-Methyl-4-hexanone'],
    'The C=O gets the lowest number possible; then place the methyl branch.',
    'Five-carbon chain, numbered so the C=O is C2; the methyl branch is then on C4: <b>4-methyl-2-pentanone</b>.',
    ['Number from the end that gives the C=O, not the branch, the lower number.',
     'The C=O is inside the chain, so it is a ketone (<span class="nw">-one</span>).',
     'The longest chain has five carbons; one –CH<sub>3</sub> on C4 is a branch.'])

add(1, 'What is the IUPAC name of a six-carbon ring with one C=O in the ring?',
    ['Cyclohexanone', 'Cyclohexanal', 'Hexanone', 'Cyclohexanol'],
    'A ring with a C=O carbon in it is a cyclic ketone.',
    'The C=O carbon is bonded to two ring carbons, so it is a ketone: <b>cyclohexanone</b>. In a ring the C=O carbon is C1, so no number is needed.',
    ['An aldehyde needs an H on the C=O carbon. In the ring that carbon has two carbon neighbors, so it is a ketone.',
     'Hexanone is an open chain. The ring needs the prefix cyclo-.',
     'Cyclohexanol has an –OH, not a C=O.'])

add(2, 'A student names CH' + S(3) + 'CH' + S(2) + 'COCH' + S(2) + 'CH' + S(2) + 'CH' + S(3) + ' "4-hexanone". What is the correct name?',
    ['3-Hexanone', '4-Hexanone is correct', '3-Hexanal', '2-Ethyl-2-butanone'],
    'Count from both ends. Which gives the C=O the lower number?',
    'From the left, the C=O carbon is C3; from the right it is C4. Use the lower number: <b>3-hexanone</b>.',
    ['The student numbered from the wrong end. Use the end that gives the C=O the lower number.',
     'The C=O is in the middle of the chain, so it is a ketone (<span class="nw">-one</span>), not an aldehyde.',
     'Always use the longest chain: here it has six carbons, so hexanone is the parent.'])

# ---------- physical properties ----------
add(2, 'Butane (58 g/mol, 34 electrons) boils at −1 °C, while acetone (58 g/mol, 32 electrons) boils at 56 °C. What explains the difference?',
    ['Acetone is polar, so it adds dipole–dipole forces.',
     'Acetone hydrogen bonds to other acetone molecules.',
     'Acetone has a much larger molar mass and more electrons.',
     'Butane has stronger London forces because it is a straight chain.'],
    'The molar masses and electron counts are almost the same. What does acetone have that butane lacks?',
    'With nearly equal molar mass (58 g/mol each) and electron counts, the London forces are similar. <b>Acetone\'s polar C=O adds dipole–dipole forces</b>, which raises its boiling point.',
    ['Acetone has no O–H or N–H bond, so its molecules cannot hydrogen bond to each other.',
     'Both are 58 g/mol, and acetone actually has fewer electrons (32 vs 34).',
     'Stronger London forces in butane would give butane the higher boiling point, but butane boils lower.'])

add(2, 'Rank from highest to lowest boiling point: 1-propanol (60 g/mol), propanal (58 g/mol), butane (58 g/mol).',
    ['1-Propanol > propanal > butane', 'Propanal > 1-propanol > butane', 'Butane > propanal > 1-propanol', '1-Propanol > butane > propanal'],
    'The molar masses are about the same, so compare the strongest attractions: hydrogen bonds, dipole–dipole, London only.',
    '1-Propanol hydrogen bonds (O–H), propanal has dipole–dipole forces from its C=O, and butane has only London forces: <b>1-propanol (97 °C) > propanal (48 °C) > butane (−1 °C)</b>.',
    ['Propanal has no O–H, so it cannot hydrogen bond to itself the way 1-propanol does.',
     'This is the reverse order. Butane, with London forces only, boils lowest.',
     'Butane is nonpolar, so it boils below the polar aldehyde propanal.'])

add(2, 'Acetone mixes with water in all proportions, but its molecules cannot hydrogen bond to each other. How does it dissolve?',
    ['Water\'s O–H hydrogens hydrogen bond to acetone\'s C=O oxygen.',
     'Acetone\'s C–H hydrogens hydrogen bond to water\'s oxygen.',
     'Acetone ionizes in water.',
     'Acetone reacts with water to make an alcohol.'],
    'A hydrogen bond needs an H on O, N or F, plus a lone pair on another O, N or F.',
    'Acetone has no O–H, but its C=O oxygen has lone pairs. <b>Water\'s O–H hydrogens hydrogen bond to that oxygen</b>, so acetone dissolves well.',
    ['C–H hydrogens are not polar enough to hydrogen bond. Only H on O, N or F can.',
     'Acetone is a molecular compound and does not form ions in water.',
     'Acetone dissolves without reacting; it can be recovered unchanged.'])

add(2, 'Which compound is least soluble in water?',
    ['2-Octanone, CH' + S(3) + 'CO(CH' + S(2) + ')' + S(5) + 'CH' + S(3), 'Acetone, CH' + S(3) + 'COCH' + S(3), 'Ethanal, CH' + S(3) + 'CHO', 'Propanal, CH' + S(3) + 'CH' + S(2) + 'CHO'],
    'All have a C=O that accepts hydrogen bonds from water. What else matters?',
    'Each compound has one C=O to hydrogen bond with water, but <b>2-octanone has a long nonpolar carbon chain</b> (8 carbons), so it barely dissolves. Small aldehydes and ketones (up to about 4–5 carbons) dissolve well.',
    ['Acetone, with only three carbons, mixes with water in all proportions.',
     'Ethanal, with two carbons, is very soluble in water.',
     'Propanal, with three carbons, is quite soluble in water.'])

add(1, 'Formaldehyde, HCHO, is a gas at room temperature (bp −19 °C). Which statement explains its low boiling point?',
    ['It is small with few electrons, so its attractions are weak even though it is polar.',
     'It is nonpolar, so it has only weak London forces between molecules.',
     'Its molecules hydrogen bond strongly to each other.',
     'It is ionic, so it evaporates easily.'],
    'Compare its size and electron count with larger aldehydes.',
    'Formaldehyde is polar, but with only 30 g/mol and 16 electrons its <b>London and dipole–dipole forces are small</b>, so it boils below room temperature.',
    ['The C=O bond makes formaldehyde polar, not nonpolar.',
     'Formaldehyde has no O–H, so its molecules cannot hydrogen bond to each other; strong hydrogen bonding would also raise the boiling point.',
     'Formaldehyde is a molecular compound, not ionic. Ionic compounds have very high boiling points.'])

# ---------- making them: oxidation of alcohols ----------
add(1, 'Which alcohol is oxidized ([O]) to a ketone?',
    ['2-Propanol, CH' + S(3) + 'CH(OH)CH' + S(3), '1-Propanol, CH' + S(3) + 'CH' + S(2) + 'CH' + S(2) + 'OH', '2-Methyl-2-propanol, (CH' + S(3) + ')' + S(3) + 'COH', 'Methanol, CH' + S(3) + 'OH'],
    'A secondary (2°) alcohol gives a ketone.',
    '2-Propanol is a secondary alcohol: its –OH carbon has one H and two carbons. [O] removes that H and the O–H H, giving <b>acetone</b>.',
    ['1-Propanol is a primary alcohol. [O] gives an aldehyde (propanal), then a carboxylic acid.',
     '2-Methyl-2-propanol is a tertiary alcohol: its –OH carbon has no H, so it is not oxidized.',
     'Methanol is oxidized to methanal, an aldehyde (formaldehyde), not a ketone.'])

add(1, 'What forms first when 1-butanol, CH' + S(3) + 'CH' + S(2) + 'CH' + S(2) + 'CH' + S(2) + 'OH, is oxidized ([O])?',
    ['Butanal', 'Butanone', 'Butanoic acid only, with no aldehyde step', 'No reaction'],
    '1-Butanol is a primary alcohol.',
    'A primary alcohol is oxidized first to an aldehyde, <b>butanal</b> (CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>CHO). More [O] turns it into butanoic acid.',
    ['A ketone comes from a secondary alcohol. In 1-butanol the –OH is on an end carbon.',
     'Butanoic acid forms only after the aldehyde; the aldehyde is the first product.',
     'Primary alcohols have H atoms on the –OH carbon, so they are oxidized.'])

add(2, 'In the liver, the body oxidizes ethanol ([O]). The first product causes much of a hangover. What is it?',
    ['Ethanal, CH' + S(3) + 'CHO', 'Acetone, CH' + S(3) + 'COCH' + S(3), 'Ethane, CH' + S(3) + 'CH' + S(3), 'Methanol, CH' + S(3) + 'OH'],
    'Ethanol is a primary alcohol.',
    'Ethanol, a primary alcohol, is oxidized to <b>ethanal (acetaldehyde)</b>. A second enzyme then oxidizes it to acetic acid.',
    ['Acetone has three carbons; ethanol has only two.',
     'Ethane has no oxygen. Oxidation adds oxygen or removes hydrogen; it does not remove the O.',
     'Methanol has one carbon. Oxidation does not remove a carbon from ethanol.'])

add(2, 'Methanol poisoning can cause blindness. The body oxidizes methanol ([O]) first to which compound?',
    ['Formaldehyde (methanal)', 'Ethanal (acetaldehyde)', 'Acetone', 'Ethanol'],
    'Methanol, CH<sub>3</sub>OH, has one carbon.',
    'Methanol (one carbon) is oxidized to <b>formaldehyde, HCHO</b>, and then to formic acid, which damages the optic nerve.',
    ['Ethanal has two carbons; it comes from ethanol, not methanol.',
     'Acetone has three carbons and comes from 2-propanol.',
     'Oxidation does not add a carbon. Ethanol has two carbons.'])

add(2, 'Which alcohol is NOT oxidized by [O] to an aldehyde or a ketone?',
    ['2-Methyl-2-butanol, a tertiary alcohol', '2-Butanol, a secondary alcohol', '1-Butanol, a primary alcohol', 'Ethanol, a primary alcohol'],
    'Oxidation needs an H on the carbon that holds the –OH.',
    'In a <b>tertiary alcohol</b> the –OH carbon has three carbon groups and no H, so it cannot form a C=O by [O].',
    ['2-Butanol is secondary: it is oxidized to butanone, a ketone.',
     '1-Butanol is primary: it is oxidized to butanal, an aldehyde.',
     'Ethanol is primary: it is oxidized to ethanal, an aldehyde.'])

# ---------- reactions: oxidation and tests ----------
add(1, 'Which compound is easily oxidized by a mild oxidizing agent?',
    ['Propanal', 'Propanone', '2-Methyl-2-propanol', 'Butane'],
    'Mild oxidizing agents attack the H on an aldehyde\'s C=O carbon.',
    'An aldehyde has an H on its C=O carbon, so a mild oxidizing agent turns it into a carboxylic acid: <b>propanal</b> → propanoic acid.',
    ['Propanone (acetone) is a ketone. It has no H on the C=O carbon, so mild oxidizing agents do not react.',
     '2-Methyl-2-propanol is a tertiary alcohol, which is not oxidized.',
     'Butane is an alkane and does not react with mild oxidizing agents.'])

add(2, 'A student adds Tollens\' reagent (Ag<sup>+</sup>) to two unlabeled liquids, one an aldehyde and one a ketone. A silver mirror forms in tube A only. What does this show?',
    ['Tube A is the aldehyde; it was oxidized and Ag<sup>+</sup> was reduced to Ag.',
     'Tube A is the ketone; it was oxidized and Ag<sup>+</sup> was reduced to Ag.',
     'Tube A is the aldehyde; it was reduced and Ag was oxidized to Ag<sup>+</sup>.',
     'Both are aldehydes; tube B was just slower.'],
    'Which family can be oxidized by a mild oxidizing agent?',
    'Only the aldehyde is oxidized (to a carboxylate). The electrons go to Ag<sup>+</sup>, which is <b>reduced to shiny Ag metal</b>. So tube A holds the aldehyde.',
    ['Ketones have no H on the C=O carbon, so Tollens\' reagent does not oxidize them.',
     'The silver mirror is Ag metal formed from Ag<sup>+</sup>, which is a reduction of silver. The aldehyde is oxidized.',
     'A ketone gives no mirror at all, so the negative tube is the ketone, not a slow aldehyde.'])

add(2, 'What is the organic product when butanal is oxidized by Tollens\' reagent (then acidified)?',
    ['Butanoic acid', '1-Butanol', 'Butanone', 'Butane'],
    'Oxidation of an aldehyde adds an O to its C=O carbon.',
    'The aldehyde group –CHO is oxidized to –COOH: butanal becomes <b>butanoic acid</b>.',
    ['1-Butanol forms when butanal is reduced ([H]), not oxidized.',
     'Butanone is a ketone with the C=O inside the chain. Oxidation does not move the C=O.',
     'Butane has no oxygen; oxidation adds oxygen.'])

add(2, 'Benedict\'s reagent (blue, Cu<sup>2+</sup>) is used to test for glucose in urine. What happens in a positive test?',
    ['The aldehyde group is oxidized and Cu<sup>2+</sup> is reduced to brick-red Cu' + S(2) + 'O.',
     'The aldehyde group is reduced and Cu<sup>2+</sup> is oxidized to Cu' + S(2) + 'O.',
     'Cu<sup>2+</sup> is reduced, and a layer of silver metal coats the tube.',
     'Glucose is oxidized to carbon dioxide and water.'],
    'Benedict\'s test, like Tollens\', oxidizes an aldehyde with a metal ion.',
    'Glucose\'s aldehyde is oxidized to a carboxylate, and the blue <b>Cu<sup>2+</sup> is reduced to a brick-red precipitate of Cu<sub>2</sub>O</b>.',
    ['The aldehyde loses electrons (oxidized), and copper gains them (reduced from +2 to +1).',
     'Silver metal is the product of Tollens\' test. Benedict\'s uses copper.',
     'Only the aldehyde group is oxidized, to a carboxylate; the rest of glucose stays.'])

add(2, 'Which statement about the oxidation of ketones is correct?',
    ['Ketones resist mild oxidizing agents because the C=O carbon has no H.',
     'Ketones are oxidized to carboxylic acids, just like aldehydes.',
     'Ketones are oxidized to secondary alcohols.',
     'Ketones give a silver mirror with Tollens\' reagent.'],
    'Compare the groups on the C=O carbon of a ketone and an aldehyde.',
    'In a ketone the C=O carbon is bonded to two carbons and <b>no H</b>, so mild oxidizing agents do not react. That is how Tollens\' and Benedict\'s tests tell aldehydes from ketones.',
    ['Only aldehydes are oxidized to carboxylic acids by mild oxidizing agents.',
     'Making a secondary alcohol from a ketone is a reduction ([H]), not an oxidation.',
     'A silver mirror means an aldehyde was oxidized. Simple ketones give no mirror.'])

# ---------- reduction ----------
add(1, 'What is the product when propanal, CH' + S(3) + 'CH' + S(2) + 'CHO, is reduced with [H] (a reducing agent)?',
    ['1-Propanol', '2-Propanol', 'Propanoic acid', 'Propanone'],
    'Reducing an aldehyde adds H to the C=O.',
    'Adding H across the C=O turns –CHO into –CH<sub>2</sub>OH: propanal becomes <b>1-propanol</b>, a primary alcohol.',
    ['2-Propanol comes from reducing acetone, a ketone. An aldehyde gives a primary alcohol.',
     'Propanoic acid comes from oxidizing propanal, not reducing it.',
     'Propanone is a ketone, an isomer of propanal. Reduction does not move the C=O.'])

add(2, 'Which alcohol class forms when a ketone is reduced with [H]?',
    ['Secondary (2°)', 'Primary (1°)', 'Tertiary (3°)', 'No alcohol forms'],
    'After reduction, how many carbons are bonded to the carbon that holds the –OH?',
    'The ketone C=O carbon is bonded to two carbons. Adding H gives a C–OH carbon with two carbons and one H: a <b>secondary alcohol</b>.',
    ['Primary alcohols come from reducing aldehydes, whose C=O carbon has only one carbon neighbor.',
     'A tertiary alcohol needs three carbons on the –OH carbon. Reducing a ketone adds an H, not a carbon.',
     'Reducing a C=O with [H] always gives an alcohol.'])

add(2, 'Which compound is reduced with [H] to 3-pentanol, CH' + S(3) + 'CH' + S(2) + 'CH(OH)CH' + S(2) + 'CH' + S(3) + '?',
    ['3-Pentanone', 'Pentanal', '2-Pentanone', 'Pentanoic acid'],
    'Put the C=O back where the –OH is.',
    'The –OH is on C3, a secondary carbon. Replacing C–OH (with its H) by C=O gives <b>3-pentanone</b>.',
    ['Reducing pentanal gives 1-pentanol, with the –OH on an end carbon.',
     'Reducing 2-pentanone gives 2-pentanol, with the –OH on C2.',
     'A carboxylic acid group is always at the end of the chain (C1), so it could not give an –OH on C3.'])

add(3, 'A student wants to make the tertiary alcohol 2-methyl-2-butanol by reducing an aldehyde or ketone with [H]. Why will this fail?',
    ['[H] puts an H on the –OH carbon, and a 3° –OH carbon has none.',
     'Ketones cannot be reduced by [H] under any conditions.',
     'Reduction of a ketone always gives a primary alcohol.',
     'Tertiary alcohols are oxidized as soon as they form.'],
    'Look at the carbon that holds the –OH in a tertiary alcohol.',
    '[H] adds one H to the carbonyl carbon. A tertiary alcohol\'s –OH carbon has three carbons and <b>no H</b>, so it can never come from reducing a C=O.',
    ['Ketones are reduced to secondary alcohols.',
     'Reduced ketones give secondary alcohols; aldehydes give primary alcohols.',
     'Tertiary alcohols resist oxidation, because the –OH carbon has no H.'])

# ---------- hemiacetals, acetals ----------
add(2, 'A carbon atom is bonded to an –OH, an –OCH' + S(3) + ', an H and a CH' + S(3) + ' group. What is this carbon part of?',
    ['A hemiacetal', 'An acetal', 'A hemiketal', 'A ketal'],
    'Count the –OR groups, and check for an H on that carbon.',
    'One –OH plus one –OR on a carbon that also has an H (it came from an aldehyde): a <b>hemiacetal</b>.',
    ['An acetal has two –OR groups and no –OH.',
     'A hemiketal has two carbon groups and no H on that carbon (it came from a ketone).',
     'A ketal has two –OR groups and two carbon groups, with no –OH.'])

add(2, 'What forms when acetone reacts with one molecule of methanol (with an acid catalyst)?',
    ['A hemiketal', 'A hemiacetal', 'An acetal', 'An ester'],
    'Acetone is a ketone. How many alcohol molecules have added?',
    'One alcohol adds to the C=O of a ketone, giving a carbon with –OH, –OCH<sub>3</sub> and two carbon groups: a <b>hemiketal</b>.',
    ['A hemiacetal comes from an aldehyde. Acetone is a ketone.',
     'An acetal needs a second alcohol molecule and an aldehyde.',
     'Esters come from a carboxylic acid and an alcohol, not from a ketone.'])

add(1, 'Glucose in solution forms a ring when its –OH on C5 adds to its aldehyde C=O. What kind of carbon is the new ring carbon C1?',
    ['A hemiacetal carbon', 'A ketal carbon', 'A carboxylic acid carbon', 'An ester carbon'],
    'An alcohol (–OH) adding once to an aldehyde gives what?',
    'The C5 –OH adds once to the C1 aldehyde, so C1 ends up with an –OH, a ring –O– and an H: a <b>hemiacetal</b> carbon.',
    ['A ketal needs two –OR groups and comes from a ketone. Glucose is an aldehyde sugar.',
     'There is no –COOH in glucose; the C=O becomes C–OH, not an acid.',
     'Esters form from carboxylic acids. Glucose has none.'])

add(2, 'Fructose in solution forms a ring when an –OH adds to its ketone C=O at C2. What is the new ring carbon C2?',
    ['A hemiketal carbon', 'A hemiacetal carbon', 'An acetal carbon', 'An aldehyde carbon'],
    'Fructose is a ketone sugar.',
    'An –OH adds once to a ketone C=O, so C2 ends up with an –OH, a ring –O– and two carbon groups: a <b>hemiketal</b>.',
    ['A hemiacetal comes from an aldehyde, as in glucose. Fructose\'s C=O is a ketone.',
     'An acetal has two –OR groups and no –OH. The ring carbon still has an –OH.',
     'The C=O is used up in the ring, so C2 is no longer a carbonyl carbon.'])

add(3, 'Ethanal reacts with two molecules of ethanol in acid, and water is released. What is the carbon from the C=O bonded to in the product?',
    ['Two –OCH' + S(2) + 'CH' + S(3) + ' groups, one H and one CH' + S(3), 'One –OH, one –OCH' + S(2) + 'CH' + S(3) + ', one H and one CH' + S(3), 'Two –OH groups, one H and one CH' + S(3), 'A double bond to O and one –OCH' + S(2) + 'CH' + S(3)],
    'The first ethanol makes a hemiacetal. The second replaces its –OH and releases water.',
    'The second ethanol replaces the hemiacetal\'s –OH (lost as H<sub>2</sub>O), so the carbon holds <b>two –OCH<sub>2</sub>CH<sub>3</sub> groups</b> plus its H and CH<sub>3</sub>: an acetal.',
    ['That is the hemiacetal, after only one ethanol has added. The second ethanol replaces the –OH.',
     'Two –OH groups would come from water, not ethanol. Water is released here, not added.',
     'A C=O bonded to –OR is an ester. Here the C=O is gone, replaced by single bonds to two O atoms.'])

add(2, 'Which pair of reactants forms a hemiacetal?',
    ['An aldehyde and one alcohol molecule', 'A ketone and one alcohol molecule', 'An aldehyde and two alcohol molecules', 'A carboxylic acid and an alcohol'],
    'Hemi- means half: one alcohol molecule.',
    'An aldehyde adding <b>one</b> alcohol molecule gives a hemiacetal (–OH and –OR on the same carbon, with an H).',
    ['A ketone plus one alcohol gives a hemiketal.',
     'An aldehyde plus two alcohol molecules gives an acetal.',
     'A carboxylic acid plus an alcohol gives an ester.'])

# ---------- real molecules ----------
add(1, 'Cinnamaldehyde gives cinnamon its flavor. Which group does its name tell you it contains?',
    ['An aldehyde, –CHO', 'A ketone, C–CO–C', 'An alcohol, –OH', 'A carboxylic acid, –COOH'],
    'Look at the end of the name.',
    'The "<span class="nw">-aldehyde</span>" in cinnamaldehyde means it has an <b>aldehyde group, –CHO</b>.',
    ['A ketone would be named with "<span class="nw">-one</span>" (like acetone or carvone).',
     'An alcohol would be named with "<span class="nw">-ol</span>".',
     'A carboxylic acid would be named "…ic acid".'])

add(2, 'Carvone gives spearmint its smell. It has a C=O inside a ring, bonded to two ring carbons. Which family is carvone in?',
    ['Ketone', 'Aldehyde', 'Ester', 'Carboxylic acid'],
    'What is bonded to the C=O carbon?',
    'A C=O carbon bonded to <b>two carbons</b> is a ketone.',
    ['An aldehyde needs an H on the C=O carbon.',
     'An ester needs the C=O carbon to be bonded to an –O–R.',
     'A carboxylic acid needs an –OH on the C=O carbon.'])

add(2, 'In uncontrolled diabetes the body makes "ketone bodies": acetone, acetoacetate and β-hydroxybutyrate. Which one does NOT actually contain a ketone group?',
    ['β-Hydroxybutyrate, CH' + S(3) + 'CH(OH)CH' + S(2) + 'COO<sup>–</sup>', 'Acetone, CH' + S(3) + 'COCH' + S(3), 'Acetoacetate, CH' + S(3) + 'COCH' + S(2) + 'COO<sup>–</sup>', 'All three contain a ketone group.'],
    'Look for a C=O bonded to two carbons in each formula.',
    'β-Hydroxybutyrate has an –OH (alcohol) and a –COO<sup>–</sup> group, but <b>no C=O between two carbons</b>. It is called a ketone body only because it travels with the others.',
    ['Acetone, CH<sub>3</sub>COCH<sub>3</sub>, has a C=O between two CH<sub>3</sub> groups: a ketone.',
     'Acetoacetate has –CO– between CH<sub>3</sub> and CH<sub>2</sub>: a ketone, as well as a carboxylate.',
     'One of them has a C–OH in place of the C=O.'])

add(2, 'Diacetyl, CH' + S(3) + 'COCOCH' + S(3) + ', gives butter flavor to microwave popcorn. What is its IUPAC name?',
    ['2,3-Butanedione', 'Butanal', 'Butanone', 'Butanedial'],
    'Count the carbons and the C=O groups. Two ketone groups use "<span class="nw">-dione</span>".',
    'Four carbons with C=O on C2 and C3, both ketones: <b>2,3-butanedione</b>.',
    ['Butanal has one C=O at the end of the chain (an aldehyde).',
     'Butanone has only one C=O. Diacetyl has two.',
     '"<span class="nw">-dial</span>" means two aldehydes, at both ends. Here both C=O are inside the chain.'])

add(2, 'Vanillin (vanilla flavor) has an –OH and an –OCH' + S(3) + ' on a benzene ring and a –CHO group. Which compound gives a positive Tollens\' test?',
    ['Vanillin', 'Acetone', 'Cyclohexanone', 'Carvone'],
    'Which one has an aldehyde group?',
    'Only <b>vanillin</b> has an aldehyde group (–CHO), which Tollens\' reagent oxidizes. The others are ketones.',
    ['Acetone is a ketone and does not reduce Tollens\' reagent.',
     'Cyclohexanone is a ketone and gives no silver mirror.',
     'Carvone is a ketone and gives no silver mirror.'])

add(1, 'Progesterone and testosterone are steroid hormones. Their names end in <span class="nw">-one</span>. What does that tell you?',
    ['They contain a ketone group.', 'They contain an aldehyde group.', 'They contain only one ring.', 'They contain one –OH group.'],
    'What suffix do ketones use?',
    'The suffix <b>-one</b> marks a ketone. Progesterone and testosterone both have a C=O in a ring.',
    ['Aldehydes use the suffix <span class="nw">-al</span> (or <span class="nw">-aldehyde</span>).',
     '<span class="nw">-one</span> is a functional-group ending, not a count. Steroids have four fused rings.',
     'An –OH is shown by <span class="nw">-ol</span>. (Testosterone also has an –OH, but <span class="nw">-one</span> names the ketone.)'])

add(3, 'Which statements are correct?<br>I. Aldehydes are reduced ([H]) to primary alcohols.<br>II. Ketones are oxidized by Tollens\' reagent.<br>III. Secondary alcohols are oxidized ([O]) to ketones.',
    ['I and III only', 'I only', 'II and III only', 'I, II and III'],
    'Check each one: what does [H] do to an aldehyde, and which family reacts with Tollens\'?',
    'Aldehydes give primary alcohols with [H] (I true). Ketones do not react with Tollens\' reagent (II false). Secondary alcohols give ketones with [O] (III true): <b>I and III only</b>.',
    ['Statement III is also true: [O] turns a secondary alcohol into a ketone.',
     'Statement II is false: ketones have no H on the C=O carbon, so Tollens\' reagent does not oxidize them.',
     'Statement II is false: only aldehydes give a silver mirror.'])

add(3, 'Which statements are correct?<br>I. Acetone molecules hydrogen bond to each other.<br>II. Acetone accepts hydrogen bonds from water.<br>III. Propanal boils higher than butane, which has about the same molar mass.',
    ['II and III only', 'I and II only', 'III only', 'I, II and III'],
    'An H must be on O, N or F to hydrogen bond. Acetone has none.',
    'Acetone has no O–H, so it cannot hydrogen bond to itself (I false). Its C=O oxygen accepts hydrogen bonds from water (II true). Propanal\'s dipole–dipole forces raise its boiling point above butane\'s (III true): <b>II and III only</b>.',
    ['Statement I is false: acetone\'s hydrogens are all on carbon, so acetone cannot hydrogen bond to itself.',
     'Statement II is also true: water\'s O–H hydrogens bond to acetone\'s oxygen.',
     'Statement I is false: acetone has no O–H hydrogen.'])

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'carbonyls-3B.json')
json.dump(Q, open(out, 'w'), ensure_ascii=False, indent=1)
print(len(Q), 'questions ->', out)
