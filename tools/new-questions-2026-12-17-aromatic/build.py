# CHEM 3B Unit 3 (aromatic compounds): 50 new original text-only questions, 2026-12-17.
# Why: Carbon Cosmos! Unit 3 drew from only ~74 bank items, so long sessions repeated questions.
# Each item: t, q, c (c[0] = key), h (hint), w (worked answer), x ("" + one reason per wrong choice), k 0, d 1-3, src.
# Run: python3 build.py  ->  aromatic-3B.json, then: node tools/append_questions.js 3B tools/new-questions-2026-12-17-aromatic/aromatic-3B.json
import json, os

S = lambda n: '<sub>%s</sub>' % n
SRC = 'aromatic-2026-12'
Q = []

def add(d, q, c, h, w, x):
    assert len(c) == 4 and len(x) == 3, q
    Q.append({'t': 'aromatic', 'q': q, 'c': c, 'h': h, 'w': w, 'x': [''] + x, 'k': 0, 'd': d, 'src': SRC})

C6H6 = 'C' + S(6) + 'H' + S(6)
C6H5 = 'C' + S(6) + 'H' + S(5)

# ---------- structure and bonding ----------
add(1, 'What is the hybridization of each carbon atom in benzene, ' + C6H6 + '?',
    ['sp' + '<sup>2</sup>', 'sp' + '<sup>3</sup>', 'sp', 'A mix of sp<sup>2</sup> and sp<sup>3</sup>'],
    'Each ring carbon is bonded to three atoms: two carbons and one hydrogen.',
    'Each carbon has three groups around it (two C and one H) and one p orbital left over for the ring of pi electrons, so every carbon is <b>sp<sup>2</sup></b>, with 120° angles.',
    ['sp<sup>3</sup> carbons have four single bonds, like cyclohexane. Benzene carbons have only three neighbors and a p orbital in the pi ring.',
     'sp carbons have two neighbors and 180° angles, as in an alkyne. Benzene carbons have three neighbors.',
     'All six carbons are the same in benzene; none has four single bonds.'])

add(1, 'What is the C–C–C bond angle inside a benzene ring?',
    ['120°', '109.5°', '180°', '90°'],
    'Benzene is a flat regular hexagon of sp<sup>2</sup> carbons.',
    'A flat regular hexagon has interior angles of <b>120°</b>, the angle of sp<sup>2</sup> carbon.',
    ['109.5° is the tetrahedral angle of sp<sup>3</sup> carbon, as in cyclohexane, which is not flat.',
     '180° is the angle of a straight line (sp carbon), as in an alkyne.',
     '90° would make a square, not a six-membered ring.'])

add(1, 'How many pi (π) electrons are spread around the ring of benzene?',
    ['6', '3', '12', '2'],
    'The Kekulé drawing shows three C=C double bonds. How many electrons are in the pi part of one double bond?',
    'Each of the three drawn C=C double bonds has one pi bond of 2 electrons: 3 × 2 = <b>6 pi electrons</b>, shared evenly by all six carbons.',
    ['3 is the number of double bonds drawn, not the number of electrons. Each pi bond holds 2 electrons.',
     '12 counts every electron in three full double bonds (sigma + pi). Only the pi electrons are spread around the ring.',
     '2 is the pi electron count of a single C=C, as in ethene.'])

add(2, 'The C–C bonds in benzene are all 139 pm long. A typical C–C single bond is 154 pm and a C=C double bond is 134 pm. What does this show?',
    ['Each ring bond is between a single and a double bond, because the pi electrons are spread over the whole ring.',
     'Benzene switches back and forth very fast between two forms with alternating bonds.',
     'Benzene has three single bonds and three double bonds, and 139 pm is their average.',
     'The ring bonds are triple bonds stretched by the ring.'],
    'If benzene really had alternating bonds, would all six bonds have the same length?',
    'All six bonds are identical and <b>in between single and double</b> in length. The pi electrons are delocalized around the ring; the two Kekulé drawings are resonance forms, not two molecules.',
    ['The two Kekulé drawings are resonance forms. Benzene does not flip between them; it is one structure all the time.',
     'Alternating bonds would give three short and three long bonds. All six measured bonds are the same length.',
     'A triple bond (about 120 pm) is shorter than a double bond, and ring carbons with triple bonds could not keep 120° angles.'])

add(1, 'Which molecular formula is benzene?',
    [C6H6, 'C' + S(6) + 'H' + S(12), 'C' + S(6) + 'H' + S(10), 'C' + S(6) + 'H' + S(14)],
    'Each ring carbon in benzene has only one hydrogen.',
    'Six ring carbons, each with one H: <b>' + C6H6 + '</b>.',
    ['C<sub>6</sub>H<sub>12</sub> is cyclohexane (or a hexene): two H on each ring carbon.',
     'C<sub>6</sub>H<sub>10</sub> is cyclohexene: a ring with only one C=C.',
     'C<sub>6</sub>H<sub>14</sub> is hexane, an open chain with no ring.'])

add(2, 'Which statement explains why benzene does not add Br' + S(2) + ' the way cyclohexene does?',
    ['Addition would break the stable ring of six delocalized pi electrons.',
     'Benzene has no double bonds at all, only single bonds.',
     'Benzene is a gas, so it does not mix with liquid bromine.',
     'Bromine atoms are too large to fit on the ring carbons.'],
    'Compare what the ring would lose in addition with what it keeps in substitution.',
    'Delocalizing the pi electrons around the ring makes benzene extra stable. Addition would destroy that ring of electrons, so benzene <b>keeps the ring and swaps an H instead</b> (substitution, with an FeBr<sub>3</sub> catalyst).',
    ['Benzene has pi electrons (often drawn as three C=C), but they are spread over the ring instead of sitting in isolated double bonds.',
     'Benzene is a liquid at room temperature (bp 80 °C), and it mixes well with bromine.',
     'Bromine does bond to a ring carbon in bromobenzene, so size is not the reason.'])

# ---------- naming ----------
add(1, 'What is the common name of methylbenzene, ' + C6H5 + 'CH' + S(3) + ', a paint thinner and solvent?',
    ['Toluene', 'Phenol', 'Aniline', 'Xylene'],
    'Its name is also in TNT: 2,4,6-trinitro…',
    'A benzene ring with one –CH<sub>3</sub> group is <b>toluene</b>.',
    ['Phenol is a benzene ring with an –OH group.',
     'Aniline is a benzene ring with an –NH<sub>2</sub> group.',
     'Xylene has two –CH<sub>3</sub> groups on the ring (dimethylbenzene).'])

add(1, 'What is the common name of ' + C6H5 + 'OH, a benzene ring with an –OH group?',
    ['Phenol', 'Benzyl alcohol', 'Cyclohexanol', 'Toluene'],
    'Its name was used for the first surgical antiseptic, "carbolic acid".',
    'An –OH bonded directly to a benzene ring is <b>phenol</b>.',
    ['Benzyl alcohol, C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub>OH, has a CH<sub>2</sub> between the ring and the –OH.',
     'Cyclohexanol has its –OH on a saturated six-carbon ring, not on a benzene ring.',
     'Toluene has a –CH<sub>3</sub> group on the ring, not an –OH.'])

add(1, 'What is the common name of ' + C6H5 + 'COOH, a food preservative found naturally in cranberries?',
    ['Benzoic acid', 'Benzaldehyde', 'Phenol', 'Acetic acid'],
    '–COOH is a carboxylic acid group.',
    'A benzene ring with a –COOH group is <b>benzoic acid</b>. Its sodium salt, sodium benzoate, is a common preservative.',
    ['Benzaldehyde has a –CHO group (an aldehyde), not –COOH.',
     'Phenol has an –OH on the ring, not a –COOH.',
     'Acetic acid, CH<sub>3</sub>COOH, has no benzene ring.'])

add(1, 'Styrene is the monomer of polystyrene foam cups. It is a benzene ring with a –CH=CH' + S(2) + ' group. What is its IUPAC name?',
    ['Ethenylbenzene', 'Ethylbenzene', 'Ethynylbenzene', 'Methylbenzene'],
    '–CH=CH<sub>2</sub> has a C=C double bond. Which ending (-yl, -enyl, -ynyl) shows that?',
    'A two-carbon group with a double bond is ethenyl (also called vinyl), so styrene is <b>ethenylbenzene</b>.',
    ['Ethylbenzene has –CH<sub>2</sub>CH<sub>3</sub>, a saturated group with no double bond.',
     'Ethynyl means a C≡C triple bond, –C≡CH.',
     'Methylbenzene (toluene) has only one carbon, –CH<sub>3</sub>.'])

add(1, 'On a benzene ring, which positions does the prefix <i>para</i> (p-) describe?',
    ['1 and 4', '1 and 2', '1 and 3', '1 and 5'],
    'Para groups sit directly across the ring from each other.',
    '<b>Para = 1,4</b> (across the ring). Ortho = 1,2 (next to each other) and meta = 1,3.',
    ['1,2 (side by side) is ortho.',
     '1,3 (one carbon between them) is meta.',
     '1,5 is the same as 1,3 counted the other way around the ring, so it is meta, and it is never the lowest numbering.'])

add(2, 'What is the IUPAC name of a benzene ring with a –Br on one carbon and an –NO' + S(2) + ' on the carbon two positions away (one carbon between them)?',
    ['1-Bromo-3-nitrobenzene', '1-Bromo-2-nitrobenzene', '1-Bromo-4-nitrobenzene', '3-Bromo-1-nitrobenzene'],
    'One carbon between them is the meta (1,3) pattern. Which group comes first in the alphabet?',
    'One carbon between the groups means positions 1 and 3. With two prefixes, the one first in the alphabet (bromo) gets C1: <b>1-bromo-3-nitrobenzene</b> (m-bromonitrobenzene).',
    ['1,2 means the groups are on neighboring carbons (ortho), with no carbon between them.',
     '1,4 means directly across the ring (para), with two carbons between them on each side.',
     'The numbers 1 and 3 are right, but the group first in the alphabet (bromo before nitro) gets number 1.'])

add(2, 'A benzene ring has an –OH group and a –Cl directly across the ring from it. What is its IUPAC name?',
    ['4-Chlorophenol', '1-Chloro-4-hydroxybenzene', '4-Hydroxychlorobenzene', '2-Chlorophenol'],
    'When a ring has an –OH, phenol is the parent name and the –OH carbon is C1.',
    'Phenol is the parent, so the –OH carbon is C1. Directly across is C4: <b>4-chlorophenol</b> (p-chlorophenol).',
    ['When –OH is on the ring, the compound is named as a phenol; "hydroxy" is not used as a prefix here.',
     'The –OH makes phenol the parent name, so chlorobenzene is not the parent.',
     '2 means the Cl is on the carbon next to the –OH (ortho), not across the ring.'])

add(2, 'Para-aminobenzoic acid (PABA) was once a common sunscreen ingredient. Which description matches PABA?',
    ['A benzene ring with –NH' + S(2) + ' and –COOH directly across the ring from each other',
     'A benzene ring with –NH' + S(2) + ' and –COOH on neighboring carbons',
     'A benzene ring with –NO' + S(2) + ' and –COOH directly across the ring from each other',
     'A benzene ring with –NH' + S(2) + ' and –CHO directly across the ring from each other'],
    'Break the name apart: para (position), amino (group), benzoic acid (parent).',
    'Benzoic acid is a ring with –COOH (C1). "Para-amino" puts –NH<sub>2</sub> at C4, directly across: <b>4-aminobenzoic acid</b>.',
    ['Neighboring carbons is ortho (1,2), not para.',
     '–NO<sub>2</sub> is a nitro group. An amino group is –NH<sub>2</sub>.',
     '–CHO is an aldehyde. Benzoic acid has a –COOH group.'])

add(1, 'What is the name of the group ' + C6H5 + '– when a benzene ring is a substituent on a longer chain?',
    ['Phenyl', 'Benzyl', 'Hexyl', 'Phenol'],
    'It is like methyl or ethyl, but for a benzene ring.',
    'A benzene ring with one H removed, C<sub>6</sub>H<sub>5</sub>–, is the <b>phenyl</b> group.',
    ['Benzyl is C<sub>6</sub>H<sub>5</sub>CH<sub>2</sub>–, with an extra CH<sub>2</sub> between the ring and the chain.',
     'Hexyl is a saturated six-carbon chain, C<sub>6</sub>H<sub>13</sub>–, with no ring.',
     'Phenol is a compound (C<sub>6</sub>H<sub>5</sub>OH), not a substituent name.'])

add(2, 'What is the IUPAC name of CH' + S(3) + 'CH(' + C6H5 + ')CH' + S(2) + 'CH' + S(2) + 'CH' + S(2) + 'CH' + S(2) + 'CH' + S(3) + '?',
    ['2-Phenylheptane', '6-Phenylheptane', '2-Phenylhexane', '1-Methyl-1-phenylhexane'],
    'Count the chain carbons, then number from the end closer to the ring.',
    'The chain has 7 carbons (heptane), longer than the ring, so the ring is a phenyl substituent. Numbering from the left puts it on C2: <b>2-phenylheptane</b>.',
    ['Numbering from the other end gives 6. Number from the end that gives the substituent the lower number.',
     'Count again: CH<sub>3</sub>, CH, then four CH<sub>2</sub> and a CH<sub>3</sub> make 7 chain carbons.',
     'The –CH<sub>3</sub> on C1 is part of the longest chain, so it is not a separate methyl group.'])

add(2, 'A benzene ring has two –CH' + S(3) + ' groups on neighboring carbons. What is its name?',
    ['1,2-Dimethylbenzene (o-xylene)', '1,3-Dimethylbenzene (m-xylene)', '1,4-Dimethylbenzene (p-xylene)', 'Ethylbenzene'],
    'Neighboring carbons: which prefix (ortho, meta, para) and which numbers?',
    'Neighboring carbons are positions 1 and 2, called ortho: <b>1,2-dimethylbenzene (o-xylene)</b>.',
    ['1,3 (meta) has one ring carbon between the two methyl groups.',
     '1,4 (para) puts the methyl groups directly across the ring.',
     'Ethylbenzene has one –CH<sub>2</sub>CH<sub>3</sub> group, not two separate –CH<sub>3</sub> groups.'])

add(2, 'Salicylic acid, used in acne washes, is a benzene ring with an –OH and a –COOH on neighboring carbons. What is its IUPAC name?',
    ['2-Hydroxybenzoic acid', '4-Hydroxybenzoic acid', '2-Carboxyphenol', '3-Hydroxybenzoic acid'],
    'The carboxylic acid outranks the –OH, so benzoic acid is the parent and its –COOH carbon is C1.',
    '–COOH outranks –OH, so the parent is benzoic acid (–COOH carbon = C1) and the –OH is a hydroxy prefix. Neighboring carbon = C2: <b>2-hydroxybenzoic acid</b>.',
    ['4 puts the –OH directly across the ring (para). In salicylic acid the groups are neighbors.',
     'The carboxylic acid ranks above the –OH, so the name is based on benzoic acid, not phenol.',
     '3 puts one carbon between the groups (meta). Neighbors are positions 1 and 2.'])

add(3, 'Which name is correct for a benzene ring with –CH' + S(3) + ' on C1, –Cl on C2 and –Cl on C4?',
    ['2,4-Dichlorotoluene', '1,3-Dichloro-4-methylbenzene', '2,4-Dichloro-1-toluene', '3,5-Dichlorotoluene'],
    'Toluene can be the parent name. Its –CH<sub>3</sub> carbon is C1 and is not numbered in the name.',
    'With toluene as the parent, the –CH<sub>3</sub> carbon is C1 and the chlorines are on C2 and C4: <b>2,4-dichlorotoluene</b>.',
    ['When the ring is named as methylbenzene, the lowest set of numbers is 1,2,4 (methyl 1, chloro 2 and 4), not 1,3,4.',
     'In toluene the –CH<sub>3</sub> carbon is always C1, so a "1-" in front of toluene is not used.',
     '3,5 would put one Cl two carbons away on each side of the methyl. Here one Cl is right next to it (C2).'])

add(1, 'Which compound is an isomer of ethylbenzene, ' + C6H5 + 'CH' + S(2) + 'CH' + S(3) + ' (C' + S(8) + 'H' + S(10) + ')?',
    ['1,4-Dimethylbenzene (p-xylene)', 'Toluene', 'Styrene (ethenylbenzene)', 'Benzene'],
    'Isomers have the same molecular formula. Write the formula of each choice.',
    'p-Xylene is C<sub>6</sub>H<sub>4</sub>(CH<sub>3</sub>)<sub>2</sub> = <b>C<sub>8</sub>H<sub>10</sub></b>, the same formula as ethylbenzene, so they are structural isomers.',
    ['Toluene is C<sub>7</sub>H<sub>8</sub>: one carbon fewer.',
     'Styrene is C<sub>8</sub>H<sub>8</sub>: its C=C means two fewer H.',
     'Benzene is C<sub>6</sub>H<sub>6</sub>: two fewer carbons.'])

# ---------- reactions ----------
add(1, 'Benzene reacts with Cl' + S(2) + ' and an FeCl' + S(3) + ' catalyst. What type of reaction is this?',
    ['Substitution', 'Addition', 'Elimination', 'Hydrolysis'],
    'Count the H atoms on the ring before and after the reaction.',
    'One ring H is replaced by Cl, giving chlorobenzene and HCl. Swapping one atom for another is <b>substitution</b>; the ring keeps its pi electrons.',
    ['Addition would put two Cl atoms on the ring and destroy its pi ring. Benzene avoids that.',
     'Elimination removes atoms to make a new double bond, as when an alcohol is dehydrated.',
     'Hydrolysis splits a molecule with water, as with an ester or amide.'])

add(1, 'Which reagents turn benzene into nitrobenzene, ' + C6H5 + 'NO' + S(2) + '?',
    ['HNO' + S(3) + ' with H' + S(2) + 'SO' + S(4), 'NH' + S(3) + ' with H' + S(2) + 'O', 'N' + S(2) + ' with an FeCl' + S(3) + ' catalyst', 'HNO' + S(3) + ' with NaOH'],
    'The –NO<sub>2</sub> group comes from nitric acid, helped by a strong acid catalyst.',
    'Nitration uses nitric acid with a sulfuric acid catalyst, <b>HNO<sub>3</sub>/H<sub>2</sub>SO<sub>4</sub></b>. One ring H is replaced by –NO<sub>2</sub>, and water forms.',
    ['Ammonia has no oxygen, so it cannot supply a –NO<sub>2</sub> group.',
     'N<sub>2</sub> is very unreactive, and FeCl<sub>3</sub> is the catalyst for chlorination, not nitration.',
     'NaOH would neutralize the nitric acid. Nitration needs a strong acid catalyst, not a base.'])

add(1, 'Benzene reacts with Br' + S(2) + ' and FeBr' + S(3) + '. Besides bromobenzene, what else forms?',
    ['HBr', 'H' + S(2), 'Br' + S(2) + ' again, unchanged', 'H' + S(2) + 'O'],
    'One ring H leaves. What can it bond with?',
    'Br replaces one ring H. The H that leaves joins the other Br atom: C<sub>6</sub>H<sub>6</sub> + Br<sub>2</sub> → C<sub>6</sub>H<sub>5</sub>Br + <b>HBr</b>. FeBr<sub>3</sub> is the catalyst and is not used up.',
    ['No H–H bond forms. The H that leaves the ring bonds to the second Br atom.',
     'Br<sub>2</sub> is used up: one Br goes onto the ring and the other leaves as HBr.',
     'No oxygen is in the reactants, so water cannot form. Water forms in nitration, with HNO<sub>3</sub>.'])

add(2, 'Benzene is heated with SO' + S(3) + ' in concentrated H' + S(2) + 'SO' + S(4) + '. What is the organic product?',
    ['Benzenesulfonic acid, ' + C6H5 + 'SO' + S(3) + 'H', 'Phenol, ' + C6H5 + 'OH', 'Sulfobenzene, ' + C6H6 + 'SO' + S(3), 'Cyclohexane, C' + S(6) + 'H' + S(12)],
    'This is sulfonation: an H on the ring is replaced by a group from SO<sub>3</sub>.',
    'Sulfonation replaces one ring H with –SO<sub>3</sub>H, giving <b>benzenesulfonic acid</b>. Detergents are made this way from alkylbenzenes.',
    ['Phenol has an –OH on the ring. Sulfonation puts a sulfur group on the ring.',
     'Benzene does not simply add SO<sub>3</sub>: one ring H is replaced, so the product has only five ring H.',
     'Cyclohexane would need H<sub>2</sub> added to the ring. No hydrogen is added here.'])

add(2, 'Chlorobenzene is needed, made from benzene. Which reagents should be used?',
    ['Cl' + S(2) + ' with FeCl' + S(3), 'Cl' + S(2) + ' alone, at room temperature in the dark', 'HCl with H' + S(2) + 'SO' + S(4), 'NaCl in water'],
    'Benzene resists reacting with halogens unless a catalyst helps.',
    'Benzene reacts with chlorine only with a Lewis-acid catalyst: <b>Cl<sub>2</sub>/FeCl<sub>3</sub></b> replaces one ring H with Cl and makes HCl.',
    ['Without a catalyst, Cl<sub>2</sub> does not react with benzene under these conditions. Alkenes would react, but benzene does not.',
     'HCl adds to alkenes, but it does not put Cl on a benzene ring.',
     'Chloride ions in salt water do not react with benzene.'])

add(2, 'In a lab, a few drops of red-brown bromine solution are added to two test tubes, one with cyclohexene and one with benzene. No catalyst is used. What is seen?',
    ['The color disappears with cyclohexene but stays with benzene.',
     'The color disappears in both tubes.',
     'The color stays with cyclohexene but disappears with benzene.',
     'The color stays in both tubes.'],
    'Which compound has an ordinary C=C that adds Br<sub>2</sub> quickly?',
    'Cyclohexene adds Br<sub>2</sub> across its C=C at once, so the red-brown color fades. Benzene does not react without a catalyst, so <b>its tube stays colored</b>.',
    ['Benzene does not add Br<sub>2</sub> without a catalyst, so its tube keeps the bromine color.',
     'This has the two compounds reversed: the alkene reacts and benzene does not.',
     'Cyclohexene has a normal C=C double bond, which adds Br<sub>2</sub> quickly and removes the color.'])

add(2, 'Chlorobenzene, ' + C6H5 + 'Cl, is chlorinated again with Cl' + S(2) + '/FeCl' + S(3) + ', replacing one more ring H. How many different dichlorobenzene products are possible?',
    ['3', '1', '2', '5'],
    'The second Cl can go next to, one carbon away from, or across from the first.',
    'The second Cl can be ortho (1,2), meta (1,3) or para (1,4). Positions 5 and 6 repeat 3 and 2, so there are <b>3</b> products.',
    ['More than one ring position is open, and they are not all equal to each other.',
     'Ortho, meta and para are three different arrangements; para is the third one.',
     'There are five open ring H, but positions 2 and 6 give the same compound, as do 3 and 5.'])

add(1, 'Benzene reacts with Br' + S(2) + '/FeBr' + S(3) + ' so that one H is replaced. How many different monobromo products are possible?',
    ['1', '2', '3', '6'],
    'Are any of benzene\'s six H atoms different from the others?',
    'All six H on benzene are equivalent, so replacing any one gives the same compound: <b>1</b> product, bromobenzene.',
    ['Every ring position is the same in benzene, so there are no two different products.',
     'Ortho, meta and para describe the positions of two groups. With only one Br, there is one product.',
     '6 counts the H atoms, but all six give the same molecule when replaced.'])

add(3, 'Toluene, ' + C6H5 + 'CH' + S(3) + ', reacts with Cl' + S(2) + '/FeCl' + S(3) + ' so that one ring H is replaced. How many different ring-monochloro products are possible?',
    ['3', '1', '5', '2'],
    'Count the ring positions relative to the –CH<sub>3</sub>: next to it, one away, and across.',
    'The Cl can be ortho, meta or para to the –CH<sub>3</sub>. The other two positions repeat ortho and meta, so there are <b>3</b> products (2-, 3- and 4-chlorotoluene).',
    ['Unlike benzene, toluene\'s ring H are not all equivalent: their distance from the –CH<sub>3</sub> differs.',
     'There are five ring H, but the two ortho H give the same compound, as do the two meta H.',
     'Count again: ortho, meta and para make three positions, not two.'])

add(2, 'Polystyrene is made by joining many styrene molecules (ethenylbenzene). What happens to the benzene rings during polymerization?',
    ['They stay intact; only the C=C in the –CH=CH' + S(2) + ' group reacts.',
     'They open up and link together into long chains.',
     'They become cyclohexane rings by adding hydrogen.',
     'They lose their H atoms and join directly ring to ring.'],
    'Which double bond reacts the way an alkene does?',
    'The –CH=CH<sub>2</sub> group is an ordinary alkene and undergoes addition polymerization. <b>The benzene rings are unchanged</b> and hang off the chain.',
    ['Benzene rings are very stable and do not open during polymerization.',
     'No hydrogen is added in polymerization. The ring keeps its pi electrons.',
     'The chain forms by addition at the C=C outside the ring, not by joining rings to each other.'])

add(3, 'Which statements about the reactions of benzene are correct?<br>I. Nitration gives nitrobenzene and water.<br>II. Chlorination needs an FeCl<sub>3</sub> catalyst.<br>III. Br<sub>2</sub> adds across a ring double bond, as with an alkene.',
    ['I and II only', 'I only', 'II and III only', 'I, II and III'],
    'Benzene keeps its ring of pi electrons in its reactions.',
    'Nitration replaces an H with –NO<sub>2</sub> and forms water (I). Halogenation needs a Lewis-acid catalyst (II). Benzene does not add Br<sub>2</sub> like an alkene (III is false): <b>I and II only</b>.',
    ['Statement II is also true: without FeCl<sub>3</sub>, Cl<sub>2</sub> does not substitute onto the ring.',
     'Statement III is false: benzene undergoes substitution, not addition. Statement I is true.',
     'Statement III is false: addition would destroy the stable ring of pi electrons.'])

# ---------- physical properties ----------
add(1, 'Benzene is a liquid at room temperature. How does it behave with water?',
    ['It does not dissolve and floats on top, because it is nonpolar and less dense than water.',
     'It dissolves completely, because it has many C–H bonds.',
     'It does not dissolve and sinks, because it is denser than water.',
     'It reacts with water to make phenol.'],
    'Benzene has only C and H atoms. Its density is 0.88 g/mL.',
    'Benzene is a nonpolar hydrocarbon, so it <b>does not mix with water</b>. With a density of 0.88 g/mL it floats on top.',
    ['C–H bonds are nonpolar and cannot hydrogen bond, so benzene does not dissolve in water.',
     'Benzene (0.88 g/mL) is less dense than water (1.00 g/mL), so it floats.',
     'Benzene does not react with water. Making phenol takes other reactions.'])

add(2, 'Phenol (C' + S(6) + 'H' + S(6) + 'O, molar mass 94 g/mol) boils at 182 °C. Toluene (C' + S(7) + 'H' + S(8) + ', 92 g/mol) boils at 111 °C. What explains the difference?',
    ['Phenol molecules hydrogen bond to each other through their –OH groups.',
     'Phenol has a larger molar mass, so its London forces are much stronger.',
     'Toluene has a benzene ring and phenol does not.',
     'Toluene is ionic and phenol is covalent.'],
    'Both have a benzene ring and almost the same molar mass and electron count. What does phenol have that toluene lacks?',
    'The molar masses (94 vs 92 g/mol) and electron counts (50 vs 50) are almost the same, so London forces are similar. <b>Phenol\'s –OH lets it hydrogen bond</b>, which raises its boiling point by about 70 °C.',
    ['94 and 92 g/mol (and 50 electrons each) give nearly equal London forces. That cannot explain a 70 °C difference.',
     'Both compounds have a benzene ring: phenol is C<sub>6</sub>H<sub>5</sub>OH and toluene is C<sub>6</sub>H<sub>5</sub>CH<sub>3</sub>.',
     'Both are molecular (covalent) compounds; neither is ionic.'])

add(2, 'Which compound is most soluble in water?',
    ['Phenol, ' + C6H5 + 'OH', 'Toluene, ' + C6H5 + 'CH' + S(3), 'Chlorobenzene, ' + C6H5 + 'Cl', 'Naphthalene, C' + S(10) + 'H' + S(8)],
    'Look for a group that can hydrogen bond with water.',
    '<b>Phenol\'s –OH</b> hydrogen bonds with water, so it dissolves somewhat (about 8 g per 100 mL). The others have no –OH and barely dissolve.',
    ['Toluene is a hydrocarbon. It has no –OH and cannot hydrogen bond with water.',
     'The C–Cl bond is polar, but chlorobenzene cannot hydrogen bond with water, so it barely dissolves.',
     'Naphthalene is a large nonpolar hydrocarbon and is almost insoluble in water.'])

add(2, 'Toluene is used to dissolve paint and grease, but not to rinse sugar off lab glass. Why?',
    ['Toluene is nonpolar, so it dissolves nonpolar oils but not polar sugar.',
     'Toluene is polar, so it dissolves only other polar compounds.',
     'Toluene reacts with sugar to make benzene.',
     'Sugar is nonpolar, and nonpolar compounds never dissolve in toluene.'],
    'Like dissolves like.',
    'Toluene is a nonpolar hydrocarbon. It dissolves nonpolar grease and paint, but <b>not polar sugar</b>, which has many –OH groups (use water for sugar).',
    ['Toluene has only C–H and C–C bonds, so it is nonpolar.',
     'Toluene does not react with sugar; it simply does not dissolve it.',
     'Sugar is very polar, with many –OH groups that hydrogen bond with water.'])

# ---------- phenols ----------
add(2, 'Phenol reacts with aqueous NaOH, but cyclohexanol does not react noticeably. What does this show?',
    ['Phenol is a stronger acid than an ordinary alcohol.',
     'Phenol is a base and cyclohexanol is an acid.',
     'Cyclohexanol is a stronger acid than phenol.',
     'Phenol is a strong acid, like HCl.'],
    'NaOH is a base. Which compound gives up H<sup>+</sup> to it?',
    'Phenol loses H<sup>+</sup> to OH<sup>–</sup>, making sodium phenoxide and water, because the ring stabilizes the phenoxide ion. <b>Phenol is a stronger acid than ordinary alcohols</b>, though still a weak acid.',
    ['Phenol acts as an acid here: it gives H<sup>+</sup> to the base OH<sup>–</sup>.',
     'It is the other way around: phenol reacts with NaOH and cyclohexanol does not, so phenol is the stronger acid.',
     'Phenol is a weak acid (much weaker than HCl or even acetic acid). It is only stronger than ordinary alcohols.'])

add(2, 'Phenol reacts with NaOH. What are the products?',
    ['Sodium phenoxide (C' + S(6) + 'H' + S(5) + 'O<sup>–</sup> Na<sup>+</sup>) and water',
     'Sodium benzoate and hydrogen gas',
     'Benzene and NaOH·H' + S(2) + 'O',
     'Cyclohexanol and sodium oxide'],
    'An acid plus a hydroxide gives a salt and water.',
    'Phenol gives its –OH hydrogen to OH<sup>–</sup>: C<sub>6</sub>H<sub>5</sub>OH + NaOH → <b>C<sub>6</sub>H<sub>5</sub>O<sup>–</sup>Na<sup>+</sup> + H<sub>2</sub>O</b>.',
    ['Sodium benzoate comes from benzoic acid (–COOH), and no H<sub>2</sub> gas forms with NaOH.',
     'The ring keeps its O atom; the oxygen is not removed to give benzene.',
     'Phenol is not changed into cyclohexanol; the ring keeps its pi electrons.'])

add(1, 'Joseph Lister began antiseptic surgery in the 1860s by spraying a dilute solution of one compound, called carbolic acid. Which compound is it?',
    ['Phenol', 'Toluene', 'Benzoic acid', 'Ethanol'],
    'Carbolic acid is a benzene ring with an –OH group.',
    'Carbolic acid is <b>phenol</b>, C<sub>6</sub>H<sub>5</sub>OH. Phenol derivatives are still used as disinfectants and in sore-throat sprays.',
    ['Toluene is a solvent with a –CH<sub>3</sub> on the ring, not an –OH.',
     'Benzoic acid has a –COOH group. It is a food preservative, not "carbolic acid".',
     'Ethanol is a disinfectant too, but it has no benzene ring and was not called carbolic acid.'])

add(2, 'Rank from most acidic to least acidic: benzoic acid (' + C6H5 + 'COOH), phenol (' + C6H5 + 'OH), benzyl alcohol (' + C6H5 + 'CH' + S(2) + 'OH).',
    ['Benzoic acid > phenol > benzyl alcohol', 'Phenol > benzoic acid > benzyl alcohol', 'Benzyl alcohol > phenol > benzoic acid', 'Benzoic acid > benzyl alcohol > phenol'],
    'Carboxylic acids are the most acidic, then phenols, then ordinary alcohols.',
    'A carboxylic acid (–COOH) is the strongest of these weak acids, then a phenol (–OH on the ring). Benzyl alcohol is an ordinary alcohol (its –OH is on a CH<sub>2</sub>): <b>benzoic acid > phenol > benzyl alcohol</b>.',
    ['Phenol is less acidic than a carboxylic acid such as benzoic acid.',
     'This is the reverse order: the carboxylic acid is the most acidic.',
     'Benzyl alcohol\'s –OH is on a CH<sub>2</sub>, not on the ring, so it is an ordinary alcohol, less acidic than phenol.'])

add(2, 'Catechol is a benzene ring with two –OH groups on neighboring carbons; the same ring is in adrenaline and dopamine. What is its IUPAC name?',
    ['1,2-Benzenediol', '1,3-Benzenediol', '1,4-Benzenediol', 'Cyclohexane-1,2-diol'],
    'Two –OH groups on a benzene ring is a benzenediol. Neighboring carbons are positions…?',
    'Two –OH groups on neighboring carbons (ortho, 1,2) make <b>1,2-benzenediol</b>.',
    ['1,3-Benzenediol (resorcinol) has one carbon between the –OH groups.',
     '1,4-Benzenediol (hydroquinone) has the –OH groups across the ring.',
     'Cyclohexane has no ring of pi electrons. Catechol\'s ring is a benzene ring.'])

add(2, 'Hexylresorcinol, an antiseptic in some throat lozenges, is a phenol with a long carbon chain. Which part of the molecule makes it a phenol?',
    ['–OH groups bonded directly to the benzene ring',
     'The six-carbon hexyl chain',
     'The C=C double bonds drawn in the ring',
     'An –OH group at the end of the hexyl chain'],
    'A phenol has its –OH on a particular kind of carbon.',
    'A phenol is any compound with an <b>–OH bonded directly to a benzene ring</b>. Hexylresorcinol has two of them (it is 4-hexyl-1,3-benzenediol).',
    ['The hexyl chain is an alkyl group. Alkyl groups do not make a compound a phenol.',
     'The ring alone makes the compound aromatic; the –OH on the ring makes it a phenol.',
     'An –OH on a chain carbon would make an ordinary alcohol, not a phenol.'])

# ---------- real molecules and health ----------
add(1, 'Which amino acid has a benzene ring in its side chain?',
    ['Phenylalanine', 'Alanine', 'Serine', 'Lysine'],
    'Look for "phenyl" in a name.',
    '<b>Phenylalanine</b> has a –CH<sub>2</sub>C<sub>6</sub>H<sub>5</sub> side chain (a benzyl group). Tyrosine and tryptophan also have aromatic rings.',
    ['Alanine\'s side chain is just –CH<sub>3</sub>.',
     'Serine\'s side chain is –CH<sub>2</sub>OH, with no ring.',
     'Lysine\'s side chain is a four-carbon chain ending in –NH<sub>2</sub>, with no ring.'])

add(2, 'Diet sodas sweetened with aspartame carry the warning "Phenylketonurics: contains phenylalanine." People with PKU cannot convert phenylalanine into tyrosine. What is the structural difference between the two amino acids?',
    ['Tyrosine has an –OH on the benzene ring (it is a phenol); phenylalanine does not.',
     'Tyrosine has no benzene ring; phenylalanine has one.',
     'Tyrosine has two benzene rings; phenylalanine has one.',
     'Tyrosine has a –NO' + S(2) + ' group on the ring; phenylalanine does not.'],
    'The body adds one group to the ring of phenylalanine to make tyrosine.',
    'Both have a –CH<sub>2</sub>–ring side chain. In <b>tyrosine the ring carries an –OH</b> (para), so its side chain is a phenol.',
    ['Both amino acids have a benzene ring in their side chains.',
     'Each has one ring. Tryptophan is the amino acid with a two-ring (indole) side chain.',
     'The body adds an –OH, not a nitro group. Nitro groups are not in amino acids.'])

add(2, 'Benzo[a]pyrene, found in cigarette smoke and charred meat, is a known carcinogen. Which class of compounds does it belong to?',
    ['Polycyclic aromatic hydrocarbons (PAHs)', 'Phenols', 'Aromatic amines', 'Cycloalkanes'],
    'Its name has no oxygen or nitrogen groups, and it is made of several fused benzene rings.',
    'Benzo[a]pyrene has five fused benzene rings and only C and H atoms: a <b>polycyclic aromatic hydrocarbon (PAH)</b>.',
    ['A phenol needs an –OH on the ring. Benzo[a]pyrene has only C and H.',
     'An aromatic amine needs a nitrogen group. Benzo[a]pyrene has no nitrogen.',
     'Cycloalkane rings have only single bonds. Benzo[a]pyrene is made of benzene rings.'])

add(2, 'Vanillin gives vanilla its flavor. Its ring carries an –OH, an –OCH' + S(3) + ' and a –CHO group. Which three functional groups are in vanillin?',
    ['Phenol, ether and aldehyde', 'Alcohol, ester and ketone', 'Phenol, ester and carboxylic acid', 'Alcohol, ether and ketone'],
    '–OH on a ring, R–O–R and a –CHO at the end of a carbon.',
    '–OH on the ring is a phenol, –OCH<sub>3</sub> is an ether (C–O–C), and –CHO is an aldehyde: <b>phenol, ether and aldehyde</b>.',
    ['An –OH on a benzene ring is a phenol, not an ordinary alcohol, and –CHO is an aldehyde, not a ketone.',
     '–OCH<sub>3</sub> has no C=O next to the O, so it is an ether, not an ester. –CHO is an aldehyde, not an acid.',
     'A ketone has C=O between two carbons. –CHO has an H on the carbonyl carbon, so it is an aldehyde.'])

add(2, 'Ibuprofen has a benzene ring with an isobutyl group and a –CH(CH' + S(3) + ')COOH group directly across the ring from each other. How are these two groups arranged?',
    ['Para (1,4)', 'Ortho (1,2)', 'Meta (1,3)', 'They are on the same carbon.'],
    'Directly across the ring is which prefix?',
    'Groups directly across a benzene ring are <b>para (1,4)</b>.',
    ['Ortho (1,2) means the groups are on neighboring carbons.',
     'Meta (1,3) has one carbon between the groups.',
     'Each ring carbon has room for only one substituent in benzene compounds like this.'])

add(2, 'Methyl salicylate gives wintergreen its smell and is in some muscle-rub creams. It is a benzene ring with an –OH and a –COOCH' + S(3) + ' on neighboring carbons. Which functional groups does it have?',
    ['Phenol and ester', 'Alcohol and ketone', 'Phenol and carboxylic acid', 'Ether and aldehyde'],
    '–COOCH<sub>3</sub>: is there an H on the oxygen, or a carbon?',
    '–OH on the ring is a phenol. –COOCH<sub>3</sub> has C=O bonded to O–CH<sub>3</sub>, an ester: <b>phenol and ester</b>.',
    ['An –OH bonded to a benzene ring is a phenol, and –COOCH<sub>3</sub> is an ester, not a ketone.',
     '–COOCH<sub>3</sub> has a CH<sub>3</sub>, not an H, on the oxygen, so it is an ester, not a carboxylic acid.',
     'There is no –CHO group, and the O–CH<sub>3</sub> is part of an ester because it is bonded to C=O.'])

add(2, 'Benzocaine, a numbing agent in sore-throat sprays, is ethyl 4-aminobenzoate. Which two groups are on its benzene ring, and how are they arranged?',
    ['An amino group and an ester, para (1,4)', 'An amino group and a carboxylic acid, ortho (1,2)', 'A nitro group and an ester, para (1,4)', 'An amide and an ether, meta (1,3)'],
    'Read the name: 4-amino (position and group) and ethyl …benzoate (an ester of benzoic acid).',
    '"4-Amino" puts –NH<sub>2</sub> at C4, across from the C1 group. "Ethyl …benzoate" is the ester –COOCH<sub>2</sub>CH<sub>3</sub>: <b>amino and ester, para</b>.',
    ['"Ethyl …benzoate" names an ester, not a free acid, and 4 means para, not ortho.',
     'Amino is –NH<sub>2</sub>; a nitro group would be –NO<sub>2</sub>.',
     'There is no C=O bonded to the N, so it is an amine, not an amide; and 4 means para.'])

add(1, 'Which of these compounds is aromatic?',
    ['Aniline, ' + C6H5 + 'NH' + S(2), 'Cyclohexane, C' + S(6) + 'H' + S(12), 'Cyclohexene, C' + S(6) + 'H' + S(10), 'Hexane, C' + S(6) + 'H' + S(14)],
    'Aromatic compounds contain a benzene ring.',
    'Aniline is a benzene ring with an –NH<sub>2</sub> group, so it is <b>aromatic</b>. The others have no benzene ring.',
    ['Cyclohexane is a ring, but it has only single bonds: it is a cycloalkane.',
     'Cyclohexene has one ordinary C=C in its ring: it is a cycloalkene, not aromatic.',
     'Hexane is an open chain with no ring.'])

add(1, 'Long ago, "aromatic" meant "pleasant-smelling". In organic chemistry today, what does "aromatic compound" mean?',
    ['A compound with a benzene-like ring', 'Any compound with a strong smell', 'Any compound that contains a ring', 'Any compound with a C=C double bond'],
    'Many aromatic compounds have no smell at all.',
    'Today "aromatic" means a compound with a <b>benzene-like ring</b> whose pi electrons are spread around the ring, whatever it smells like.',
    ['Smell is not the test: many aromatic compounds are odorless, and many smelly compounds (like esters) are not aromatic.',
     'Cyclohexane has a ring but is not aromatic. Its ring has no pi electrons.',
     'Alkenes have C=C bonds but are not aromatic.'])

add(2, 'Benzene causes leukemia with long exposure, so solvents now use toluene instead. In the liver, toluene\'s –CH' + S(3) + ' group is oxidized ([O]). What is the oxidation product?',
    ['Benzoic acid, ' + C6H5 + 'COOH', 'Benzene, ' + C6H6, 'Phenol, ' + C6H5 + 'OH', 'Cyclohexane, C' + S(6) + 'H' + S(12)],
    'Oxidizing a –CH<sub>3</sub> group all the way gives which group?',
    'Repeated [O] turns –CH<sub>3</sub> into –CH<sub>2</sub>OH, then –CHO, then –COOH: toluene becomes <b>benzoic acid</b>, which the body joins to glycine and excretes (as hippuric acid). Benzene has no side chain to oxidize this way.',
    ['Benzene would need the whole –CH<sub>3</sub> group removed. Oxidation changes the group instead.',
     'Phenol has the –OH on the ring itself. Here the side-chain carbon is oxidized.',
     'Cyclohexane would need hydrogen added to the ring, which is reduction, not oxidation.'])

add(1, 'How many hydrogen atoms are on the ring of a dichlorobenzene, C' + S(6) + 'H' + S(4) + 'Cl' + S(2) + '?',
    ['4', '6', '2', '5'],
    'Each Cl replaces one ring H.',
    'Benzene has 6 ring H. Two are replaced by Cl, leaving <b>4</b>.',
    ['6 is the H count of benzene itself, before any H is replaced.',
     '2 is the number of Cl atoms, not H atoms.',
     '5 H would leave room for only one substituent (as in chlorobenzene).'])

add(3, 'Naphthalene, C' + S(10) + 'H' + S(8) + ', has two fused benzene rings. Replacing one H with Cl can give how many different monochloronaphthalenes?',
    ['2', '1', '4', '8'],
    'Naphthalene\'s H atoms come in two kinds: those next to the shared carbons, and those farther away.',
    'The 8 H are of two kinds: 4 next to the fused carbons (positions 1, 4, 5, 8) and 4 farther away (2, 3, 6, 7). So there are <b>2</b> products, 1-chloro- and 2-chloronaphthalene.',
    ['Unlike benzene, naphthalene\'s H atoms are not all equivalent.',
     'The 8 H fall into just 2 sets of equivalent positions, not 4.',
     '8 counts the H atoms, but many of them give the same compound when replaced.'])

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aromatic-3B.json')
json.dump(Q, open(out, 'w'), ensure_ascii=False, indent=1)
print(len(Q), 'questions ->', out)
