const API_BASE = 'http://127.0.0.1:8000';

// Global State
let headers = {};

// DOM Elements
const loginWrapper = document.getElementById('loginWrapper');
const appWrapper = document.getElementById('appWrapper');
const loginForm = document.getElementById('loginForm');
const loginError = document.getElementById('loginError');
const logoutBtn = document.getElementById('logoutBtn');
const currentUserSpan = document.getElementById('currentUser');

const totalIncomeEl = document.getElementById('totalIncome');
const totalExpenseEl = document.getElementById('totalExpense');
const netBalanceEl = document.getElementById('netBalance');
const recordsBody = document.getElementById('recordsBody');

const recordModal = document.getElementById('recordModal');
const addRecordBtn = document.getElementById('addRecordBtn');
const closeModalBtn = document.getElementById('closeModalBtn');
const recordForm = document.getElementById('recordForm');
const modalError = document.getElementById('modalError');

// Initialization
function init() {
    const token = localStorage.getItem('token');
    const role = localStorage.getItem('role');
    const username = localStorage.getItem('username');

    if (token) {
        headers = { 'Authorization': `Bearer ${token}` };
        showApp(username, role);
    } else {
        showLogin();
    }
}

// Display toggles
function showLogin() {
    loginWrapper.classList.remove('hidden');
    appWrapper.classList.add('hidden');
}

function showApp(username, role) {
    loginWrapper.classList.add('hidden');
    appWrapper.classList.remove('hidden');
    currentUserSpan.innerText = `${username} (${role})`;
    
    // Hide the add button completely if they're a viewer/analyst and have no permission
    if (role !== 'Admin') {
        addRecordBtn.classList.add('hidden');
    } else {
        addRecordBtn.classList.remove('hidden');
    }
    
    loadDashboard();
    loadRecords();
}

const formatCurrency = (num) => {
    return '$' + parseFloat(num).toFixed(2).replace(/\d(?=(\d{3})+\.)/g, '$&,');
};

// Login Action
loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    loginError.innerText = '';
    
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    try {
        const formData = new URLSearchParams();
        formData.append('username', username);
        formData.append('password', password);

        const res = await fetch(`${API_BASE}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            body: formData
        });

        const data = await res.json();
        
        if (!res.ok) {
            throw new Error(data.detail || 'Login failed');
        }

        // Decode JWT manually to extract role
        const payloadBase64 = data.access_token.split('.')[1];
        const decodedJson = atob(payloadBase64);
        const payload = JSON.parse(decodedJson);

        localStorage.setItem('token', data.access_token);
        localStorage.setItem('username', payload.sub);
        localStorage.setItem('role', payload.role);
        
        headers = { 'Authorization': `Bearer ${data.access_token}` };
        showApp(payload.sub, payload.role);

    } catch (err) {
        loginError.innerText = err.message;
    }
});

// Logout
logoutBtn.addEventListener('click', (e) => {
    e.preventDefault();
    localStorage.clear();
    headers = {};
    document.getElementById('username').value = '';
    document.getElementById('password').value = '';
    showLogin();
});

// Fetching Dashboard
async function loadDashboard() {
    try {
        const role = localStorage.getItem('role');
        if (role === 'Viewer') return; // Viewers can't see the dashboard endpoint

        const res = await fetch(`${API_BASE}/dashboard/summary`, { headers });
        if (res.ok) {
            const data = await res.json();
            totalIncomeEl.innerText = formatCurrency(data.total_income);
            totalExpenseEl.innerText = formatCurrency(data.total_expense);
            netBalanceEl.innerText = formatCurrency(data.net_balance);
        }
    } catch(err) { console.error("Could not load dashboard", err); }
}

// Fetching Records
async function loadRecords() {
    try {
        const res = await fetch(`${API_BASE}/records/?limit=20`, { headers });
        if (res.ok) {
            const records = await res.json();
            recordsBody.innerHTML = '';
            
            records.forEach(r => {
                const tr = document.createElement('tr');
                const valClass = r.type === 'Income' ? 'income-val' : 'expense-val';
                const sign = r.type === 'Income' ? '+' : '-';
                
                tr.innerHTML = `
                    <td>${r.date}</td>
                    <td>${r.description || '-'}</td>
                    <td><span style="background:var(--bg-color);padding:4px 8px;border-radius:4px;font-size:12px">${r.category}</span></td>
                    <td>${r.type}</td>
                    <td class="${valClass}">${sign} ${formatCurrency(r.amount)}</td>
                `;
                recordsBody.appendChild(tr);
            });
        }
    } catch(err) { console.error("Could not load records", err); }
}

// Modal Handling
addRecordBtn.addEventListener('click', () => {
    modalError.innerText = '';
    recordForm.reset();
    recordModal.classList.remove('hidden');
});

closeModalBtn.addEventListener('click', () => {
    recordModal.classList.add('hidden');
});

recordForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    modalError.innerText = '';
    
    const payload = {
        amount: parseFloat(document.getElementById('recordAmount').value),
        type: document.getElementById('recordType').value,
        category: document.getElementById('recordCategory').value,
        date: document.getElementById('recordDate').value,
        description: document.getElementById('recordDesc').value
    };

    try {
        const res = await fetch(`${API_BASE}/records/`, {
            method: 'POST',
            headers: {
                ...headers,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        if (!res.ok) {
            const errBody = await res.json();
            throw new Error(errBody.detail?.[0]?.msg || errBody.detail || 'Failed to save record. Ensure amounts > 0.');
        }

        recordModal.classList.add('hidden');
        loadDashboard(); // Refresh data
        loadRecords();   // Refresh data
        
    } catch(err) {
        modalError.innerText = err.message;
    }
});

// Boot
init();
