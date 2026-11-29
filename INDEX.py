import http.server
import socket
import socketserver
import webbrowser

HTML_CONTENT = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>大耳狗☁️雲朵記帳旅遊行事曆</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@400;700;900&display=swap" rel="stylesheet">
  <script src="https://cdn.jsdelivr.net/npm/lunar-javascript@1.7.5/lunar.min.js"></script>
  <style>
    :root {
      --sky-blue: #AEE2FF;
      --soft-blue: #E6F6FF;
      --deep-blue: #4A90E2;
      --text-blue: #2C5E8A;
      --cream-yellow: #FFF7C2;
      --sakura-pink: #FFD6E0;
      --accent-pink: #FF8FAB;
      --white: #FFFFFF;
      --gray-text: #7A8B99;
      --primary: #4A90E2;
      --primary-grad: linear-gradient(135deg, #7CC6FE 0%, #4A90E2 100%);
    }

    .theme-friends {
      --primary: #FF8FAB;
      --primary-grad: linear-gradient(135deg, #FFB3C6 0%, #FF8FAB 100%);
    }

    * {
      box-sizing: border-box;
      font-family: 'Zen Maru Gothic', sans-serif;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      margin: 0;
      background-color: #DDF3FF;
      background-image: radial-gradient(#FFFFFF 20%, transparent 20%), radial-gradient(#FFFFFF 20%, transparent 20%);
      background-position: 0 0, 25px 25px;
      background-size: 50px 50px;
      color: var(--text-blue);
      display: flex;
      justify-content: center;
      min-height: 100vh;
    }

    .app-container {
      width: 100%;
      max-width: 480px;
      background: var(--soft-blue);
      min-height: 100vh;
      padding-bottom: 88px;
      position: relative;
      box-shadow: 0 0 25px rgba(74, 144, 226, 0.2);
    }

    .header {
      background: linear-gradient(180deg, #98D8FF 0%, #BCE6FF 100%);
      padding: 18px 16px 24px;
      border-bottom-left-radius: 32px;
      border-bottom-right-radius: 32px;
      text-align: center;
      box-shadow: 0 4px 12px rgba(174, 226, 255, 0.6);
    }

    .cinnamoroll-badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: var(--white);
      padding: 6px 18px;
      border-radius: 99px;
      font-weight: 900;
      font-size: 18px;
      color: var(--primary);
      box-shadow: 0 3px 8px rgba(74, 144, 226, 0.15);
    }

    .mode-switcher {
      display: flex;
      background: rgba(255, 255, 255, 0.8);
      border-radius: 99px;
      padding: 4px;
      margin: 14px auto 0;
      width: 84%;
      border: 2px solid var(--white);
    }

    .mode-btn {
      flex: 1;
      border: none;
      background: transparent;
      padding: 8px 0;
      border-radius: 99px;
      font-weight: 700;
      font-size: 14px;
      color: var(--gray-text);
      cursor: pointer;
      transition: all 0.25s ease;
    }

    .mode-btn.active-family {
      background: var(--deep-blue);
      color: var(--white);
      box-shadow: 0 2px 6px rgba(74, 144, 226, 0.3);
    }

    .mode-btn.active-friends {
      background: var(--accent-pink);
      color: var(--white);
      box-shadow: 0 2px 6px rgba(255, 143, 171, 0.35);
    }

    .content {
      padding: 16px;
    }

    .card {
      background: var(--white);
      border-radius: 24px;
      padding: 16px;
      margin-bottom: 16px;
      box-shadow: 0 6px 15px rgba(174, 226, 255, 0.45);
      border: 2px solid #F0F9FF;
    }

    .card-title {
      font-size: 16px;
      font-weight: 900;
      margin: 0 0 12px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      color: var(--primary);
    }

    .cal-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
    }

    .cal-nav-btn {
      background: var(--soft-blue);
      border: none;
      width: 34px;
      height: 34px;
      border-radius: 50%;
      color: var(--primary);
      font-weight: bold;
      cursor: pointer;
    }

    .cal-grid {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      gap: 4px;
      text-align: center;
    }

    .cal-weekday {
      font-size: 12px;
      font-weight: 700;
      color: var(--gray-text);
      padding-bottom: 6px;
    }

    .cal-day {
      background: #F8FCFF;
      border-radius: 14px;
      padding: 6px 2px;
      min-height: 54px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      border: 1.5px solid transparent;
    }

    .cal-day.muted {
      opacity: 0.35;
    }

    .cal-day.today {
      background: var(--cream-yellow);
      border-color: #FFD166;
    }

    .cal-day.has-trip {
      background: var(--sakura-pink);
    }

    .cal-day.selected {
      border-color: var(--primary);
      box-shadow: 0 0 0 1px var(--primary);
    }

    .solar-num {
      font-size: 14px;
      font-weight: 900;
    }

    .lunar-text {
      font-size: 10px;
      color: var(--gray-text);
      margin-top: 2px;
      white-space: nowrap;
      overflow: hidden;
      max-width: 100%;
    }

    .lunar-festival {
      color: #E05A7A;
      font-weight: 700;
    }

    input, select {
      width: 100%;
      padding: 10px 14px;
      border-radius: 16px;
      border: 2px solid #D8F0FF;
      background: #F9FDFF;
      font-size: 14px;
      color: var(--text-blue);
      margin-bottom: 10px;
      outline: none;
    }

    input:focus, select:focus {
      border-color: var(--primary);
    }

    .btn-primary {
      width: 100%;
      padding: 12px;
      border: none;
      border-radius: 18px;
      background: var(--primary-grad);
      color: white;
      font-size: 15px;
      font-weight: 900;
      cursor: pointer;
      box-shadow: 0 4px 10px rgba(74, 144, 226, 0.25);
    }

    .list-item {
      background: #F7FCFF;
      border-radius: 16px;
      padding: 12px;
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      border-left: 5px solid var(--primary);
    }

    .item-sub {
      font-size: 12px;
      color: var(--gray-text);
      margin-top: 3px;
    }

    .badge {
      background: var(--cream-yellow);
      padding: 3px 10px;
      border-radius: 99px;
      font-size: 12px;
      font-weight: 700;
      color: #8A6D1B;
      white-space: nowrap;
    }

    .split-box {
      background: #FFFDF0;
      border: 2px dashed #FFE082;
      border-radius: 18px;
      padding: 12px;
      margin-top: 12px;
    }

    .split-line {
      font-size: 13px;
      padding: 4px 0;
      display: flex;
      justify-content: space-between;
    }

    .bottom-nav {
      position: fixed;
      bottom: 0;
      width: 100%;
      max-width: 480px;
      background: var(--white);
      display: flex;
      justify-content: space-around;
      padding: 10px 0 14px;
      border-top-left-radius: 26px;
      border-top-right-radius: 26px;
      box-shadow: 0 -4px 15px rgba(174, 226, 255, 0.5);
      z-index: 10;
    }

    .nav-item {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 3px;
      background: none;
      border: none;
      color: var(--gray-text);
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }

    .nav-item.active {
      color: var(--primary);
    }

    .hidden {
      display: none;
    }

    .delete-btn {
      background: #FFE5EC;
      color: #E05A7A;
      border: none;
      border-radius: 10px;
      padding: 5px 9px;
      font-size: 12px;
      cursor: pointer;
      flex-shrink: 0;
    }

    .empty-tip {
      text-align: center;
      color: var(--gray-text);
      font-size: 13px;
      padding: 12px 0;
    }
  </style>
</head>
<body>

<div class="app-container" id="app">
  <div class="header">
    <div class="cinnamoroll-badge">
      <span>🐶☁️</span>
      <span>大耳狗雲朵手帳</span>
    </div>
    <div class="mode-switcher">
      <button id="btn-mode-family" class="mode-btn active-family" onclick="switchGroup('family')">🏠 家人專屬</button>
      <button id="btn-mode-friends" class="mode-btn" onclick="switchGroup('friends')">🎈 朋友出遊</button>
    </div>
  </div>

  <div class="content">
    <!-- 分頁 1：國農曆行事曆 -->
    <div id="tab-calendar">
      <div class="card">
        <div class="cal-header">
          <button class="cal-nav-btn" onclick="changeMonth(-1)">◀</button>
          <div style="text-align:center;">
            <div id="cal-month-title" style="font-size:18px; font-weight:900;"></div>
            <div id="cal-lunar-year" style="font-size:12px; color:var(--gray-text);"></div>
          </div>
          <button class="cal-nav-btn" onclick="changeMonth(1)">▶</button>
        </div>
        <div class="cal-grid">
          <div class="cal-weekday" style="color:#E05A7A;">日</div>
          <div class="cal-weekday">一</div>
          <div class="cal-weekday">二</div>
          <div class="cal-weekday">三</div>
          <div class="cal-weekday">四</div>
          <div class="cal-weekday">五</div>
          <div class="cal-weekday" style="color:#4A90E2;">六</div>
        </div>
        <div id="cal-days" class="cal-grid"></div>
      </div>

      <div class="card">
        <div class="card-title">
          <span id="selected-date-label">📅 日期詳情</span>
        </div>
        <div id="selected-day-detail" style="font-size:14px; line-height:1.7;"></div>
      </div>
    </div>

    <!-- 分頁 2：旅遊行程 -->
    <div id="tab-trips" class="hidden">
      <div class="card">
        <div class="card-title">✈️ 新增旅遊行程（<span class="group-label">家人專屬</span>）</div>
        <input type="text" id="trip-title" placeholder="行程名稱（例：沖繩親子4日遊）">
        <div style="display:flex; gap:8px;">
          <input type="date" id="trip-date">
          <input type="text" id="trip-time" placeholder="時間（例：09:30）">
        </div>
        <input type="text" id="trip-note" placeholder="地點或備註（例：美麗海水族館集合）">
        <button class="btn-primary" onclick="addTrip()">☁️ 加入旅遊行事曆</button>
      </div>

      <div class="card">
        <div class="card-title">🗺️ 已規劃行程列表</div>
        <div id="trip-list"></div>
      </div>
    </div>

    <!-- 分頁 3：雲朵記帳與分帳 -->
    <div id="tab-expenses" class="hidden">
      <div class="card">
        <div class="card-title">💰 新增記帳（<span class="group-label">家人專屬</span>）</div>
        <input type="text" id="exp-title" placeholder="項目名稱（例：晚餐海鮮餐廳）">
        <div style="display:flex; gap:8px;">
          <input type="number" id="exp-amount" placeholder="金額（元）" min="1">
          <select id="exp-payer"></select>
        </div>
        <select id="exp-split-mode">
          <option value="all">全體成員平均分攤</option>
          <option value="payer-only">僅記錄支出（不需分帳）</option>
        </select>
        <button class="btn-primary" onclick="addExpense()">☁️ 儲存記帳</button>
      </div>

      <div class="card">
        <div class="card-title">🧾 記帳明細與分帳結算</div>
        <div id="expense-list"></div>
        <div id="split-summary" class="split-box"></div>
      </div>
    </div>
  </div>

  <nav class="bottom-nav">
    <button class="nav-item active" id="nav-calendar" onclick="switchTab('calendar')">
      <span>🗓️</span>
      <span>行事曆</span>
    </button>
    <button class="nav-item" id="nav-trips" onclick="switchTab('trips')">
      <span>✈️</span>
      <span>旅遊</span>
    </button>
    <button class="nav-item" id="nav-expenses" onclick="switchTab('expenses')">
      <span>💰</span>
      <span>記帳</span>
    </button>
  </nav>
</div>

<script>
  const STORAGE_KEY = 'cinnamoroll_cloud_planner_v1';
  const GROUP_MEMBERS = {
    family: ['爸爸', '媽媽', '我', '家人A'],
    friends: ['阿Ken', '小美', '阿翔', '我']
  };

  const now = new Date();
  let state = loadState();
  let currentYear = now.getFullYear();
  let currentMonth = now.getMonth();
  let selectedDateStr = formatDate(now);

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) return JSON.parse(raw);
    } catch (e) {}
    return {
      group: 'family',
      trips: { family: [], friends: [] },
      expenses: { family: [], friends: [] }
    };
  }

  function saveState() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  }

  function formatDate(d) {
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, '0');
    const day = String(d.getDate()).padStart(2, '0');
    return `${y}-${m}-${day}`;
  }

  function switchGroup(group) {
    state.group = group;
    saveState();

    const app = document.getElementById('app');
    app.classList.toggle('theme-friends', group === 'friends');

    document.getElementById('btn-mode-family').className =
      'mode-btn' + (group === 'family' ? ' active-family' : '');
    document.getElementById('btn-mode-friends').className =
      'mode-btn' + (group === 'friends' ? ' active-friends' : '');

    const labelText = group === 'family' ? '家人專屬' : '朋友出遊';
    document.querySelectorAll('.group-label').forEach(el => (el.textContent = labelText));

    populatePayers();
    renderAll();
  }

  function switchTab(tab) {
    ['calendar', 'trips', 'expenses'].forEach(t => {
      document.getElementById(`tab-${t}`).classList.toggle('hidden', t !== tab);
      document.getElementById(`nav-${t}`).classList.toggle('active', t === tab);
    });
    if (tab === 'trips' && !document.getElementById('trip-date').value) {
      document.getElementById('trip-date').value = selectedDateStr;
    }
  }

  function changeMonth(delta) {
    currentMonth += delta;
    if (currentMonth < 0) {
      currentMonth = 11;
      currentYear -= 1;
    } else if (currentMonth > 11) {
      currentMonth = 0;
      currentYear += 1;
    }
    renderCalendar();
  }

  function getLunarInfo(year, monthIndex, day) {
    if (typeof Solar === 'undefined') {
      return { text: '', festival: '', full: '農曆套件載入中' };
    }
    const solar = Solar.fromYmd(year, monthIndex + 1, day);
    const lunar = solar.getLunar();
    const festivals = [...lunar.getFestivals(), ...solar.getFestivals()];
    const festivalText = festivals[0] || '';
    const dayLabel = lunar.getDayInChinese();
    const monthLabel = lunar.getMonthInChinese();
    const displaySub = festivalText || (dayLabel === '初一' ? `${monthLabel}月` : dayLabel);

    return {
      text: displaySub,
      festival: festivalText,
      full: `農曆 ${lunar.getYearInGanZhi()}（${lunar.getYearShengXiao()}）年 ${monthLabel}月${dayLabel}` +
            (festivals.length ? `｜${festivals.join('、')}` : '')
    };
  }

  function renderCalendar() {
    const g = state.group;
    const trips = state.trips[g] || [];
    const tripDates = new Set(trips.map(t => t.date));

    document.getElementById('cal-month-title').textContent = `${currentYear}年 ${currentMonth + 1}月`;

    if (typeof Solar !== 'undefined') {
      const midLunar = Solar.fromYmd(currentYear, currentMonth + 1, 15).getLunar();
      document.getElementById('cal-lunar-year').textContent =
        `${midLunar.getYearInGanZhi()}年（${midLunar.getYearShengXiao()}年）`;
    }

    const firstDayOfWeek = new Date(currentYear, currentMonth, 1).getDay();
    const daysInMonth = new Date(currentYear, currentMonth + 1, 0).getDate();
    const prevMonthDays = new Date(currentYear, currentMonth, 0).getDate();
    const todayStr = formatDate(new Date());

    const container = document.getElementById('cal-days');
    container.innerHTML = '';

    for (let i = firstDayOfWeek - 1; i >= 0; i--) {
      const d = prevMonthDays - i;
      const cell = document.createElement('div');
      cell.className = 'cal-day muted';
      cell.innerHTML = `<span class="solar-num">${d}</span>`;
      container.appendChild(cell);
    }

    for (let d = 1; d <= daysInMonth; d++) {
      const dateStr = `${currentYear}-${String(currentMonth + 1).padStart(2, '0')}-${String(d).padStart(2, '0')}`;
      const lunar = getLunarInfo(currentYear, currentMonth, d);
      const cell = document.createElement('div');
      cell.className = 'cal-day';
      if (dateStr === todayStr) cell.classList.add('today');
      if (tripDates.has(dateStr)) cell.classList.add('has-trip');
      if (dateStr === selectedDateStr) cell.classList.add('selected');

      cell.innerHTML = `
        <span class="solar-num">${d}</span>
        <span class="lunar-text ${lunar.festival ? 'lunar-festival' : ''}">${lunar.text}</span>
      `;
      cell.onclick = () => {
        selectedDateStr = dateStr;
        renderCalendar();
        renderSelectedDayDetail();
      };
      container.appendChild(cell);
    }

    const totalCells = container.children.length;
    const remainder = totalCells % 7;
    if (remainder !== 0) {
      for (let i = 1; i <= 7 - remainder; i++) {
        const cell = document.createElement('div');
        cell.className = 'cal-day muted';
        cell.innerHTML = `<span class="solar-num">${i}</span>`;
        container.appendChild(cell);
      }
    }

    renderSelectedDayDetail();
  }

  function renderSelectedDayDetail() {
    const [y, m, d] = selectedDateStr.split('-').map(Number);
    const lunar = getLunarInfo(y, m - 1, d);
    const dayTrips = (state.trips[state.group] || []).filter(t => t.date === selectedDateStr);

    document.getElementById('selected-date-label').textContent = `📅 ${selectedDateStr}`;
    let html = `<div><strong>${lunar.full}</strong></div>`;

    if (dayTrips.length === 0) {
      html += `<div class="empty-tip">這天還沒有安排旅遊行程喔 ☁️</div>`;
    } else {
      html += dayTrips.map(t => `
        <div class="list-item" style="margin-top:8px;">
          <div>
            <div><strong>✈️ ${escapeHtml(t.title)}</strong></div>
            <div class="item-sub">${t.time ? `時間：${escapeHtml(t.time)} ` : ''}${t.note ? escapeHtml(t.note) : ''}</div>
          </div>
          <span class="badge">行程</span>
        </div>
      `).join('');
    }
    document.getElementById('selected-day-detail').innerHTML = html;
  }

  function addTrip() {
    const title = document.getElementById('trip-title').value.trim();
    const date = document.getElementById('trip-date').value;
    const time = document.getElementById('trip-time').value.trim();
    const note = document.getElementById('trip-note').value.trim();

    if (!title || !date) {
      alert('請輸入行程名稱與日期！');
      return;
    }

    state.trips[state.group].unshift({
      id: Date.now(),
      title,
      date,
      time,
      note
    });
    saveState();

    document.getElementById('trip-title').value = '';
    document.getElementById('trip-time').value = '';
    document.getElementById('trip-note').value = '';
    renderCalendar();
    renderTrips();
  }

  function deleteTrip(id) {
    state.trips[state.group] = state.trips[state.group].filter(t => t.id !== id);
    saveState();
    renderCalendar();
    renderTrips();
  }

  function renderTrips() {
    const trips = [...(state.trips[state.group] || [])].sort((a, b) => a.date.localeCompare(b.date));
    const listEl = document.getElementById('trip-list');

    if (trips.length === 0) {
      listEl.innerHTML = `<div class="empty-tip">目前尚無旅遊行程，快新增一筆吧！</div>`;
      return;
    }

    listEl.innerHTML = trips.map(t => `
      <div class="list-item">
        <div>
          <div><strong>${escapeHtml(t.title)}</strong></div>
          <div class="item-sub">📅 ${t.date}${t.time ? ` ・ ⏰ ${escapeHtml(t.time)}` : ''}${t.note ? ` ・ 📍 ${escapeHtml(t.note)}` : ''}</div>
        </div>
        <button class="delete-btn" onclick="deleteTrip(${t.id})">刪除</button>
      </div>
    `).join('');
  }

  function populatePayers() {
    const members = GROUP_MEMBERS[state.group];
    const select = document.getElementById('exp-payer');
    select.innerHTML = members.map(m => `<option value="${m}">付款：${m}</option>`).join('');
  }

  function addExpense() {
    const title = document.getElementById('exp-title').value.trim();
    const amount = Number(document.getElementById('exp-amount').value);
    const payer = document.getElementById('exp-payer').value;
    const splitMode = document.getElementById('exp-split-mode').value;

    if (!title || !amount || amount <= 0) {
      alert('請輸入有效的記帳項目與金額！');
      return;
    }

    state.expenses[state.group].unshift({
      id: Date.now(),
      title,
      amount,
      payer,
      splitMode
    });
    saveState();

    document.getElementById('exp-title').value = '';
    document.getElementById('exp-amount').value = '';
    renderExpenses();
  }

  function deleteExpense(id) {
    state.expenses[state.group] = state.expenses[state.group].filter(e => e.id !== id);
    saveState();
    renderExpenses();
  }

  function renderExpenses() {
    const expenses = state.expenses[state.group] || [];
    const members = GROUP_MEMBERS[state.group];
    const listEl = document.getElementById('expense-list');
    const summaryEl = document.getElementById('split-summary');

    if (expenses.length === 0) {
      listEl.innerHTML = `<div class="empty-tip">還沒有記帳紀錄喔 💰</div>`;
      summaryEl.innerHTML = `<div class="split-line"><span>總支出</span><strong>$0</strong></div>`;
      return;
    }

    listEl.innerHTML = expenses.map(e => `
      <div class="list-item">
        <div>
          <div><strong>${escapeHtml(e.title)}</strong></div>
          <div class="item-sub">${escapeHtml(e.payer)} 先付 ・ ${e.splitMode === 'all' ? '平均分攤' : '僅記錄'}</div>
        </div>
        <div style="display:flex; align-items:center; gap:8px;">
          <span class="badge">$${e.amount.toLocaleString()}</span>
          <button class="delete-btn" onclick="deleteExpense(${e.id})">刪除</button>
        </div>
      </div>
    `).join('');

    const balance = {};
    members.forEach(m => (balance[m] = 0));

    let total = 0;
    expenses.forEach(e => {
      total += e.amount;
      if (e.splitMode === 'all') {
        const share = e.amount / members.length;
        members.forEach(m => {
          balance[m] -= share;
        });
        if (balance[e.payer] !== undefined) {
          balance[e.payer] += e.amount;
        }
      }
    });

    const lines = members.map(m => {
      const val = Math.round(balance[m]);
      const status = val > 0 ? `應收回 $${val.toLocaleString()}` : val < 0 ? `應付 $${Math.abs(val).toLocaleString()}` : '已結清';
      const color = val > 0 ? '#2E7D32' : val < 0 ? '#C62828' : '#7A8B99';
      return `<div class="split-line"><span>${m}</span><strong style="color:${color};">${status}</strong></div>`;
    }).join('');

    summaryEl.innerHTML = `
      <div class="split-line" style="border-bottom:1px solid #FFE082; padding-bottom:6px; margin-bottom:6px;">
        <span><strong>總支出金額</strong></span>
        <strong>$${total.toLocaleString()}</strong>
      </div>
      ${lines}
    `;
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function renderAll() {
    renderCalendar();
    renderTrips();
    renderExpenses();
  }

  document.getElementById('trip-date').value = selectedDateStr;
  switchGroup(state.group || 'family');
</script>
</body>
</html>
"""


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


class CloudPlannerHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            body = HTML_CONTENT.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass


def find_free_port(start_port=8080):
    for port in range(start_port, start_port + 50):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
    return 0


if __name__ == "__main__":
    try:
        port = find_free_port(8080)
        with ReusableTCPServer(("127.0.0.1", port), CloudPlannerHandler) as httpd:
            url = f"http://127.0.0.1:{port}/"
            print(f"🐶☁️ 大耳狗雲朵手帳已啟動：{url}")
            print("（使用期間請勿關閉此視窗，按 Ctrl + C 可結束程式）")
            webbrowser.open(url)
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止伺服器。")
    except Exception as e:
        print("發生錯誤：", e)
        input("\n按 Enter 鍵結束...")