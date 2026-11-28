/**
 * Final Boss Class Game reports → Google Sheet (v78: adds Before discussion % right).
 * Bound to the Sheet "Final Boss Class Game reports" (ItsDrDan Google account), deployed as a web app
 * (Execute as: me, Who has access: Anyone). The game posts one report when a Class Game ends
 * (and again only if the teacher presses "Save to Google Sheet"); duplicates of the same game are skipped.
 *
 * Tabs (made on first use):
 *   Games      one row per game
 *   Questions  one row per question per game
 *   Teams      one row per team per game
 *   Students   one row per student per game (nicknames only)
 *
 * The game sends: {type:"classreport", game:{...}, questions:[...], teams:[...], students:[...]}.
 * Nothing else is accepted. Text cells are clipped and anything that looks like a formula is stored as text.
 */
var H = {
  Games: ['Game id', 'Saved at', 'Played', 'Course', 'Mode', 'Mock final', 'Questions', 'Teams', 'Students', 'Class % right', 'Confidence tap'],
  Questions: ['Game id', 'Played', 'Course', '#', 'Bank id', 'Topic', 'Question', 'Correct letter', 'Correct answer', 'Right', 'Out of', '% right',
    'A', 'B', 'C', 'D', 'Sure', 'Sure and right', 'Guessing', 'Guessing and right', 'Sure but wrong', 'Most common wrong letter', 'Wrong answer', 'Why it is wrong', 'Before discussion % right'],
  Teams: ['Game id', 'Played', 'Course', 'Team', 'Score', 'Right (majority)', 'Out of', 'Average % of members right', 'Answered', 'Sure but wrong', 'Missed questions'],
  Students: ['Game id', 'Played', 'Course', 'Student', 'Team', 'Score', 'Right', 'Out of', 'Answered', 'Sure but wrong', 'Missed questions']
};

function doGet() {
  return ContentService.createTextOutput('Final Boss Class Game report receiver is running.');
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var d = JSON.parse(e.postData.contents);
    if (!d || d.type !== 'classreport' || !d.game || !d.game.id) return out_('ignored');
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var g = d.game, gid = clip_(g.id, 60);
    var games = sheet_(ss, 'Games');
    if (games.getLastRow() > 1) {
      var ids = games.getRange(2, 1, games.getLastRow() - 1, 1).getValues().map(function (r) { return String(r[0]); });
      if (ids.indexOf(gid) >= 0) return out_('duplicate');
    }
    var played = new Date(Number(g.date) || Date.now()), course = clip_(g.course, 8);
    games.appendRow([gid, new Date(), played, course, clip_(g.mode, 40), clip_(g.mock || '', 60), num_(g.nq), num_(g.nTeams), num_(g.nStudents), num_(g.pct), g.conf ? 'on' : 'off'].map(safe_));
    var base = [gid, played, course];
    add_(ss, 'Questions', (d.questions || []).slice(0, 80).map(function (q) {
      return base.concat([num_(q.n), clip_(q.id, 20), clip_(q.topic, 60), clip_(q.text, 500), clip_(q.key, 2), clip_(q.answer, 300), num_(q.right), num_(q.of), num_(q.pct),
        num_(q.a), num_(q.b), num_(q.c), num_(q.d), num_(q.sure), num_(q.sureR), num_(q.guess), num_(q.guessR), num_(q.sw), clip_(q.wl, 2), clip_(q.wt, 300), clip_(q.why, 500), num_(q.pre)]);
    }));
    add_(ss, 'Teams', (d.teams || []).slice(0, 20).map(function (t) {
      return base.concat([clip_(t.name, 40), num_(t.score), num_(t.right), num_(t.of), num_(t.avg), num_(t.ans), num_(t.sw), clip_(t.missed, 300)]);
    }));
    add_(ss, 'Students', (d.students || []).slice(0, 300).map(function (s) {
      return base.concat([clip_(s.name, 40), clip_(s.team || '', 40), num_(s.score), num_(s.right), num_(s.of), num_(s.ans), num_(s.sw), clip_(s.missed, 300)]);
    }));
    return out_('saved');
  } catch (err) {
    return out_('error');
  } finally {
    lock.releaseLock();
  }
}

function sheet_(ss, name) {
  var sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(H[name]);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, H[name].length).setFontWeight('bold').setBackground('#eef3f7');
  } else if (sh.getLastColumn() < H[name].length) {
    /* a newer version added columns: extend the header row */
    sh.getRange(1, 1, 1, H[name].length).setValues([H[name]]).setFontWeight('bold').setBackground('#eef3f7');
  }
  return sh;
}
function add_(ss, name, rows) {
  if (!rows.length) return;
  var sh = sheet_(ss, name), w = H[name].length;
  rows = rows.map(function (r) { r = r.map(safe_); while (r.length < w) r.push(''); return r.slice(0, w); });
  sh.getRange(sh.getLastRow() + 1, 1, rows.length, w).setValues(rows);
}
function clip_(v, n) { return v == null ? '' : String(v).slice(0, n); }
function num_(v) { return v === '' || v == null || isNaN(Number(v)) ? '' : Number(v); }
/* keep text that starts like a formula as plain text */
function safe_(v) { return typeof v === 'string' && /^[=+\-@]/.test(v) ? "'" + v : v; }
function out_(s) { return ContentService.createTextOutput(s); }
