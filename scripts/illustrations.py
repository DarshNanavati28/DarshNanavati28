"""Small pixel icons for the island inventory, drawn from original grids."""

PATTERNS = {
    'devices': [
        '  ...........   ','  .aaaaaaaaa.   ','  .abbbbbbbab...','  .abccbbba.aaba',
        '  .abcccbbababb.','  .abbbbbbababb.','  ..........abb.',' ...........abb.',
        '.aaaaaaaaaa.aab.','............ .. '],
    'chess': [
        '      .. ..   ','     .aa.aa.  ','    .aaaaaaa. ','   .caabaaaa. ',
        '  .ccaaaaaaa. ',' .ccaa..aaaa. ','  .... .aaaa. ','      .aaaa.  ',
        '     .aaaaa.  ','    .aaaaaaa. ','   .......... ','   .cccccccc. '],
    'redirect': [
        ' .........    ','.aaaaaaaaa.   ','.accccccca.   ','.accccaaaa.   ',
        ' .........    ','   .          ','   .     .    ','   ......c.   ',
        '         .    ','      ....... ','     .ccccccc.','      ....... '],
    'glass': [
        '      ..      ','    ..cc..    ','  ..ccaacc..  ',' .ccaaaabbcc. ',
        ' .caaaabbabc. ',' .caaabbbabc. ','  .aaabbabc.  ','  .aaaabbbc.  ',
        '   .aaaabb.   ','    .aaab.    ','     .ab.     ','      ..      '],
    'saturn': [
        '     ....     ','   ..cccc..   ','  .aaaaacca. .',' .bbbbbbbaa.cc',
        ' .aaaaaacc.cc.',' .bbbbccccc.  ',' ..cccccaaa.  ','.ccccbbbba.   ',
        ' .. .aaaa.    ','     ....     '],
    'trophy': [
        ' . ........ . ',' .c.aaaaaa.c. ',' .c.ccaabb.c. ','  .c.aaab.c.  ',
        '   ...aa...   ','     .cc.     ','      cc      ','     .cc.     ',
        '   ..cccc..   ','   ........   '],
    'code': [
        '     .c.    ','  .c..c..c. ',' .c. .c. .c.','.c. .c.   .c',
        ' .c..c.  .c.','  .c.c. .c. ','    .c.     '],
    'flag': [
        '  .cccccc.  ','  .caacaaa. ','  .caacaaa. ','  .cccccc.  ',
        '  .         ','  .         ','  .         ',' ..         '],
}


def icon(kind, x, y, scale, accent):
    colors={'.':'#182639','a':accent,'b':'#4c7981','c':'#fff2bf'}
    paths={c:[] for c in colors}
    for j,row in enumerate(PATTERNS[kind]):
        for i,c in enumerate(row):
            if c in paths:
                paths[c].append(f'M{i} {j}h1v1h-1z')
    return (f'<g transform="translate({x} {y}) scale({scale})">' +
            ''.join(f'<path fill="{colors[c]}" d="{"".join(coords)}"/>' for c,coords in paths.items()) + '</g>')
