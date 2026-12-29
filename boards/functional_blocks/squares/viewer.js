'use strict';
window.pages = {};
const $ = id => document.getElementById(id),
    L = window.library;
const esc = v => String(v ?? '').replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
const link = (url, label) => '<a href="' + esc(url) + '">' + esc(label) + '</a>';
const nice = v => ({
    usb_c_data: 'USB-C data',
    exposed_io: 'Exposed I/O',
    rf: 'RF'
})[v] || v.replaceAll('_', ' ').replace(/^./, c => c.toUpperCase());
const query = new URLSearchParams(location.search);
const key = query.get('board') || '5fe10d';
const circuit = L.circuits[key];
const pageUrl = (k, b) => '?board=' + encodeURIComponent(k) + (b ? '&block=' + encodeURIComponent(b) : '');
const palette = {
    indicator: ['#ff508d', '#180c21', '#b40b51'],
    power_supply: ['#ffda24', '#171328', '#774700'],
    connector: ['#244bea', '#ffffff', '#163bc9'],
    programming: ['#b197ff', '#15112c', '#5630ab'],
    controller: ['#16dfb3', '#091f28', '#006956'],
    test: ['#ff874b', '#1d1021', '#913407'],
    sensor: ['#64dcff', '#061428', '#064469'],
    analog: ['#ffad7e', '#161225', '#a43700'],
    configuration: ['#d0ed5c', '#131229', '#3d5900'],
    unresolved: ['#d9dbe5', '#101125', '#474856']
};
const aliases = {
    battery: 'power_supply',
    protection: 'power_supply',
    lighting: 'indicator',
    illumination: 'indicator',
    display: 'indicator',
    logic: 'controller',
    communication: 'connector',
    interface: 'connector',
    memory: 'programming',
    input: 'sensor',
    level_translation: 'configuration',
    audio: 'analog',
    clock: 'test'
};

function style(r) {
    const [bg, fg, accent] = palette[r] || palette[aliases[r]] || palette.controller;
    return ' style="--bg:' + bg + ';--fg:' + fg + ';--accent:' + accent + '"';
}
const glyphs = {
    controller: 'M8 8H32V32H8Z M15 15H25V25H15Z M13 2V8 M21 2V8 M29 2V8 M13 32V38 M21 32V38 M29 32V38 M2 13H8 M2 21H8 M2 29H8 M32 13H38 M32 21H38 M32 29H38',
    indicator: 'M12 20A8 8 0 1 0 28 20A8 8 0 1 0 12 20 M20 1V6 M20 34V39 M1 20H6 M34 20H39 M7 7L10 10 M30 30L33 33 M7 33L10 30 M30 10L33 7',
    connector: 'M4 11H36V29H4Z M12 19V21 M20 19V21 M28 19V21 M12 29V36 M20 29V36 M28 29V36',
    power_supply: 'M24 2L6 23H18L15 38L34 15H21Z',
    programming: 'M12 10L3 20L12 30 M28 10L37 20L28 30 M24 4L16 36',
    test: 'M6 20A14 14 0 1 0 34 20A14 14 0 1 0 6 20 M20 1V12 M20 28V39 M1 20H12 M28 20H39 M19 20H21'
};

function glyph(r) {
    const path = glyphs[r] || glyphs[aliases[r]] || 'M3 20H10L15 7L23 33L29 20H37';
    return '<svg viewBox="0 0 40 40" aria-hidden="true"><path d="' + path + '" stroke="currentColor" stroke-width="3" fill="none" stroke-linejoin="round" stroke-linecap="round"/></svg>';
}
const nav = path => L.repo + '/tree/main/navigation/' + path.map(encodeURIComponent).join('/');

function trail(path, component = false) {
    const address = !component && L.examples[path.join('/')];
    if (address) {
        const [family, , number] = address.split('/');
        const stop = path.findIndex((_, i) => path.slice(0, i + 1).join('_') === family);
        return trail(L.renamed?.[path.join('/')] || path.slice(0, stop + 1)) + ' / ' + link(L.repo + '/tree/main/parts/' + address, number);
    }
    return '<span class="path">' + path.map((v, i) => {
        const prefix = path.slice(0, i + 1);
        const dest = component ? (i === path.length - 1 ? 'https://oom.lt/' + path.join('_') : '#parts-' + prefix.join('_')) : nav(prefix);
        return link(dest, v);
    }).join('_<wbr>') + '</span>';
}
const partPath = p => trail(L.parts[p] || [p], true);
const button = (id, label, extra = '') => '<button type="button" data-pick="' + esc(id) + '" ' + extra + '>' + esc(label) + '</button>';
let board, sample, groups, blocks, pattern, mode = 1,
    focus = -1,
    chosen = '',
    opened = new Set(),
    expanded = new Set();
const refcount = items => new Set(items.flatMap(b => b.items.map(p => p.ref))).size;

function host(b) {
    const anchor = b ? '#' + (L.boards[key][3] ? key + '/' : '') + b : '';
    return '../../parts/' + board.id + '/functional_blocks.html' + anchor;
}

function groupFor(id) {
    return groups.findIndex(g => g.ids.includes(id))
}

function title(b) {
    const item = circuit.names[b.id];
    if (item) return [item.name, item.ref, item.model].filter(Boolean).join(' · ');
    return sample?.blocks[b.id]?.name || b.title || nice(b.path[2] || b.path[1])
}

function tiles() {
    const picked = focus >= 0 ? [groups[focus]] : groups;
    const cols = picked.length === 1 ? 1 : picked.length > 8 ? 3 : 2;
    const full = focus >= 0,
        total = board.blocks.length;
    $('square').className = (full ? 'focus ' : '') + (picked.length > 8 || mode > 1 && total > 18 ? 'dense' : '');
    let html = '<div id="title" class="' + (mode === 0 ? 'hero' : '') + '">' + button('root', sample?.title || board.title) + '<small>' + total + ' blocks</small>' + trail(pattern) + '<small>' + refcount(board.blocks) + ' parts</small></div>';
    if (mode !== 0) {
        html += '<div class="grid" style="--cols:' + cols + '">';
        if (!total) html += '<div class="module big"' + style('unresolved') + '>' + esc(L.boards[key][1] === 'non-electrical' ? 'Non-electrical board' : 'No verified circuit partition') + '</div>';
        for (const g of picked) {
            const index = groups.indexOf(g),
                open = opened.has(index),
                n = g.ids.length;
            const role = g.path;
            html += '<div class="module ' + (open ? '' : 'closed ') + (picked.length % cols === 1 && index === 0 || full ? 'big' : '') + '"' + style(g.role) + '>';
            if (!open) html += '<div class="symbol">' + glyph(g.role) + button('g' + index, '+', 'aria-label="Expand ' + esc(g.name) + '"') + '</div>';
            html += '<div class="row">' + button('g' + index, g.name) + (open ? button('g' + index, '−', 'aria-label="Collapse ' + esc(g.name) + '"') : '') + '</div>';
            if (!open) html += '<div>' + esc(g.detail) + '</div>';
            html += trail(role);
            if (open) {
                html += '<div class="blocks" style="--cols:' + (full ? (n <= 3 ? 1 : n > 12 ? 3 : 2) : n === 1 ? 1 : 2) + '">';
                for (const id of g.ids) {
                    const b = blocks[id],
                        inside = expanded.has(id);
                    html += '<div class="block ' + (chosen === id ? 'active' : '') + '"><div class="row">' + button(id, title(b)) + '<b>' + esc(id) + '</b></div>' + trail(b.path);
                    if (inside) {
                        html += '<div class="parts" style="--cols:' + Math.max(1, Math.min(b.items.length, full ? (n > 3 ? 2 : 4) : 2)) + '">';
                        for (const [j, p] of b.items.entries()) {
                            html += '<div class="part">' + button(id + ':' + j, p.ref);
                            if (full || b.items.length === 1 && n < 3) html += p.match ? partPath(p.match) : '<small>' + esc(p.value || 'No value') + ' · ' + (p.candidate ? 'candidate' : 'unmatched') + '</small>';
                            html += '</div>';
                        }
                        html += '</div>';
                    } else html += '<small>' + b.items.length + (b.items.length === 1 ? ' part' : ' parts') + '</small>';
                    html += '</div>';
                }
                html += '</div>';
            }
            html += '</div>';
        }
        html += '</div>';
    }
    $('square').innerHTML = html;
    $('tools').innerHTML = (full ? button('back', '← Board') : '') + ['Pattern', 'Modules', 'Blocks', 'Components'].map((s, i) => button('l' + i, s, i === mode && !full ? 'class="on"' : '')).join('');
}

function inspect(id = '', ref = -1) {
    let s = '<small>' + esc(key) + ' · ' + esc(L.boards[key][1]) + '</small><h2>' + link(L.repo + '/tree/main/parts/' + board.id, board.title) + '</h2>' + trail(pattern);
    const g = groups[focus >= 0 ? focus : groupFor(id)];
    s += '<p>' + link(L.repo + '/tree/main/parts/' + circuit.pattern_example, circuit.pattern_example) + '</p>';
    if (id && blocks[id]) {
        const b = blocks[id];
        s += '<h3>' + esc(id + ' · ' + title(b)) + '</h3>' + trail(b.path) + '<p>' + esc(b.description) + '</p>';
        s += link(pageUrl(key, id), 'Link to this block') + ' · ' + link(host(id), 'PCB and schematic ↗');
        s += '<p>' + esc(b.layout) + '</p>';
        for (const c of circuit.connectors[id] || []) {
            s += '<p>' + esc(c.ref + ' · ' + c.footprint) + '<br>' + trail(c.path) + '</p>';
        }
        for (const cap of circuit.support[id] || []) {
            const basis = cap.basis === 'inferred' ? ' · inferred, ' + cap.distance_mm + ' mm' : '';
            const text = cap.role + ' · ' + cap.reference + ' ' + cap.value + ' · ' + cap.rail + ' to ' + cap.return_net + basis;
            s += '<p>' + (cap.source_block === id ? esc(text) : button('b' + cap.source_block, text)) + '</p>';
        }
        if (focus < 0) s += button('z' + groupFor(id), 'Enlarge ' + g.name + ' ↗');
        for (const [i, p] of b.items.entries()) {
            s += '<details ' + (ref === i ? 'open' : '') + '><summary><b>' + esc(p.ref) + '</b> ' + esc(p.value) + '</summary>';
            s += p.match ? partPath(p.match) : p.candidate ? 'Candidate · ' + link('https://oom.lt/' + p.candidate, p.candidate) : 'No confirmed OOMP ID';
            s += '<small>' + esc(p.warning) + '</small><p>' + p.pins.map(v => esc(v.slice(0, 3).filter(Boolean).join(' '))).join(' · ') + '</p></details>';
        }
        const others = (L.designs[b.path.join('/')] || []).filter(([k, v]) => k !== key || v !== id);
        if (others.length) s += '<h3>Same design</h3>' + others.map(([k, v]) => '<div>' + link(pageUrl(k, v), L.boards[k][0] + ' · ' + v) + '</div>').join('');
    } else {
        if (g) s += '<p>' + button('z' + groups.indexOf(g), 'Enlarge ' + g.name + ' ↗') + '</p>';
        s += '<p>' + esc(sample?.claim || board.note) + '</p>';
        if (sample) {
            s += '<small>Rule checks · ' + link(nav(circuit.pattern), 'Board pattern') + '</small>';
            for (const rule of sample.matches) {
                s += '<details ' + (rule.qualifies ? 'open' : '') + '><summary>' + esc(rule.name) + (rule.qualifies ? ' · qualifies' : ' · incomplete') + '</summary>';
                for (const [name, ids] of Object.entries(rule.checks)) s += '<div class="row">' + esc(nice(name)) + '<span>' + (ids.length ? ids.map(v => button('b' + v, v)).join('') : 'Unverified') + '</span></div>';
                s += '</details>';
            }
        }
        s += '<p>' + link(host(sample?.target), 'Open PCB and schematic ↗') + '</p>';
        s += '<p>' + esc(board.question) + '</p>';
        if (board.issues.length) s += '<details><summary>Evidence notes</summary>' + board.issues.map(i => '<p>' + esc(i) + '</p>').join('') + '</details>';
    }
    $('detail').innerHTML = s;
}

function select(id) {
    if (id === 'root') {
        level(mode === 0 ? 1 : 0);
        return
    }
    if (id === 'back') {
        level(1);
        return
    }
    if (id[0] === 'l') {
        level(Number(id.slice(1)));
        return
    }
    if (id[0] === 'z') {
        focus = Number(id.slice(1));
        mode = 3;
        opened.add(focus);
        groups[focus].ids.forEach(v => expanded.add(v));
        if (groupFor(chosen) !== focus) chosen = groups[focus].ids[0];
    } else if (id[0] === 'g') {
        const i = Number(id.slice(1));
        if (focus >= 0) {
            level(1);
            return
        }
        if (opened.has(i)) {
            opened.delete(i);
            groups[i].ids.forEach(v => expanded.delete(v));
            chosen = ''
        } else {
            opened.add(i);
            chosen = groups[i].ids[0]
        }
        mode = -1;
    } else {
        if (id.includes(':')) {
            const [v, j] = id.split(':');
            chosen = v;
            inspect(v, Number(j));
            if (innerWidth <= 850) $('detail').scrollIntoView();
            return
        }
        const direct = id[0] === 'b';
        chosen = direct ? id.slice(1) : id;
        const i = groupFor(chosen);
        if (i < 0) return;
        if (direct) {
            focus = i;
            mode = 3;
            groups[i].ids.forEach(v => expanded.add(v))
        } else {
            mode = -1;
            if (expanded.has(chosen)) expanded.delete(chosen);
            else expanded.add(chosen)
        }
        opened.add(i);
    }
    tiles();
    inspect(chosen);
}

function level(n) {
    mode = n;
    chosen = '';
    focus = -1;
    opened = new Set(n >= 2 ? groups.map((_, i) => i) : []);
    expanded = new Set(n === 3 ? Object.keys(blocks) : []);
    tiles();
    inspect();
}

function partList() {
    if (!location.hash.startsWith('#parts-')) return;
    const input = location.hash.slice(7);
    const paths = Object.values(L.parts).filter(p => p.some((_, i) => p.slice(0, i + 1).join('_') === input));
    $('related').innerHTML = '<h2>' + esc(nice(input)) + '</h2><small>Matched parts in the catalogue</small>' + paths.map(p => trail(p, true)).join('');
    $('related').scrollIntoView();
}

function start() {
    board = pages[key];
    sample = L.samples[key];
    blocks = Object.fromEntries(board.blocks.map(b => [b.id, b]));
    pattern = circuit.pattern;
    groups = circuit.groups;
    document.title = board.title + ' · OOMP';
    $('message').hidden = true;
    $('workspace').hidden = false;
    $('all').innerHTML = board.blocks.length ? '<h2>All functional blocks</h2>' + board.blocks.map(b =>
        '<div class="entry"' + style(groups[groupFor(b.id)].role) + '>' + button('b' + b.id, b.id + ' · ' + title(b)) + trail(b.path) + link(host(b.id), 'PCB ↗') + '</div>').join('') : '';
    const block = query.get('block');
    if (block && blocks[block]) select('b' + block);
    else level(1);
    partList();
}
document.addEventListener('click', e => {
    const b = e.target.closest('[data-pick]');
    if (b) {
        const fromList = b.closest('#all');
        select(b.dataset.pick);
        if (fromList || b.dataset.pick.startsWith('z') || b.dataset.pick.startsWith('b')) $('workspace').scrollIntoView()
    }
    const a = e.target.closest('a');
    if (a && a.hash && a.hash === location.hash && a.hash.startsWith('#parts-')) partList();
});
window.addEventListener('hashchange', partList);
$('search').addEventListener('input', e => {
    const q = e.target.value.toLowerCase().trim().replace(/[\s/]+/g, '_').replace(/e[_-]?(?:ink|paper)$/, 'e_paper'),
        r = $('results');
    r.hidden = !q;
    if (!q) return;
    const items = Object.entries(L.boards).filter(([k, [title, , path]]) => (k + '_' + title + '_' + path.join('_') + '_' + (L.circuits[k].source_pattern || []).join('_')).toLowerCase().replaceAll(' ', '_').includes(q));
    const designs = Object.entries(L.designs).filter(([path]) => (path + '/' + L.examples[path]).replaceAll('/', '_').toLowerCase().includes(q));
    r.innerHTML = '<strong>' + items.length + ' boards · ' + designs.length + ' designs</strong>' + items.slice(0, 40).map(([k, [t]]) => link(pageUrl(k), t + ' · ' + k)).join('') +
        designs.slice(0, 60).map(([p, refs]) => link(pageUrl(...refs[0]), L.examples[p])).join('');
});
if (Object.hasOwn(L.boards, key)) {
    const script = document.createElement('script');
    script.src = '../catalogue/' + key + '.js';
    script.onload = start;
    script.onerror = () => $('message').textContent = 'Board data unavailable. Choose another example or retry.';
    document.body.append(script);
} else $('message').textContent = 'Unknown board ID. Choose an example or search the catalogue.';
