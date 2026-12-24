/**
 * 東東STOCK 雲端同步（Google Apps Script）
 * 對應試算表：東東STOCK_雲端同步
 *   分頁 sync   ：A=群組編號(0~9，98=掃描快照，99=分頁順序)、B=群組名稱、C 起=股票代號或內容
 *   分頁 report ：每日戰報，長文字切成每格最多 40000 字，由上往下接回
 *   分頁 market ：大盤資料，同上
 */

var SYNC_SHEET = 'sync';
var REPORT_SHEET = 'report';
var MARKET_SHEET = 'market';
var CHUNK = 40000;
var MAX_COLS = 20;

function doGet(e) {
  return handle_(e, false);
}

function doPost(e) {
  return handle_(e, true);
}

function handle_(e, isPost) {
  var lock = LockService.getScriptLock();
  var locked = false;
  try {
    var p = readParams_(e);
    var action = String(p.action || (isPost ? '' : 'load')).trim().toLowerCase();

    if (action === 'save' || action === 'savereport' || action === 'savemarket') {
      locked = lock.tryLock(30000);
      if (!locked) return json_({ ok: false, error: 'busy' });
    }

    if (action === 'load') return json_(loadSync_());
    if (action === 'save') return json_(saveSync_(p.payload));
    if (action === 'loadreport') return json_({ report: loadText_(REPORT_SHEET) });
    if (action === 'savereport') return json_(saveText_(REPORT_SHEET, p.payload));
    if (action === 'loadmarket') return json_({ market: loadText_(MARKET_SHEET) });
    if (action === 'savemarket') return json_(saveText_(MARKET_SHEET, p.payload));
    return json_({ ok: false, error: 'unknown action: ' + action });
  } catch (err) {
    return json_({ ok: false, error: String(err && err.message ? err.message : err) });
  } finally {
    if (locked) {
      try { lock.releaseLock(); } catch (e2) {}
    }
  }
}

function readParams_(e) {
  var p = {};
  if (e && e.parameter) {
    for (var k in e.parameter) p[k] = e.parameter[k];
  }
  if (e && e.postData && e.postData.contents) {
    var c = String(e.postData.contents);
    var first = c.replace(/^\s+/, '').charAt(0);
    if (first === '{' || first === '[') {
      try {
        var j = JSON.parse(c);
        if (Array.isArray(j)) {
          if (p.payload === undefined) p.payload = j;
        } else if (j && typeof j === 'object') {
          for (var k2 in j) if (p[k2] === undefined || p[k2] === '') p[k2] = j[k2];
          if (p.payload === undefined && j.report !== undefined) p.payload = j.report;
          if (p.payload === undefined && j.market !== undefined) p.payload = j.market;
        }
      } catch (err) {}
    }
  }
  return p;
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function sheet_(name) {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName(name);
  if (!sh) sh = ss.insertSheet(name);
  return sh;
}

function toText_(v) {
  if (v === null || v === undefined) return '';
  return String(v);
}

function normIdx_(v) {
  if (typeof v === 'number') return v;
  var s = toText_(v).trim();
  if (/^-?\d+$/.test(s)) return parseInt(s, 10);
  return s;
}

function splitChunks_(s) {
  var out = [];
  if (s.length === 0) return [''];
  for (var i = 0; i < s.length; i += CHUNK) out.push(s.slice(i, i + CHUNK));
  return out;
}

function loadSync_() {
  var sh = sheet_(SYNC_SHEET);
  var lastRow = sh.getLastRow();
  var data = [];
  if (lastRow < 1) return { data: data };
  var lastCol = Math.max(3, Math.min(sh.getLastColumn(), MAX_COLS));
  var values = sh.getRange(1, 1, lastRow, lastCol).getValues();
  for (var i = 0; i < values.length; i++) {
    var row = values[i];
    var a = row[0], b = row[1];
    if (toText_(a).trim() === '' && toText_(b).trim() === '') continue;
    var content = '';
    for (var c = 2; c < row.length; c++) content += toText_(row[c]);
    data.push([normIdx_(a), toText_(b), content]);
  }
  return { data: data };
}

function saveSync_(payload) {
  var rows = payload;
  if (typeof rows === 'string') {
    var s = rows.trim();
    if (!s) return { ok: false, error: 'empty payload' };
    rows = JSON.parse(s);
  }
  if (rows && !Array.isArray(rows) && Array.isArray(rows.payload)) rows = rows.payload;
  if (!Array.isArray(rows)) return { ok: false, error: 'payload must be a JSON array' };
  if (rows.length === 0) return { ok: false, error: 'empty payload' };

  var out = [];
  var width = 3;
  for (var i = 0; i < rows.length; i++) {
    var r = rows[i];
    if (!Array.isArray(r) || r.length === 0) continue;
    var parts = splitChunks_(toText_(r.length > 2 ? r[2] : ''));
    var line = [normIdx_(r[0]), toText_(r.length > 1 ? r[1] : '')].concat(parts);
    if (line.length > width) width = line.length;
    out.push(line);
  }
  if (out.length === 0) return { ok: false, error: 'no valid rows' };
  width = Math.min(width, MAX_COLS);
  for (var j = 0; j < out.length; j++) {
    while (out[j].length < width) out[j].push('');
    if (out[j].length > width) out[j] = out[j].slice(0, width);
  }

  var sh = sheet_(SYNC_SHEET);
  var oldRows = sh.getMaxRows();
  var oldCols = sh.getMaxColumns();
  sh.getRange(1, 1, oldRows, oldCols).setNumberFormat('@');
  sh.clearContents();
  if (out.length > oldRows) sh.insertRowsAfter(oldRows, out.length - oldRows);
  if (width > oldCols) sh.insertColumnsAfter(oldCols, width - oldCols);
  sh.getRange(1, 1, out.length, width).setNumberFormat('@').setValues(out);
  SpreadsheetApp.flush();
  return { ok: true, rows: out.length };
}

function loadText_(name) {
  var sh = sheet_(name);
  var lastRow = sh.getLastRow();
  if (lastRow < 1) return '';
  var values = sh.getRange(1, 1, lastRow, 1).getValues();
  var s = '';
  for (var i = 0; i < values.length; i++) s += toText_(values[i][0]);
  return s;
}

function saveText_(name, payload) {
  if (payload === undefined || payload === null) return { ok: false, error: 'missing payload' };
  var s = (typeof payload === 'string') ? payload : JSON.stringify(payload);
  var sh = sheet_(name);
  var parts = splitChunks_(s);
  var out = parts.map(function (x) { return [x]; });
  var oldRows = sh.getMaxRows();
  sh.getRange(1, 1, oldRows, Math.max(1, sh.getMaxColumns())).setNumberFormat('@');
  sh.clearContents();
  if (out.length > oldRows) sh.insertRowsAfter(oldRows, out.length - oldRows);
  sh.getRange(1, 1, out.length, 1).setNumberFormat('@').setValues(out);
  SpreadsheetApp.flush();
  return { ok: true, chunks: out.length };
}
