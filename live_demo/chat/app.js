/* Connected runtime UI. Requests and recorded turns come from the local server. */
const $ = id => document.getElementById(id);
let current = null;
let selected = null;
let busy = false;
let models = [];
let lastSend = null;

function element(tag, text, cls) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (cls) node.className = cls;
  return node;
}

async function api(path, body) {
  const response = await fetch(path, {
    method: body ? 'POST' : 'GET',
    headers: body ? { 'Content-Type': 'application/json' } : undefined,
    body: body ? JSON.stringify(body) : undefined,
  });
  const value = await response.json();
  if (!response.ok) {
    const error = Error(value.error || 'Request failed');
    error.status = response.status;
    throw error;
  }
  return value;
}

function button(label, action, cls) {
  const node = element('button', label, cls);
  node.type = 'button';
  node.disabled = busy;
  node.onclick = action;
  return node;
}

async function refreshList() {
  const rows = await api('/api/conversations');
  $('conversations').replaceChildren(...rows.map(conversation => {
    const active = current?.conversation_id === conversation.conversation_id;
    const node = button(conversation.title, () => load(conversation.conversation_id).catch(showError), 'saved' + (active ? ' active' : ''));
    node.append(element('small', (conversation.model || 'Unknown model') + (conversation.pending ? ' · Pending' : '')));
    return node;
  }));
}

// Each chat has its own address, /c/<conversation_id>, so a link opens it directly.
const CHAT_PATH = /^\/c\/([0-9a-f-]{36})$/;
function chatIdFromPath() {
  return location.pathname.match(CHAT_PATH)?.[1] || null;
}
function showChatPath(id) {
  const path = id ? '/c/' + id : '/';
  if (location.pathname !== path) history.pushState(null, '', path);
}
// Chats created by the assisted evaluation driver are view-only here; refresh to see new turns.
function readOnly() {
  return current?.origin === 'evaluation';
}

function showError(error) {
  $('status').textContent = error.message;
}

async function load(id) {
  current = await api('/api/conversations/' + id);
  showChatPath(current.conversation_id);
  selected = current.pending ? 'pending' : current.turns.at(-1)?.request_id || null;
  render();
  await refreshList();
}

async function newChat(duringSubmit = false) {
  if (busy && !duringSubmit) return;
  if (!duringSubmit) setBusy(true);
  try {
    current = await api('/api/conversations', { language: $('language').value });
    showChatPath(current.conversation_id);
    selected = null;
    lastSend = null;
    render();
    await refreshList();
  } finally {
    if (!duringSubmit) {
      setBusy(false);
      $('status').textContent = '';
    }
  }
}

function setBusy(value) {
  busy = value;
  for (const node of document.querySelectorAll('button,select,textarea')) node.disabled = value;
  if (value) $('status').textContent = 'Processing this turn…';
  updateSupportButton();
  updateComposer();
  $('export-chat').disabled = busy || !current?.state.history.length;
  // Errors remain visible when processing ends.
}

function updateComposer() {
  const disabled = busy || readOnly() || !!current?.pending || current?.state.phase === 'ended';
  $('text').disabled = disabled;
  $('send').disabled = disabled;
}

function updateSupportButton() {
  const node = $('request-support');
  node.textContent = (current?.state.selected_language || $('language').value) === 'en' ? 'Request support' : 'ขอความช่วยเหลือจากเจ้าหน้าที่';
  node.disabled = busy || readOnly() || !!current?.pending || !!current?.state.support_requested_input_ref;
}

function sameInput(left, right) {
  return left && JSON.stringify({ ...left, request_id: undefined }) === JSON.stringify({ ...right, request_id: undefined });
}

async function submit(input, retry = false) {
  if (busy || readOnly()) return;
  if (current?.state.phase === 'ended' && (input?.text || input?.choice)) return;
  let sent = null;
  let failure = null;
  setBusy(true);
  try {
    if (!current) await newChat(true);
    if (!retry) {
      sent = { ...input, request_id: sameInput(input, lastSend) ? lastSend.request_id : crypto.randomUUID() };
      lastSend = sent;
      const pending = element('div', sent.text || (sent.action === 'request_support' ? $('request-support').textContent : label(sent.choice?.option_id)), 'message customer');
      pending.append(element('small', 'Processing · not yet accepted'));
      if (!sent.language || sent.text || sent.choice || sent.action) $('messages').append(pending);
    }
    await api(retry ? '/api/retry' : '/api/turn', retry
      ? { conversation_id: current.conversation_id }
      : { conversation_id: current.conversation_id, input: sent });
    lastSend = null;
    if (sent?.text && $('text').value.trim() === sent.text) $('text').value = '';
    await load(current.conversation_id);
  } catch (error) {
    failure = error;
    // Reconcile uncertain delivery before resending. The original request ID is
    // retained when the server cannot confirm receipt, so retry is deduplicated.
    if (current) {
      try {
        current = await api('/api/conversations/' + current.conversation_id);
        if (current.pending) {
          selected = 'pending';
          lastSend = null;
        } else if (sent && current.turns.some(turn => turn.request_id === sent.request_id)) {
          lastSend = null;
          selected = sent.request_id;
          if (sent?.text && $('text').value.trim() === sent.text) $('text').value = '';
        }
        render();
      } catch {
        // Keep the draft and request identity if delivery remains uncertain.
      }
    }
    if (sent?.text && lastSend) $('text').value = sent.text;
  } finally {
    setBusy(false);
    if (failure) showError(failure);
    else $('status').textContent = '';
    if (current?.pending) {
      $('text').disabled = true;
      $('send').disabled = true;
      $('language').disabled = true;
    }
  }
}

const labels = {
  unknown: ['I do not know / none of these', 'ไม่ทราบ / ไม่ตรงกับรุ่นใด'],
  back: ['← Back', '← ย้อนกลับ'], menu: ['Change category', 'เปลี่ยนประเภท'],
  working: ['Working now', 'ใช้งานได้แล้ว'], still: ['Still not working', 'ยังใช้งานไม่ได้'],
  one_lens: ['One lens', 'เลนส์เดียว'],
  two_lenses: ['Two lenses', 'สองเลนส์'], solar_panel: ['Solar panel', 'แผงโซลาร์'],
  antennas: ['Visible antennas', 'มีเสาอากาศ'], round: ['Round head', 'หัวกล้องทรงกลม'],
  oval: ['Oval body', 'ตัวกล้องทรงรี'], stand: ['Stand', 'มีขาตั้ง'], screen: ['Built-in screen', 'มีหน้าจอ'],
  Camera: ['Camera', 'กล้อง'], Plug: ['Plug', 'ปลั๊ก'], 'Vacuum cleaner': ['Vacuum cleaner', 'เครื่องดูดฝุ่น'],
  Sensor: ['Sensor', 'เซนเซอร์'], Scale: ['Scale', 'เครื่องชั่ง'], Cooker: ['Cooker', 'หม้อปรุงอาหาร'],
  'Air purifier': ['Air purifier', 'เครื่องฟอกอากาศ'], 'IR remote': ['IR remote', 'รีโมตอินฟราเรด'],
};

function label(value) {
  const language = current?.state.selected_language || $('language').value;
  return labels[value]?.[language === 'en' ? 0 : 1] || value || 'Language selection';
}

function render() {
  if (!current) return;
  const state = current.state;
  $('language').value = state.selected_language;
  $('identity').textContent = (state.confirmed_model_id || state.device_category || 'Model not confirmed') + (readOnly() ? ' · Evaluation run · view only (refresh for new turns)' : '');
  $('text').placeholder = state.selected_language === 'en' ? 'Describe the issue or report a check result' : 'อธิบายปัญหา หรือรายงานผลการตรวจสอบ';
  if (state.phase === 'ended') $('text').placeholder = state.selected_language === 'en' ? 'Assistance ended. Start a new chat.' : 'การช่วยเหลือสิ้นสุดแล้ว กรุณาเริ่มแชตใหม่';
  $('messages').replaceChildren();
  for (const message of state.history.filter(message => message.kind === 'opening')) {
    $('messages').append(element('div', message.text, 'message assistant opening'));
  }
  for (const turn of current.turns) {
    if (!turn.response) continue;
    const input = turn.after.history.at(-2);
    $('messages').append(element('div', input.text || input.display_label || (input.action === 'request_support' ? (state.selected_language === 'en' ? 'Request support' : 'ขอความช่วยเหลือจากเจ้าหน้าที่') : label(input.choice?.option_id)), 'message customer'));
    const response = element('div', turn.response, 'message assistant' + (selected === turn.request_id ? ' selected' : ''));
    response.tabIndex = 0;
    response.setAttribute('role', 'button');
    const roles = current.attempts.filter(attempt => attempt.request_id === turn.request_id).map(attempt => attempt.role);
    response.append(element('small', [...new Set(roles)].join(' + ') || 'Code · fixed response'));
    response.onclick = () => {
      // Keep message nodes intact so selecting/copying text survives inspection.
      selected = turn.request_id;
      for (const node of $('messages').children) {
        if (node.className?.includes('message assistant')) {
          node.classList.toggle('selected', node === response);
        }
      }
      inspect();
    };
    response.onkeydown = event => { if (event.key === 'Enter') response.click(); };
    $('messages').append(response);
  }
  if (current.pending) {
    const pending = current.pending;
    const box = element('div', pending.input.text || (pending.input.action === 'request_support' ? $('request-support').textContent : label(pending.input.choice?.option_id)), 'error');
    box.append(element('p', pending.error || 'Interrupted input. Retry explicitly to continue.'));
    box.append(button('Inspect pending turn', () => { selected = 'pending'; inspect(); }));
    if (!readOnly()) box.append(button('Retry original turn', () => submit(null, true)));
    $('messages').append(box);
  } else if (state.pending_widget) {
    const widget = state.pending_widget;
    const options = element('div', undefined, 'options');
    for (const id of widget.allowed_option_ids.filter(id => !['done', 'support', 'stop'].includes(id))) {
      const item = models.find(model => model.id === id);
      const option = button(label(id), () => submit({ choice: { widget_id: widget.widget_id, option_id: id, label: label(id) } }), item ? 'model' : '');
      if (readOnly()) option.disabled = true;
      if (item?.image) {
        const image = element('img');
        image.src = '/images/' + item.image;
        image.alt = item.name;
        option.prepend(image);
      }
      if (item?.recognition_only) option.append(element('small', 'Recognition only · no admitted model manual'));
      options.append(option);
    }
    $('messages').append(options);
  }
  updateComposer();
  $('language').disabled = busy || readOnly() || !!current.pending;
  updateSupportButton();
  $('export-chat').disabled = busy || !state.history.length;
  inspect();
  $('messages').scrollTop = $('messages').scrollHeight;
}

function details(title, value, open = false) {
  const node = element('details');
  node.open = open;
  node.append(element('summary', title), element('pre', typeof value === 'string' ? value : JSON.stringify(value, null, 2)));
  return node;
}

function opikTraceDetails(opik) {
  const node = element('details');
  node.append(element('summary', 'Opik trace'));
  if (opik.trace_url && /^https?:\/\//i.test(opik.trace_url)) {
    const link = element('a', 'Open trace in Opik');
    link.href = opik.trace_url;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    node.append(link);
  }
  if (opik.trace_id) node.append(element('p', `Trace ID: ${opik.trace_id}`));
  if (opik.status === 'queued') {
    node.append(element('p', 'Trace queued; delivery must be verified in Opik.'));
  } else if (opik.status === 'export_error') {
    node.append(element('p', 'SDK export failure detected on the shared sender. Delivery of this trace is unverified; inspect Opik before retrying.'));
  } else if (opik.status !== 'recorded') {
    node.append(element('p', `Tracing ${opik.status || 'unavailable'} (${opik.error_type || 'unknown error'})`));
  }
  if (opik.metadata_error_type) {
    node.append(element('p', `Trace metadata update failed (${opik.metadata_error_type})`));
  }
  return node;
}

let refreshingTracing = false;
async function refreshTracingStatus() {
  if (refreshingTracing || busy || !current?.turns.some(turn => turn.opik?.status === 'queued')) return;
  refreshingTracing = true;
  const snapshot = current;
  try {
    const fresh = await api('/api/conversations/' + snapshot.conversation_id);
    if (busy || current !== snapshot) return;
    let changed = false;
    for (const turn of snapshot.turns) {
      const updated = fresh.turns.find(item => item.request_id === turn.request_id);
      if (updated?.opik && JSON.stringify(updated.opik) !== JSON.stringify(turn.opik)) {
        turn.opik = updated.opik;
        changed = true;
      }
    }
    if (changed) inspect();
  } catch {
    // Diagnostic refresh must not replace composer state or support errors.
  } finally {
    refreshingTracing = false;
  }
}

if (typeof setInterval === 'function') setInterval(refreshTracingStatus, 3000);

function stateView(title, state, changes, side) {
  const node = element('details');
  node.append(element('summary', title));
  const pre = element('pre');
  for (const line of JSON.stringify(state, null, 2).split('\n')) {
    const span = element('span', line + '\n');
    const key = line.match(/^\s*"([^"]+)":/);
    if (key && changes.some(change => change.field.split('.')[0] === key[1])) span.className = side;
    pre.append(span);
  }
  node.append(pre);
  return node;
}

function costInfo(attempts) {
  const measured = attempts.filter(attempt => attempt.estimated_cost !== null && attempt.estimated_cost !== undefined);
  return {
    attempts: attempts.length,
    measured_estimate_subtotal: measured.length ? measured.reduce((total, attempt) => total + attempt.estimated_cost, 0) : null,
    unmeasured_attempts: attempts.length - measured.length,
    notice: 'Estimates are not invoice totals. Null means Not measured. See each attempt for currency and pricing version.',
  };
}

function inspect() {
  const panel = $('inspection');
  panel.replaceChildren();
  if (current.state.support_summary) {
    panel.append(details('Support summary · staff use', current.state.support_summary, true));
  }
  if (selected === 'pending' && current.pending) {
    panel.append(element('p', 'Pending/error work has no accepted changes.'), details('Pending input', current.pending, true), details('Attempt requests / errors', current.attempts.filter(attempt => attempt.request_id === current.pending.request_id)), details('Last accepted state', current.state));
    return;
  }
  const turn = current.turns.find(turn => turn.request_id === selected);
  if (!turn) return;
  const attempts = current.attempts.filter(attempt => attempt.request_id === turn.request_id);
  panel.append(
    element('p', `${turn.changes.length} accepted field changes`),
    details('Accepted changes · proposal responsibility', turn.changes, true),
    stateView('Before · amber highlights', turn.before, turn.changes, 'before'),
    stateView('After · green highlights', turn.after, turn.changes, 'after'),
    details('Interpretation proposal', turn.trace.interpretation || 'Skipped · direct code mapping'),
    details('State before response planning', turn.trace.planning_working_state || 'Skipped · fixed response'),
    details('Retrieval query and candidates', turn.trace.retrieval),
    details('Evidence actually provided', turn.trace.evidence || 'No evidence request needed'),
    details('Recorded API requests / usage / errors', attempts),
    details('Turn usage-based cost', costInfo(attempts)),
    details('Conversation usage-based cost', costInfo(current.attempts)),
  );
  if (turn.opik) panel.append(opikTraceDetails(turn.opik));
}

$('composer').onsubmit = event => {
  event.preventDefault();
  if ($('text').value.trim()) submit({ text: $('text').value.trim() });
};
$('text').onkeydown = event => {
  if (event.key !== 'Enter' || event.shiftKey || event.isComposing || event.keyCode === 229) return;
  event.preventDefault();
  if (!busy && !$('send').disabled) $('composer').requestSubmit();
};
$('language').onchange = () => {
  if (current) submit({ language: $('language').value });
};
$('new').onclick = () => newChat().catch(showError);
$('export-chat').onclick = async () => {
  if ($('export-chat').disabled || !current) return;
  const transcript = current.state.history.map(message => {
    const speaker = message.role === 'customer' ? 'Customer' : 'Assistant';
    const text = message.text || message.display_label || (message.action === 'request_support'
      ? $('request-support').textContent : label(message.choice?.option_id));
    return `${speaker}: ${text}`;
  }).join('\n\n');
  try {
    await navigator.clipboard.writeText(transcript);
    $('status').textContent = 'Chat copied to clipboard.';
  } catch {
    showError(Error('Could not copy chat. Allow clipboard access in your browser and try again.'));
  }
};
$('collapse').onclick = () => document.body.classList.toggle('compact');
Promise.all([api('/api/catalog'), refreshList()])
  .then(([catalog]) => {
    models = catalog;
    const id = chatIdFromPath();
    if (id) return load(id).catch(() => {
      history.replaceState(null, '', '/');
      showError(Error('This chat link is not in this server\'s database.'));
    });
  })
  .catch(showError);
window.addEventListener('popstate', () => {
  const id = chatIdFromPath();
  if (id && id !== current?.conversation_id) load(id).catch(showError);
});

$('request-support').onclick = () => {
  if (!$('request-support').disabled) return submit({ action: 'request_support' });
};

updateSupportButton();
