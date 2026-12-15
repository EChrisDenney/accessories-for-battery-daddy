// Battery Daddy coin-cell sleeve: generic, v2.17
// v2.17: added CR2477 (D). No geometry changes to the existing sleeves.
// v2.16: added SR721 / 362 (AA) and CR1220 (C, and D). No geometry changes to the existing sleeves.
// v2.15: added CR1616 (D, and C) and SR927 / 395 / 399 (AA). No geometry changes to the existing sleeves.
// v2.14: Customizer cleanup (MakerWorld's Customize button reads these): cell, slot and part are dropdowns, and the
//        internal dimensions and fit-test settings are hidden. No geometry changes.
// v2.13: added CR1632 (D, and C), CR2430 (D), LR1130 and SR920 (AA). LR1130 is LR44-sized (11.6 mm), so any
//        11.6 mm cell in the AA slot now uses the LR44's proven layout (e = 0.5, walls to 72 deg); the LR44 itself
//        is unchanged. No geometry changes to the existing sleeves.
// v2.12: AAA and C slots (slot_override), sized from standard cells and not fit-tested yet; part="fit_tube" makes
//        bare test tubes (tube_od_delta, fit_notches). A size guard refuses cells too big for the slot.
//        AA and D sleeves unchanged. Fit tests: C OD 25.2 perfect (round 1); AAA 10.53 very good (round 1),
//        10.73 perfect and 10.93 too large (round 2). New sleeves: LR621 and SR626 in AAA; CR1620, CR2016,
//        CR2025 and CR2032 in C.
// v2.11: added LR41 and SR626 (AA slot). No geometry changes to the existing sleeves.
// v2.10: added CR2016 (D slot). No geometry changes to the existing sleeves.
// v2.9: added CR2450 (D slot, 8 cells). No geometry changes to the existing sleeves.
// v2.8: D tube OD 33.568 -> 32.968 (fit test: 32.97 cup fits every D slot). D tube ID, cartridge, head and snap
//       moved in by 0.30 mm radius together, so the 0.905 wall and the 0.229 mm friction gap are unchanged. AA unchanged.
// v2.7: added CR2032 and CR2025 (D slot). No geometry changes to the existing sleeves.
// v2.6: v2.5's 0.60 mm AA tube wall printed as ~0.80 (slicer widened it), so OD came out 14.4. Wall restored to
//       0.708 (prints true, per v2.4) and the tube ID + whole AA cartridge (body, head, snap) moved in by 0.1075 mm
//       radius, keeping the tuned 0.2145 mm friction gap. AA tube OD model 14.23 -> prints ~14.20. LR44 side walls
//       end at 72 deg (tips kept >= ~0.42 mm). D sleeve unchanged.
// v2.5: AA tube OD 14.444 -> 14.23 mm (v2.4 printed at 14.41 and was tight in some slots; target ~14.20 as printed).
//       Tube ID unchanged, so cartridge friction is unchanged. AA tube wall 0.71 -> 0.60 mm.
// v2.4: tube sizes baked in from Chris's tuned print (tube scaled XY 101% AA / 100.5% D gave the right friction):
//       tube ID = that printed ID; tube OD = printed OD - 0.1 mm (AA) / - 0.2 mm (D) for loose fit in any slot.
//       Cartridge, head, snap and pockets unchanged. Total height = battery height (AA 50.3, D 61.3) so the
//       cartridge can't slide out when the case is turned over; spare height goes into the solid top section.
//       Print everything at 100%.
// v2.3: bottom disc back to full cartridge diameter (kept 1.8 mm thickness and 0.5 mm lead-in chamfer).
// v2.2: bottom disc 1.2 -> 1.8 mm thick, 0.2 mm smaller radius than the cartridge, 0.5 mm lead-in chamfer;
//       AA tube floor 0.8 -> 0.6 mm to pay for the height.
// v2.1: LR621/LR754/CR1620 side walls cut back to the cell's widest point (cells were sitting in a deep slot).
// One model for any coin/button cell in a Battery Daddy AA or D slot.
// Design = proven LR44 v1.3: pocketed cartridge in a closed-bottom tube, 1.2 mm shelves trimmed at the
// front, solid back spine, snap-on cap (bead into a groove on the cartridge head), stacked blue label.
// Units: mm. Axis = Z. Front (cell exit side) = +Y, back = -Y.
//
// Copyright (c) 2026 Chris Denney. Licensed under CC BY-SA 4.0 (see LICENSE).

/* ---------- selection (OpenSCAD Customizer; override with -D) ---------- */
/* [Sleeve] */
// Battery
cell = "LR44"; // [LR41, LR44, LR621, LR754, LR1130, SR626, SR721, SR920, SR927, CR1220, CR1616, CR1620, CR1632, CR2016, CR2025, CR2032, CR2430, CR2450, CR2477]
// Battery Daddy slot. AAA fits LR621 and SR626; C fits CR1220, CR1616, CR1620, CR1632, CR2016, CR2025 and CR2032.
slot_override = ""; // [:The cell's usual slot (AA or D), AAA:AAA, C:C]
// Part to render (print the tube, cartridge and both cap parts; the cap label is the second color)
part = "core"; // [core:Cartridge, tube:Tube, cap_body:Cap body, cap_text:Cap label, assembly:Assembly preview]
// Number of cells (0 = as many as fit under the lid; a smaller number leaves room to spare)
n_override = 0; // [0:1:20]

/* [Hidden] */
print_orient = true;    // parts are laid out in print orientation
tube_od_delta = 0;      // fit-test tubes only (part = "fit_tube"): added to the tube OD (the wall stays the same)
fit_notches = 0;        // fit-test tubes only: notches in the top rim, to tell the sizes apart

/* ---------- presets: [name, dia max, thick max, slot, line1, line2, label letter height] ---------- */
presets = [
    ["LR44",   11.6, 5.40, "AA", "LR", "44",   5.0],
    ["LR621",   6.8, 2.15, "AA", "LR", "621",  3.9],
    ["LR754",   7.9, 5.40, "AA", "LR", "754",  4.1],
    ["CR1620", 16.0, 2.00, "D",  "CR", "1620", 7.2],
    ["CR2032", 20.0, 3.20, "D",  "CR", "2032", 7.2],
    ["CR2025", 20.0, 2.50, "D",  "CR", "2025", 7.2],
    ["CR2450", 24.5, 5.00, "D",  "CR", "2450", 7.2],
    ["CR2016", 20.0, 1.60, "D",  "CR", "2016", 7.2],
    ["LR41",    7.9, 3.60, "AA", "LR", "41",   5.0],
    ["SR626",   6.8, 2.60, "AA", "SR", "626",  3.9],
    ["CR1632", 16.0, 3.20, "D",  "CR", "1632", 7.2],
    ["CR2430", 24.5, 3.00, "D",  "CR", "2430", 7.2],
    ["LR1130", 11.6, 3.10, "AA", "LR", "1130", 3.0],
    ["SR920",   9.5, 2.10, "AA", "SR", "920",  3.9],
    ["CR1616", 16.0, 1.60, "D",  "CR", "1616", 7.2],
    ["SR927",   9.5, 2.75, "AA", "SR", "927",  3.9],
    ["SR721",   7.9, 2.15, "AA", "SR", "721",  3.9],
    ["CR1220", 12.5, 2.00, "D",  "CR", "1220", 7.2],
    ["CR2477", 24.5, 7.70, "D",  "CR", "2477", 7.2]
];
P = presets[search([cell], presets, 1, 0)[0]];
cell_d = P[1]; cell_h = P[2]; base_slot = P[3];
slot = (slot_override == "") ? base_slot : slot_override;
// one value per slot: AA, D, AAA, C
function S(aa, d, aaa, c, s=slot) = (s=="AA") ? aa : (s=="D") ? d : (s=="AAA") ? aaa : c;

/* ---------- Battery Daddy slots ---------- */
// AA and D are tuned on real prints. AAA and C (v2.12) use the AA / D wall and friction gap; their ODs come from
// fit-test tubes: C 25.2 and AAA 10.73 were perfect (AAA 10.93 too large).
slot_d     = S(14.9, 34.2, 10.9, 26.2);      // nominal slot size; used for the cap only (cap sits above the slot)
target_h   = S(50.3, 61.3, 44.3, 49.8);      // total assembly height = battery height (D 61.5 / AA 50.5 max) - 0.2
// Tube: tuned on real prints (v2.3 tube printed at XY 101% AA / 100.5% D gave the right cartridge friction)
R_in       = S(6.407, 15.579, 4.657, 11.695) + tube_od_delta/2;  // tube ID 12.814 / 31.158 / 9.314 / 23.39
R_out      = S(7.115, 16.484, 5.365, 12.600) + tube_od_delta/2;  // tube OD 14.23 (prints ~14.20) / 32.968 / 10.73 / 25.2 (all fit-tested)
wall       = R_out - R_in;                   // 0.708 / 0.905 / 0.708 / 0.905 (>= 0.7 so the slicer prints it true)
core_r     = S(6.1925, 15.35, 4.4425, 11.466); // cartridge body (gap to tube 0.2145 / 0.229 mm = tuned friction)

// Label: the preset's letter height is for its own slot's cap; other slots scale it with the cap.
lscale = slot_d / S(14.9, 34.2, 10.9, 26.2, base_slot);
label_lines = [P[4], P[5]]; line_h = P[6]*lscale; line_gap = S(1.0, 1.8, 1.0, 1.8, base_slot)*lscale; text_d = 0.6;

/* ---------- pockets ---------- */
pocket_r = cell_d/2 + 0.15;
pocket_h = cell_h + 0.4;
shelf    = 1.2; base_h = 1.8; top_min = 0.8;     // top_h (solid section under the head) is set below
base_r   = core_r;           // bottom disc: full cartridge diameter (v2.3)
base_ch  = 0.5;              // lead-in chamfer on the bottom edge
// LR44 keeps its v1.3 values, and so does any other 11.6 mm cell in AA (LR1130, v2.13); smaller cells sit
// forward so the back spine is thick
lr44_aa  = (cell_d >= 11.5 && slot=="AA");
e        = lr44_aa ? 0.5 : core_r - pocket_r;
rail_max = lr44_aa ? 72 : 180;               // 180 = walls wrap right up to the exit path
shelf_front = lr44_aa ? 2.5 : e + 0.17*cell_d;
flat_y   = -(core_r - 0.15);                 // print flat on the back
floor_h  = S(0.6, 0.8, 0.6, 0.8); floor_gap = 0.2;
spine_back = core_r - (pocket_r - e);
// (the LR44's proven AA design has its own 0.74 mm spine with walls to 72 deg)
assert(part=="fit_tube" || lr44_aa || spine_back >= 1.0,
       str(cell, " doesn't fit the ", slot, " slot: back spine would be ", spine_back, " mm (needs 1.0 or more)"));

/* ---------- snap joint (scaled from the tube) ---------- */
head_r   = core_r + 0.40;  // 6.5925 / 15.75; rests on the tube rim (overlap 0.1855 / 0.171)
head_h   = 3.0; head_ch = 0.5;
groove_z0 = 0.2; groove_z1 = 1.2; groove_r = head_r - 0.25;
cap_r    = slot_d/2;
skirt_ri = head_r + 0.10;
skirt_gap = 0.1;
bead_r   = head_r - 0.15;  // 0.15 mm snap interference
face_t   = 1.2;
slits    = S(4, 6, 4, 6); slit_w = 0.8;

fixed_h = floor_h + floor_gap + base_h + top_min + head_h + face_t;
n_fit   = floor((target_h - fixed_h + shelf) / (pocket_h + shelf));
n       = (n_override > 0) ? n_override : n_fit;
top_h   = target_h - (fixed_h - top_min) - (n*pocket_h + (n-1)*shelf);   // spare height goes here
max_height = target_h;

core_top = base_h + n*pocket_h + (n-1)*shelf + top_h;
tube_h   = floor_h + floor_gap + core_top;
total_h  = tube_h + head_h + face_t;
skirt_h  = head_h - skirt_gap;

$fn = S(120, 180, 120, 180);

/* ---------- cartridge ---------- */
module pocket_cut2d() {
    translate([0,e]) circle(r=pocket_r);
    translate([-pocket_r, e]) square([2*pocket_r, 40]);
    // v2.1: side walls stop at the cell's widest point, so the front half of every cell is exposed (as on the LR44)
    if (!lr44_aa) translate([-50, e]) square([100, 50]);
    if (rail_max < 180) {
        s = 60;
        polygon([[0,0],[ s*sin(rail_max), -s*cos(rail_max)],[ s, s],[-s, s],[-s*sin(rail_max), -s*cos(rail_max)]]);
    }
}
module spine2d() { difference() { circle(r=core_r); pocket_cut2d(); } }
module shelf2d() {
    offset(r=1) offset(delta=-1)
        intersection() { circle(r=core_r); translate([-40,-40]) square([80, 40+shelf_front]); }
}
function pz(i) = base_h + i*(pocket_h+shelf);
ov = 0.01;

module head() {
    rotate_extrude() polygon([
        [0,0], [head_r,0], [head_r,groove_z0],
        [groove_r, groove_z0+0.25], [groove_r, groove_z1-0.25], [head_r, groove_z1],
        [head_r, head_h-head_ch], [head_r-head_ch, head_h], [0, head_h]]);
}
module core() {
    intersection() {
        union() {
            cylinder(r1=base_r-base_ch, r2=base_r, h=base_ch);
            translate([0,0,base_ch]) cylinder(r=base_r, h=base_h-base_ch);
            for (i=[0:n-1]) {
                // small overlaps (ov) keep stacked pieces fused into one solid
                translate([0,0,pz(i)-ov]) linear_extrude(pocket_h+2*ov) spine2d();
                if (i<n-1) translate([0,0,pz(i)+pocket_h-ov]) linear_extrude(shelf+2*ov) shelf2d();
            }
            translate([0,0,core_top-top_h-ov]) cylinder(r=core_r, h=top_h+ov);
            translate([0,0,core_top]) head();
        }
        translate([-50, flat_y, -1]) cube([100, 100, core_top+head_h+2]);
    }
}

/* ---------- tube ---------- */
module tube() {
    difference() {
        cylinder(r=R_out, h=tube_h);
        translate([0,0,floor_h]) cylinder(r=R_in, h=tube_h);
    }
}

// Bare tube for checking the fit in a slot; notches in the top rim tell the sizes apart.
module fit_tube() {
    difference() {
        tube();
        for (k=[0:max(fit_notches,1)-1]) if (fit_notches > 0) rotate(k*30)
            translate([R_in-0.5, -0.75, tube_h-1.5]) cube([wall+1, 1.5, 2]);
    }
}

/* ---------- cap (z = 0 at skirt bottom) ---------- */
module cap_solid() {
    bz = groove_z0 + 0.1 - skirt_gap;
    difference() {
        rotate_extrude() polygon([
            [skirt_ri, 0], [cap_r-0.3, 0], [cap_r, 0.3],
            [cap_r, skirt_h+face_t], [0, skirt_h+face_t], [0, skirt_h],
            [skirt_ri, skirt_h],
            [skirt_ri, bz+0.85], [bead_r, bz+0.60], [bead_r, bz+0.40], [skirt_ri, bz+0.15]]);
        for (k=[0:slits-1]) rotate(45 + k*360/slits)
            translate([skirt_ri-1, -slit_w/2, -1]) cube([cap_r-skirt_ri+2, slit_w, skirt_h+1]);
    }
}
module label_text() {
    nl = len(label_lines);
    translate([0,0,skirt_h+face_t-text_d]) linear_extrude(text_d+0.01)
        for (k=[0:nl-1]) translate([0, ((nl-1)/2 - k)*(line_h+line_gap)])
            resize([0, line_h], auto=true)
                text(label_lines[k], font="DejaVu Sans:style=Bold", halign="center", valign="center");
}
module cap_body() { difference() { cap_solid(); label_text(); } }
module cap_text() { intersection() { cap_solid(); label_text(); } }

/* ---------- assembly / print ---------- */
module assembly() {
    color("white", 0.5) tube();
    color("white") translate([0,0,floor_h+floor_gap]) core();
    translate([0,0,tube_h+skirt_gap]) { color("white") cap_body(); color("royalblue") cap_text(); }
}
module print_core() { translate([0,0,-flat_y]) rotate([90,0,0]) core(); }
module print_cap()  { translate([0,0,skirt_h+face_t]) rotate([180,0,0]) children(); }

echo(str("CELL=", cell, " SLOT=", slot, " TUBE_OD=", 2*R_out, " N=", n, " TOTAL_HEIGHT=", total_h, " LIMIT=", max_height,
         " E=", e, " SPINE_BACK=", spine_back, " CELL_FRONT_GAP=", R_in-(e+cell_d/2)));

if (part=="core")          { if (print_orient) print_core(); else core(); }
else if (part=="tube")     tube();
else if (part=="fit_tube") fit_tube();
else if (part=="cap_body") { if (print_orient) print_cap() cap_body(); else cap_body(); }
else if (part=="cap_text") { if (print_orient) print_cap() cap_text(); else cap_text(); }
else if (part=="assembly") assembly();
