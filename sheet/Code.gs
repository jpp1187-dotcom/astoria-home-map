/**
 * Home map shared list.
 * Paste this whole file into the Google Sheet's Apps Script editor (Extensions > Apps Script),
 * run "setup" once, then deploy it as a web app (Execute as: Me, Who has access: Anyone).
 *
 * What it does
 * - Keeps a "Listings" tab with every listing from the map (refreshed every morning from the map's data).
 * - The Favorite / Archived checkboxes and "Our notes" column are yours. The map reads and writes them,
 *   and you can also edit them right here in the sheet.
 */
const DATA_URL = 'https://jpp1187-dotcom.github.io/astoria-home-map/build/data.json';
const TAB = 'Listings';
const AREAS = {astoria: 'Astoria', mid: 'Midtown East', gp: 'Greenpoint', ues: 'Upper East Side', sun: 'Sunnyside', jh: 'Jackson Heights'};
const COLS = ['Key', 'Area', 'Rent/Buy', 'Address', 'Beds', 'Baths', 'Price', 'Monthly', 'Fit', 'Gym', 'Landlord', 'Subway',
  'Move-in', 'Listing link', 'Listing note', 'On map', 'First seen', 'Last seen', 'Favorite', 'Archived', 'Our notes', 'Updated by', 'Updated'];
const INFO_COLS = 18;   // columns A..R are refreshed from the map
const FAV = 19, ARCH = 20, NOTE = 21, BY = 22, WHEN = 23;

/** Run this once by hand. */
function setup() {
  sheet_();
  sync();
  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('sync').timeBased().everyDays(1).atHour(9).inTimezone('America/New_York').create();
}

function sheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(TAB);
  if (!sh) {
    const first = ss.getSheets()[0];
    if (ss.getSheets().length === 1 && first.getLastRow() === 0) { sh = first; sh.setName(TAB); }
    else sh = ss.insertSheet(TAB);
  }
  if (sh.getLastRow() === 0) {
    sh.appendRow(COLS);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, COLS.length).setFontWeight('bold');
    sh.hideColumns(1);
  }
  return sh;
}

const keyOf_ = it => it.ar + '|' + it.k + '|' + it.a;

/** Pull the latest listings from the map into the sheet. Runs every morning. */
function sync() {
  const lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    const sh = sheet_();
    const data = JSON.parse(UrlFetchApp.fetch(DATA_URL + '?t=' + Date.now()).getContentText());
    const today = Utilities.formatDate(new Date(), 'America/New_York', 'yyyy-MM-dd');
    const n = sh.getLastRow() - 1;
    const rows = n > 0 ? sh.getRange(2, 1, n, INFO_COLS).getValues() : [];
    const at = {};
    rows.forEach((r, i) => at[r[0]] = i);
    const seen = {};
    data.items.forEach(it => {
      const key = keyOf_(it);
      seen[key] = true;
      const info = [key, AREAS[it.ar] || it.ar, it.k === 'rent' ? 'Rent' : 'Buy', it.a,
        it.b === 0 ? 'Studio' : (it.b == null ? '' : it.b), it.ba || '', it.price, it.mo, it.fit, it.gym || '', it.ll || '',
        (it.mi != null ? it.mi + ' mi to ' : '') + (it.stop || ''), it.mv || '', it.url || '', it.note || '',
        it.fit === 'Off market' ? 'No (off market)' : 'Yes'];
      if (key in at) {
        const r = rows[at[key]];
        const first = r[16] || today;
        info.forEach((v, c) => r[c] = v);
        r[16] = first; r[17] = today;
      } else {
        at[key] = rows.length;
        rows.push(info.concat([today, today]));
      }
    });
    rows.forEach(r => { if (!seen[r[0]] && String(r[15]).indexOf('Yes') === 0) r[15] = 'No (gone from map)'; });
    if (rows.length) {
      sh.getRange(2, 1, rows.length, INFO_COLS).setValues(rows);
      sh.getRange(2, FAV, rows.length, 2).insertCheckboxes();
      sh.getRange(2, 7, rows.length, 2).setNumberFormat('$#,##0');
    }
  } finally {
    lock.releaseLock();
  }
}

/** The map calls this web app to read and save Favorite / Archived / notes. */
function doGet(e) {
  const p = (e && e.parameter) || {};
  let out;
  try {
    out = p.action === 'set' ? set_(p) : {ok: true, items: list_()};
  } catch (err) {
    out = {ok: false, error: String(err)};
  }
  return ContentService.createTextOutput(JSON.stringify(out)).setMimeType(ContentService.MimeType.JSON);
}

function list_() {
  const sh = sheet_();
  const n = sh.getLastRow() - 1;
  if (n < 1) return {};
  const v = sh.getRange(2, 1, n, COLS.length).getValues();
  const o = {};
  v.forEach(r => {
    const fav = r[FAV - 1] === true, arch = r[ARCH - 1] === true, note = String(r[NOTE - 1] || '');
    if (r[0] && (fav || arch || note)) o[r[0]] = {fav, arch, note, by: String(r[BY - 1] || '')};
  });
  return o;
}

function set_(p) {
  if (!p.key) return {ok: false, error: 'no key'};
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const sh = sheet_();
    const hit = sh.getRange('A:A').createTextFinder(p.key).matchEntireCell(true).findNext();
    let row;
    if (hit) row = hit.getRow();
    else {
      const parts = p.key.split('|');
      sh.appendRow([p.key, AREAS[parts[0]] || parts[0], parts[1] === 'buy' ? 'Buy' : 'Rent', parts.slice(2).join('|')]);
      row = sh.getLastRow();
      sh.getRange(row, FAV, 1, 2).insertCheckboxes();
    }
    if (p.fav != null) sh.getRange(row, FAV).setValue(p.fav === '1');
    if (p.arch != null) sh.getRange(row, ARCH).setValue(p.arch === '1');
    if (p.note != null) { const t = String(p.note).slice(0, 1500); sh.getRange(row, NOTE).setValue(/^[=+\-@]/.test(t) ? "'" + t : t); }
    sh.getRange(row, BY).setValue(p.by || '');
    sh.getRange(row, WHEN).setValue(new Date());
    return {ok: true};
  } finally {
    lock.releaseLock();
  }
}
