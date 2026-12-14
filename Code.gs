/**
 * Website form backend for Google Apps Script.
 * Saves each form submission as a row in a Google Sheet and emails a notice.
 * Setup steps are in README.md ("Connect the form").
 */
const NOTIFY_EMAIL = '';            // where new-lead emails go; blank = the Google account that deploys this
const SHEET_NAME = 'Leads';
const FIELDS = ['received', 'who', 'name', 'phone', 'email', 'address', 'damage', 'storm_date',
                'company', 'hic', 'trades', 'notes', 'page'];

function doPost(e) {
  try {
    const data = JSON.parse(e.postData.contents || '{}');
    if (data.website) return reply({ ok: true });                       // spam trap
    if (!clean(data.name) || !clean(data.phone)) return reply({ ok: false, error: 'Name and phone are required.' });

    const lock = LockService.getScriptLock();
    lock.waitLock(10000);
    try {
      const sheet = getSheet();
      const row = FIELDS.map(f => f === 'received' ? new Date() : clean(data[f]));
      sheet.appendRow(row);
    } finally {
      lock.releaseLock();
    }

    const to = NOTIFY_EMAIL || Session.getEffectiveUser().getEmail();
    const kind = data.who === 'contractor' ? 'Contractor application' : 'Inspection request';
    const body = FIELDS.filter(f => f !== 'received' && clean(data[f]))
                       .map(f => `${f}: ${clean(data[f])}`).join('\n');
    MailApp.sendEmail(to, `${kind}: ${clean(data.name)}`, body);

    return reply({ ok: true });
  } catch (err) {
    return reply({ ok: false, error: 'Server error' });
  }
}

function doGet() {
  return reply({ ok: true, status: 'Form endpoint is running.' });
}

function getSheet() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sheet = ss.getSheetByName(SHEET_NAME);
  if (!sheet) {
    sheet = ss.insertSheet(SHEET_NAME);
    sheet.appendRow(FIELDS);
    sheet.setFrozenRows(1);
  }
  return sheet;
}

// Trims input, caps length, and stops spreadsheet formula injection.
function clean(v) {
  let s = String(v == null ? '' : v).trim().slice(0, 2000);
  if (/^[=+\-@]/.test(s)) s = "'" + s;
  return s;
}

function reply(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
