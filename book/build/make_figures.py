#!/usr/bin/env python3
"""Generate the figures for The PQC Survival Guide.

Every figure is drawn from a named input in this file. The layout rule is
checked: no two text blocks may overlap and nothing may leave the frame. A
figure that fails the check is not saved.

Usage:  python3 build/make_figures.py
"""
import json
import pathlib
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIGDIR = ROOT / 'figures'
FIGDIR.mkdir(parents=True, exist_ok=True)

INK = '#0B0E14'
PANEL = '#161B25'
EDGE = '#2A3340'
ACCENT = '#6FD3E7'
ACCENT_DIM = '#3F7F8E'
TXT = '#E8ECF2'
DIM = '#93A0B0'
AMBER = '#E8A94E'
GREEN = '#7ED9A6'
NL = chr(10)


def T(ax, x, y, s, size=7.0, colour=DIM, ha='left', va='center', weight='normal'):
    t = ax.text(x, y, s, color=colour, fontsize=size, ha=ha, va=va, family='DejaVu Sans', weight=weight)
    fig = ax.figure
    fig.canvas.draw()
    bb = t.get_window_extent(fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    p0 = inv.transform((bb.x0, bb.y0))
    p1 = inv.transform((bb.x1, bb.y1))
    return [p0[0], p0[1], p1[0], p1[1]]


def B(ax, x, y, w, h, colour=ACCENT, fill=PANEL, lw=0.8):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor=colour, lw=lw))


def R(ax, x0, y0, x1, y1, colour=EDGE, lw=0.7):
    ax.plot([x0, x1], [y0, y1], color=colour, lw=lw)


def new_fig(title, subtitle):
    fig = plt.figure(figsize=(6.0, 3.4), dpi=200)
    fig.patch.set_facecolor(INK)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 56)
    ax.set_facecolor(INK)
    ax.axis('off')
    ax.text(4, 52.5, title, color=TXT, fontsize=11.5, fontweight='bold', family='DejaVu Sans', va='top')
    ax.text(4, 48.2, subtitle, color=DIM, fontsize=7.6, family='DejaVu Sans', va='top')
    ax.plot([4, 96], [45.6, 45.6], color=ACCENT, lw=1.1)
    return fig, ax


def save(fig, name, boxes):
    problems = []
    for i in range(len(boxes)):
        b0 = boxes[i]
        if b0[0] < -0.5 or b0[2] > 100.5 or b0[1] < -0.5 or b0[3] > 100.5:
            problems.append(name + ': a text block is outside the frame')
        for j in range(i + 1, len(boxes)):
            b1 = boxes[j]
            ox = min(b0[2], b1[2]) - max(b0[0], b1[0])
            oy = min(b0[3], b1[3]) - max(b0[1], b1[1])
            if ox > 0 and oy > 0:
                problems.append(name + ': overlap ' + str([round(v,1) for v in b0]) + ' and ' + str([round(v,1) for v in b1]))
    if problems:
        for p in sorted(set(problems)):
            print('LAYOUT FAIL: ' + p)
        plt.close(fig)
        return False
    fig.savefig(FIGDIR / (name + '.pdf'), facecolor=INK)
    plt.close(fig)
    print('wrote figures/' + name + '.pdf')
    return True


def fig_timeline():
    fig, ax = new_fig('The week the urgency arrived', '30 November to 3 December 2026, and the three government positions')
    boxes = []
    days = [
        ('30 Nov 2026', 'Anthropic releases four lattice papers, formalised with Lean 4 proofs', ACCENT),
        ('1 Dec 2026', 'Independent analysis of the practical limits of the new algorithm', ACCENT_DIM),
        ('2 Dec 2026', 'NSA: a significant threat; accelerate the transition immediately', AMBER),
        ('2 Dec 2026', 'ONCD, NSA and CISA: no immediate and widespread threat', AMBER),
        ('2 Dec 2026', 'Eight companies ask the world to migrate as soon as possible', ACCENT),
        ('3 Dec 2026', 'UK NCSC: no practical threat; upgrade by 2031', ACCENT_DIM),
    ]
    y = 40.0
    R(ax, 10.0, 6.0, 10.0, 41.0, ACCENT_DIM, 0.9)
    for i in range(len(days)):
        date, text, colour = days[i]
        ax.plot([8.8, 11.2], [y, y], color=colour, lw=1.4)
        boxes.append(T(ax, 14, y, date, 7.0, colour, 'left', 'center', 'bold'))
        boxes.append(T(ax, 34, y, text, 6.8, TXT))
        y -= 5.6
    boxes.append(T(ax, 4, 8.0, 'Three governments, three positions, forty-eight hours. The position all three share is the', 7.0, DIM))
    boxes.append(T(ax, 4, 4.6, 'one to plan against: the migration takes years, the deadlines are published, and it starts now.', 7.0, DIM))
    return save(fig, 'fig_timeline', boxes)


def fig_three_layers():
    fig, ax = new_fig('Three layers, three different difficulties', 'The edge is not the hard part, and the application layer is')
    boxes = []
    layers = [
        ('Network and edge', 'Largely done', 'TLS terminators, VPNs, IPsec, load balancers, CDNs, firewalls', 'The origin behind the edge typically does not', GREEN, 29.0),
        ('Systems and platform', 'Mixed', 'Control planes, service mesh, CI/CD, signing, key management, databases', 'Orchestrators with embedded assumptions; issuance pipelines', AMBER, 17.0),
        ('Application and code', 'Largely untouched', 'Your libraries, hand-rolled cryptography, tokens, data at rest', 'Hardcoded algorithm identifiers; no agility', AMBER, 5.0),
    ]
    for i in range(len(layers)):
        name, state, contents, hard, colour, y = layers[i]
        B(ax, 4, y, 28, 8.0, colour)
        boxes.append(T(ax, 5.5, y + 5.6, name, 8.0, TXT, 'left', 'center', 'bold'))
        boxes.append(T(ax, 5.5, y + 2.6, state, 6.6, colour))
        boxes.append(T(ax, 34, y + 5.4, contents, 6.6, TXT))
        boxes.append(T(ax, 34, y + 2.4, 'Hardest part: ' + hard, 6.2, DIM))
        R(ax, 4, y - 1.6, 96, y - 1.6, EDGE, 0.5)
    boxes.append(T(ax, 4, 1.2, 'The edge is already post-quantum. The application layer is the part no vendor can fix for you.', 6.6, DIM))
    return save(fig, 'fig_three_layers', boxes)


def fig_mosca():
    fig, ax = new_fig('The arithmetic that sets your deadline', 'One term you know, one you control, one nobody knows')
    boxes = []
    terms = [
        ('x', 'Years your data must stay secret', 'You know this. Write it down this quarter.', ACCENT),
        ('y', 'Years the migration takes', 'You control this. Cut it by sequencing.', ACCENT),
        ('z', 'Years until a capable quantum computer', 'Nobody knows. You do not need to.', DIM),
    ]
    y = 38.0
    for i in range(len(terms)):
        letter, name, note, colour = terms[i]
        B(ax, 4, y - 6.4, 92, 7.8, colour, PANEL, 0.7)
        boxes.append(T(ax, 7, y - 2.2, letter, 15.0, colour, 'left', 'center', 'bold'))
        boxes.append(T(ax, 15, y - 1.6, name, 7.2, TXT, 'left', 'center', 'bold'))
        boxes.append(T(ax, 15, y - 4.6, note, 6.2, DIM))
        y -= 8.0
    boxes.append(T(ax, 4, 12.0, 'x  +  y   >   z', 15.0, TXT, 'left', 'center', 'bold'))
    boxes.append(T(ax, 4, 6.0, 'If the sum is larger than z, some of today traffic may be readable in the future.', 7.0, DIM))
    boxes.append(T(ax, 4, 2.8, 'The deadline is set by x, not by z. Because z is unknown, plan against the worst case.', 7.0, DIM))
    return save(fig, 'fig_mosca', boxes)


def fig_deadlines():
    fig, ax = new_fig('The published deadlines, in one place', 'Nobody disputes a date, which is why the date is what you cite')
    boxes = []
    items = [
        ('2025', '31 Mar 2025', 'PCI DSS v4.0.1 requirements 12.3.3 and 4.2.1.1 apply', 'Binding, contractual', AMBER),
        ('2026', '15 Mar 2026', 'Public certificate lifetimes fall to 200 days', 'Binding on public CAs', ACCENT),
        ('2026', '31 Dec 2026', 'EU Member States publish their national roadmaps', 'Guidance', ACCENT_DIM),
        ('2027', '19 Mar 2027', 'CISA publishes the CBOM minimum elements', 'Binding on US agencies', AMBER),
        ('2027', '15 Mar 2027', 'Public certificate lifetimes fall to 100 days', 'Binding on public CAs', ACCENT),
        ('2027', '31 Dec 2027', 'The NIST post-quantum migration pilot completes', 'The first real cost data', ACCENT_DIM),
        ('2029', '15 Mar 2029', 'Public certificate lifetimes fall to 47 days', 'Binding on public CAs', ACCENT),
        ('2030', '21 Dec 2030', 'EU high-risk use cases migrated', 'Guidance', ACCENT),
        ('2030', '31 Dec 2030', 'NIST IR 8547 deprecation, and the CNSA 2.0 phase-out', 'Binding', AMBER),
        ('2031', '31 Dec 2031', 'CNSA 2.0 mandated for use', 'Binding', AMBER),
        ('2035', '2035', 'NIST IR 8547 disallowance', 'Binding', AMBER),
    ]
    items.sort(key=lambda it: (it[0], it[1]))
    y = 39.5
    for i in range(len(items)):
        key, date, text, kind, colour = items[i]
        boxes.append(T(ax, 4, y, date, 6.8, TXT, 'left', 'center', 'bold'))
        boxes.append(T(ax, 22, y, text, 6.4, TXT))
        boxes.append(T(ax, 72, y, kind, 6.0, colour))
        R(ax, 4, y - 2.1, 96, y - 2.1, EDGE, 0.4)
        y -= 3.5
    return save(fig, 'fig_deadlines', boxes)


def fig_handshake():
    fig, ax = new_fig('The handshake grows, and the window does not', 'Hybrid key exchange is a nuisance; post-quantum signatures are the wall')
    boxes = []
    groups = [('X25519', 1500, GREEN), ('X25519 plus ML-KEM-768', 3000, GREEN), ('X25519, ML-KEM-768, five signatures', 17500, AMBER)]
    base_y = 9.0
    max_h = 25.0
    limit = 14500.0
    for i in range(len(groups)):
        g, s, c = groups[i]
        x = 5.0 + i * 23.0
        h = max_h * (s / 17500.0)
        B(ax, x, base_y, 15.0, h, c, PANEL, 1.0)
        boxes.append(T(ax, x + 7.5, base_y + h + 2.0, str(s) + ' B', 7.4, c, 'center', 'center', 'bold'))
        boxes.append(T(ax, x + 7.5, base_y + h + 5.2, g, 5.8, DIM, 'center'))
    yl = base_y + max_h * (limit / 17500.0)
    R(ax, 4, yl, 96, yl, ACCENT, 1.0)
    boxes.append(T(ax, 95, yl + 1.9, 'TCP initial congestion window, 14.5 KB', 6.2, ACCENT, 'right'))
    boxes.append(T(ax, 4, 3.0, 'A web handshake carries five certificates and two key shares. With ML-DSA it does not fit in the first flight.', 6.4, DIM))
    return save(fig, 'fig_handshake', boxes)


def fig_certsizes():
    fig, ax = new_fig('Signature and key sizes in bytes', 'Key agreement is nearly free. Signatures are not.')
    boxes = []
    rows = [('ECDSA P-256', 65, 32, 64), ('ML-DSA-44', 1312, 2560, 2420), ('ML-DSA-65', 1952, 4032, 3309), ('ML-DSA-87', 2592, 4896, 4627)]
    x0 = 18.0
    for i in range(len(rows)):
        name, pk, sk, sig = rows[i]
        y = 31.0 - i * 8.0
        boxes.append(T(ax, 4, y, name, 7.2, TXT, 'left', 'center', 'bold'))
        bw = 34.0 * (sig / 4627.0)
        colour = GREEN if name.startswith('ECDSA') else AMBER
        B(ax, x0, y - 1.6, bw, 3.2, colour, PANEL, 0.9)
        boxes.append(T(ax, x0 + bw + 1.4, y, str(sig) + ' B signature', 6.2, colour))
        boxes.append(T(ax, 60, y + 1.5, 'public key ' + str(pk) + ' B', 5.9, DIM))
        boxes.append(T(ax, 60, y - 1.5, 'secret key ' + str(sk) + ' B', 5.9, DIM))
        boxes.append(T(ax, 94, y, str(int(round(sig / 64.0))) + 'x', 7.2, colour, 'right', 'center', 'bold'))
    boxes.append(T(ax, 94, 37.0, 'vs ECDSA', 5.6, DIM, 'right'))
    boxes.append(T(ax, 4, 3.0, 'The largest standard ML-DSA signature is 4627 bytes, against 64 bytes for ECDSA P-256.', 6.4, DIM))
    return save(fig, 'fig_certsizes', boxes)


def fig_provider_matrix():
    fig, ax = new_fig('Provider readiness, compared', 'The edge is on by default everywhere; the load balancer is opt-in everywhere')
    boxes = []
    cols = [('AWS', 26), ('Azure', 44), ('Google Cloud', 63), ('Oracle', 82)]
    for i in range(len(cols)):
        name, x = cols[i]
        boxes.append(T(ax, x, 38.5, name, 7.2, TXT, 'center', 'center', 'bold'))
    rows = [('Edge and CDN', ['On by default', 'On by default', 'On by default', 'On by default']), ('Load balancer', ['Opt-in', 'Opt-in', 'Frontend only', 'Not stated']), ('Managed keys', ['ML-DSA GA', '2026 to 27', 'ML-KEM, ML-DSA, SLH-DSA', 'KMS, Vault, KV']), ('Private CA', ['ML-DSA 2025', 'AD CS 2026', 'Planned 2027', 'Own hierarchy']), ('Hardware tier', ['CloudHSM preview', 'HSM not native', 'Confidential VMs', 'FIPS 140-2 HSM'])]
    y = 33.0
    for i in range(len(rows)):
        label, vals = rows[i]
        boxes.append(T(ax, 4, y, label, 6.4, TXT, 'left', 'center', 'bold'))
        for j in range(len(cols)):
            v = vals[j]
            x = cols[j][1]
            if v.startswith('On by default'):
                colour = GREEN
            elif 'Opt-in' in v or 'not native' in v or 'preview' in v:
                colour = AMBER
            else:
                colour = DIM
            boxes.append(T(ax, x, y, v, 5.4, colour, 'center'))
        R(ax, 4, y - 3.6, 96, y - 3.6, EDGE, 0.4)
        y -= 7.0
    boxes.append(T(ax, 4, 1.2, 'Status as published by each provider during 2026. Vendor-reported, and dated.', 6.4, DIM))
    return save(fig, 'fig_provider_matrix', boxes)


def fig_origin_gap():
    fig, ax = new_fig('The origin gap', 'The edge is done; about one origin in eight is not')
    boxes = []
    values = [('Edge, client to CDN', 100, GREEN), ('Origin servers', 12.8, AMBER)]
    x0 = 30.0
    for i in range(len(values)):
        label, val, colour = values[i]
        y = 26.0 - i * 12.0
        boxes.append(T(ax, 4, y + 1.0, label, 7.2, TXT, 'left', 'center', 'bold'))
        B(ax, x0, y - 2.4, 58.0, 4.8, EDGE, PANEL, 0.8)
        B(ax, x0, y - 2.4, 58.0 * val / 100.0, 4.8, colour, PANEL, 1.2)
        boxes.append(T(ax, x0 + 58.0 * val / 100.0 + 1.8, y, str(val) + '%', 7.8, colour, 'left', 'center', 'bold'))
    boxes.append(T(ax, 4, 8.4, 'Measured by Cloudflare over the traffic it terminates, 2026.', 6.4, DIM))
    boxes.append(T(ax, 4, 4.6, 'A measurement of Cloudflare-visible origins, not of the internet. It shows the shape of the', 6.4, DIM))
    boxes.append(T(ax, 4, 1.8, 'problem, and the mechanism for measuring your own estate the same way.', 6.4, DIM))
    return save(fig, 'fig_origin_gap', boxes)


def fig_edge_two_hops():
    fig, ax = new_fig('The two hops behind a content delivery network', 'The first hop is done by default; the second is the one that holds the data')
    boxes = []
    rows = [
        ('Hop 1', 'Browser to edge', 'Hybrid post-quantum key exchange, by default, on every property',
         'Nothing to turn on. The client offers the group and the edge accepts it.', GREEN),
        ('Hop 2', 'Edge to origin', 'Hybrid only where the origin server supports it',
         'Measured at 12.8 per cent of origins. This is where the data actually lives.', AMBER),
    ]
    y = 30.0
    for i in range(len(rows)):
        tag, a, b, c, colour = rows[i]
        B(ax, 4, y - 6.0, 22, 7.4, colour, PANEL, 0.9)
        boxes.append(T(ax, 15, y - 1.0, tag, 9.0, colour, 'center', 'center', 'bold'))
        boxes.append(T(ax, 29, y - 1.0, a, 7.6, TXT, 'left', 'center', 'bold'))
        boxes.append(T(ax, 29, y - 3.4, b, 6.6, TXT))
        boxes.append(T(ax, 29, y - 5.4, c, 6.4, DIM))
        R(ax, 4, y - 7.4, 96, y - 7.4, EDGE, 0.5)
        y -= 10.0
    boxes.append(T(ax, 4, 10.6, 'About 70 per cent of the traffic Cloudflare sees is browser-generated, so the first hop is where', 6.6, DIM))
    boxes.append(T(ax, 4, 7.4, 'the hybrid share is actually won. The second hop is where the remaining work is.', 6.6, DIM))
    boxes.append(T(ax, 4, 4.2, 'Measured by Cloudflare over the traffic it terminates, 2026. The origin figure is a measurement', 6.4, DIM))
    boxes.append(T(ax, 4, 1.6, 'of Cloudflare-visible origins, not of the internet.', 6.4, DIM))
    return save(fig, 'fig_edge_two_hops', boxes)


def main():
    fns = [fig_timeline, fig_three_layers, fig_mosca, fig_deadlines, fig_handshake, fig_certsizes, fig_provider_matrix, fig_origin_gap, fig_edge_two_hops]
    results = []
    for fn in fns:
        results.append(fn())
    report = {'figures': len(results), 'all_passed': all(results)}
    (FIGDIR / 'layout_report.json').write_text(json.dumps(report, indent=2) + NL)
    if not all(results):
        print('FIGURE LAYOUT GATE FAILED')
        return 1
    print('all figures written and layout-checked')
    return 0


if __name__ == '__main__':
    sys.exit(main())