'use strict';

// The base catalogue keeps its original IDs. The Sun index points to those
// records when two sources give proportional summands, even in different notation.
function addSunSeries(atlas, collection) {
  const {families, updates, sources, records} = collection;
  const groups = new Map(atlas.map(f => [f.id, f]));
  const entries = new Map(atlas.flatMap(f => f.items.map(r => [r.id, {f, r}])));
  for (const [id, patch] of Object.entries(updates)) Object.assign(groups.get(id), patch);
  for (const meta of families) {
    if (groups.has(meta.id)) throw new Error('Duplicate family ' + meta.id);
    const f = {...meta, items: []};
    atlas.push(f);
    groups.set(f.id, f);
  }
  const byNumber = new Map(records.map(row => [row.no, row]));
  for (const {family, id, entry, ref, also, dual, ...info} of records) {
    const f = groups.get(family);
    if (entry) {
      if (entries.has(id)) throw new Error('Duplicate series ' + id);
      const r = {id, ...entry, source: info.proof};
      f.items.push(r);
      entries.set(id, {f, r});
    }
    const hit = entries.get(id);
    if (!hit || hit.f !== f || hit.r.sun) throw new Error('Unmatched Sun entry ' + id);
    const code = 'ZW' + String(info.no).padStart(3, '0');
    const sun = {code, ...info, ref, url: sources[ref]};
    if (also) sun.also = {ref: also[0], loc: also[1], url: sources[also[0]]};
    if (dual) {
      const other = byNumber.get(dual);
      sun.dual = other.family + '/' + other.id;
    }
    hit.r.sun = sun;
  }
  return atlas;
}

if (typeof module !== 'undefined') module.exports = addSunSeries;
else addSunSeries(window.ATLAS, window.SUN_SERIES);
