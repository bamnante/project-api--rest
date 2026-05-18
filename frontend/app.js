// ============================================================
// SchoolManager — Application JavaScript
// ============================================================

const API_BASE = 'http://127.0.0.1:5000';

// ============================================================
// STATE
// ============================================================

let currentSection = 'students';
let editingId = null;
let deleteTarget = { section: null, id: null };

// Data caches
let studentsCache = [];
let coursesCache = [];
let sessionsCache = [];
let attendancesCache = [];

// ============================================================
// SECTION CONFIGS
// ============================================================

const SECTIONS = {
    students: {
        title: 'Étudiants',
        tableTitle: 'Liste des Étudiants',
        endpoint: '/students',
        columns: [
            { key: 'id', label: 'ID' },
            { key: 'first_name', label: 'Prénom' },
            { key: 'last_name', label: 'Nom' },
            { key: 'email', label: 'Email' },
            { key: 'registration_number', label: 'N° Inscription' }
        ],
        formFields: [
            { key: 'first_name', label: 'Prénom', type: 'text', placeholder: 'Ex: Jean', required: true },
            { key: 'last_name', label: 'Nom', type: 'text', placeholder: 'Ex: Dupont', required: true },
            { key: 'email', label: 'Email', type: 'email', placeholder: 'Ex: jean@ecole.com', required: true },
            { key: 'registration_number', label: 'N° Inscription', type: 'text', placeholder: 'Ex: ETU-2026-001', required: true }
        ],
        addTitle: 'Nouvel Étudiant',
        editTitle: 'Modifier l\'Étudiant'
    },
    courses: {
        title: 'Cours',
        tableTitle: 'Liste des Cours',
        endpoint: '/courses',
        columns: [
            { key: 'id', label: 'ID' },
            { key: 'name', label: 'Nom du cours' },
            { key: 'description', label: 'Description' }
        ],
        formFields: [
            { key: 'name', label: 'Nom du cours', type: 'text', placeholder: 'Ex: Mathématiques', required: true },
            { key: 'description', label: 'Description', type: 'textarea', placeholder: 'Description du cours...', required: false }
        ],
        addTitle: 'Nouveau Cours',
        editTitle: 'Modifier le Cours'
    },
    sessions: {
        title: 'Sessions',
        tableTitle: 'Liste des Sessions',
        endpoint: '/sessions',
        columns: [
            { key: 'id', label: 'ID' },
            { key: 'course_name', label: 'Cours' },
            { key: 'start_time', label: 'Début', format: 'datetime' },
            { key: 'end_time', label: 'Fin', format: 'datetime' },
            { key: 'room', label: 'Salle' }
        ],
        formFields: [
            { key: 'course_id', label: 'Cours', type: 'select', source: 'courses', required: true },
            { key: 'start_time', label: 'Date/Heure de début', type: 'datetime-local', required: true },
            { key: 'end_time', label: 'Date/Heure de fin', type: 'datetime-local', required: true },
            { key: 'room', label: 'Salle', type: 'text', placeholder: 'Ex: Salle A1', required: false }
        ],
        addTitle: 'Nouvelle Session',
        editTitle: 'Modifier la Session'
    },
    attendances: {
        title: 'Présences',
        tableTitle: 'Liste des Présences',
        endpoint: '/attendances',
        columns: [
            { key: 'id', label: 'ID' },
            { key: 'student_name', label: 'Étudiant' },
            { key: 'session_id', label: 'Session ID' },
            { key: 'status', label: 'Statut', format: 'badge' }
        ],
        formFields: [
            { key: 'student_id', label: 'Étudiant', type: 'select', source: 'students', required: true },
            { key: 'session_id', label: 'Session', type: 'select', source: 'sessions', required: true },
            { key: 'status', label: 'Présent', type: 'checkbox', required: false }
        ],
        addTitle: 'Nouvelle Présence',
        editTitle: 'Modifier la Présence'
    }
};

// ============================================================
// DOM REFS
// ============================================================

const $  = (s) => document.querySelector(s);
const $$ = (s) => document.querySelectorAll(s);

const dom = {
    sidebar: $('#sidebar'),
    menuToggle: $('#menu-toggle'),
    pageTitle: $('#page-title'),
    tableTitle: $('#table-title'),
    tableHead: $('#table-head'),
    tableBody: $('#table-body'),
    emptyState: $('#empty-state'),
    dataTable: $('#data-table'),
    btnAdd: $('#btn-add'),
    searchInput: $('#search-input'),
    // Modal
    modalOverlay: $('#modal-overlay'),
    modalTitle: $('#modal-title'),
    modalForm: $('#modal-form'),
    formFields: $('#form-fields'),
    modalClose: $('#modal-close'),
    btnCancel: $('#btn-cancel'),
    // Delete modal
    deleteOverlay: $('#delete-overlay'),
    deleteMessage: $('#delete-message'),
    deleteClose: $('#delete-close'),
    deleteCancel: $('#delete-cancel'),
    deleteConfirm: $('#delete-confirm'),
    // Status
    apiStatus: $('#api-status'),
    toastContainer: $('#toast-container')
};

// ============================================================
// API HELPERS
// ============================================================

async function apiRequest(endpoint, method = 'GET', body = null) {
    const opts = {
        method,
        headers: { 'Content-Type': 'application/json' }
    };
    if (body) opts.body = JSON.stringify(body);

    const res = await fetch(`${API_BASE}${endpoint}`, opts);
    const data = await res.json();

    if (!res.ok) {
        throw new Error(data.error || `Erreur ${res.status}`);
    }
    return data;
}

async function checkApiStatus() {
    const dot = dom.apiStatus.querySelector('.status-dot');
    const text = dom.apiStatus.querySelector('.status-text');
    try {
        await fetch(`${API_BASE}/students`, { method: 'GET' });
        dot.className = 'status-dot connected';
        text.textContent = 'API connectée';
    } catch {
        dot.className = 'status-dot disconnected';
        text.textContent = 'API hors ligne';
    }
}

// ============================================================
// STATS
// ============================================================

async function loadStats() {
    try {
        const [students, courses, sessions, attendances] = await Promise.all([
            apiRequest('/students'),
            apiRequest('/courses'),
            apiRequest('/sessions'),
            apiRequest('/attendances')
        ]);
        studentsCache = students;
        coursesCache = courses;
        sessionsCache = sessions;
        attendancesCache = attendances;

        animateCounter('stat-students-count', students.length);
        animateCounter('stat-courses-count', courses.length);
        animateCounter('stat-sessions-count', sessions.length);
        animateCounter('stat-attendances-count', attendances.length);
    } catch (err) {
        console.error('Erreur chargement stats:', err);
    }
}

function animateCounter(elementId, target) {
    const el = document.getElementById(elementId);
    const start = parseInt(el.textContent) || 0;
    const duration = 500;
    const startTime = performance.now();

    function step(now) {
        const elapsed = now - startTime;
        const progress = Math.min(elapsed / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        el.textContent = Math.round(start + (target - start) * eased);
        if (progress < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
}

// ============================================================
// TABLE RENDERING
// ============================================================

function getCache(section) {
    switch (section) {
        case 'students': return studentsCache;
        case 'courses': return coursesCache;
        case 'sessions': return sessionsCache;
        case 'attendances': return attendancesCache;
    }
}

function setCache(section, data) {
    switch (section) {
        case 'students': studentsCache = data; break;
        case 'courses': coursesCache = data; break;
        case 'sessions': sessionsCache = data; break;
        case 'attendances': attendancesCache = data; break;
    }
}

function renderTable(data = null) {
    const config = SECTIONS[currentSection];
    const items = data || getCache(currentSection);

    // Header
    dom.tableHead.innerHTML = `<tr>${
        config.columns.map(c => `<th>${c.label}</th>`).join('')
    }<th>Actions</th></tr>`;

    // Body
    if (!items || items.length === 0) {
        dom.dataTable.style.display = 'none';
        dom.emptyState.style.display = '';
        return;
    }

    dom.dataTable.style.display = '';
    dom.emptyState.style.display = 'none';

    dom.tableBody.innerHTML = items.map((item, idx) => `
        <tr style="animation: fadeIn 0.3s ${idx * 0.03}s both">
            ${config.columns.map(col => {
                let val = item[col.key];
                if (col.format === 'datetime' && val) {
                    val = formatDateTime(val);
                } else if (col.format === 'badge') {
                    val = val
                        ? '<span class="badge badge-present">✓ Présent</span>'
                        : '<span class="badge badge-absent">✗ Absent</span>';
                } else {
                    val = escapeHtml(val ?? '—');
                }
                return `<td>${val}</td>`;
            }).join('')}
            <td>
                <div class="td-actions">
                    <button class="btn-icon edit" onclick="openEdit(${item.id})" title="Modifier">✏️</button>
                    <button class="btn-icon delete" onclick="openDelete(${item.id})" title="Supprimer">🗑️</button>
                </div>
            </td>
        </tr>
    `).join('');
}

function formatDateTime(iso) {
    if (!iso) return '—';
    const d = new Date(iso);
    return d.toLocaleDateString('fr-FR', {
        day: '2-digit', month: '2-digit', year: 'numeric'
    }) + ' ' + d.toLocaleTimeString('fr-FR', {
        hour: '2-digit', minute: '2-digit'
    });
}

function escapeHtml(str) {
    const div = document.createElement('div');
    div.textContent = String(str);
    return div.innerHTML;
}

// Inline CSS for row animations
const styleTag = document.createElement('style');
styleTag.textContent = `
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(8px); }
        to   { opacity: 1; transform: translateY(0); }
    }
`;
document.head.appendChild(styleTag);

// ============================================================
// SECTION SWITCHING
// ============================================================

async function switchSection(section) {
    currentSection = section;
    const config = SECTIONS[section];

    // Update nav
    $$('.nav-item').forEach(el => el.classList.remove('active'));
    $(`[data-section="${section}"]`).classList.add('active');

    // Update titles
    dom.pageTitle.textContent = config.title;
    dom.tableTitle.textContent = config.tableTitle;
    dom.searchInput.value = '';

    // Close mobile sidebar
    dom.sidebar.classList.remove('open');

    // Load data
    await loadSectionData();
}

async function loadSectionData() {
    const config = SECTIONS[currentSection];
    showLoadingSkeleton();

    try {
        const data = await apiRequest(config.endpoint);
        setCache(currentSection, data);
        renderTable(data);
    } catch (err) {
        toast(`Erreur: ${err.message}`, 'error');
        renderTable([]);
    }
}

function showLoadingSkeleton() {
    const config = SECTIONS[currentSection];
    const colCount = config.columns.length + 1;

    dom.dataTable.style.display = '';
    dom.emptyState.style.display = 'none';

    dom.tableHead.innerHTML = `<tr>${
        config.columns.map(c => `<th>${c.label}</th>`).join('')
    }<th>Actions</th></tr>`;

    dom.tableBody.innerHTML = Array(4).fill(0).map(() =>
        `<tr class="loading-row">${
            Array(colCount).fill('<td><span class="shimmer"></span></td>').join('')
        }</tr>`
    ).join('');
}

// ============================================================
// SEARCH / FILTER
// ============================================================

function filterData(query) {
    if (!query.trim()) {
        renderTable();
        return;
    }
    const lower = query.toLowerCase();
    const items = getCache(currentSection);
    const filtered = items.filter(item =>
        Object.values(item).some(val =>
            String(val).toLowerCase().includes(lower)
        )
    );
    renderTable(filtered);
}

// ============================================================
// MODAL — CREATE / EDIT
// ============================================================

function openModal(title) {
    dom.modalTitle.textContent = title;
    dom.modalOverlay.classList.add('open');
    document.body.style.overflow = 'hidden';
}

function closeModal() {
    dom.modalOverlay.classList.remove('open');
    document.body.style.overflow = '';
    editingId = null;
    dom.modalForm.reset();
}

function buildFormFields(data = {}) {
    const config = SECTIONS[currentSection];
    dom.formFields.innerHTML = '';

    config.formFields.forEach(field => {
        const group = document.createElement('div');
        group.className = 'form-group';

        const label = document.createElement('label');
        label.className = 'form-label';
        label.textContent = field.label;
        label.setAttribute('for', `field-${field.key}`);
        group.appendChild(label);

        let input;

        if (field.type === 'select') {
            input = document.createElement('select');
            input.className = 'form-select';
            input.innerHTML = '<option value="">— Sélectionner —</option>';

            let options = [];
            if (field.source === 'courses') {
                options = coursesCache.map(c => ({ value: c.id, label: c.name }));
            } else if (field.source === 'students') {
                options = studentsCache.map(s => ({ value: s.id, label: `${s.first_name} ${s.last_name}` }));
            } else if (field.source === 'sessions') {
                options = sessionsCache.map(s => ({
                    value: s.id,
                    label: `#${s.id} — ${s.course_name || 'Cours'} (${formatDateTime(s.start_time)})`
                }));
            }

            options.forEach(opt => {
                const o = document.createElement('option');
                o.value = opt.value;
                o.textContent = opt.label;
                if (data[field.key] !== undefined && String(data[field.key]) === String(opt.value)) {
                    o.selected = true;
                }
                input.appendChild(o);
            });
        } else if (field.type === 'textarea') {
            input = document.createElement('textarea');
            input.className = 'form-input';
            input.rows = 3;
            input.placeholder = field.placeholder || '';
            input.value = data[field.key] || '';
        } else if (field.type === 'checkbox') {
            input = document.createElement('input');
            input.type = 'checkbox';
            input.checked = data[field.key] || false;
            input.style.width = '20px';
            input.style.height = '20px';
            input.style.accentColor = '#8b5cf6';
        } else if (field.type === 'datetime-local') {
            input = document.createElement('input');
            input.className = 'form-input';
            input.type = 'datetime-local';
            if (data[field.key]) {
                // Convert ISO to local input format
                input.value = data[field.key].slice(0, 16);
            }
        } else {
            input = document.createElement('input');
            input.className = 'form-input';
            input.type = field.type;
            input.placeholder = field.placeholder || '';
            input.value = data[field.key] || '';
        }

        input.id = `field-${field.key}`;
        input.name = field.key;
        if (field.required) input.required = true;

        group.appendChild(input);
        dom.formFields.appendChild(group);
    });
}

function openAdd() {
    editingId = null;
    const config = SECTIONS[currentSection];
    buildFormFields();
    openModal(config.addTitle);
}

function openEdit(id) {
    editingId = id;
    const config = SECTIONS[currentSection];
    const items = getCache(currentSection);
    const item = items.find(i => i.id === id);
    if (!item) return;
    buildFormFields(item);
    openModal(config.editTitle);
}

async function handleSubmit(e) {
    e.preventDefault();
    const config = SECTIONS[currentSection];
    const formData = {};

    config.formFields.forEach(field => {
        const input = document.getElementById(`field-${field.key}`);
        if (field.type === 'checkbox') {
            formData[field.key] = input.checked;
        } else if (field.type === 'select') {
            formData[field.key] = parseInt(input.value) || input.value;
        } else if (field.type === 'datetime-local') {
            formData[field.key] = input.value ? input.value + ':00' : '';
        } else {
            formData[field.key] = input.value;
        }
    });

    const btnSubmit = $('#btn-submit');
    btnSubmit.disabled = true;
    btnSubmit.textContent = 'Enregistrement...';

    try {
        if (editingId) {
            await apiRequest(`${config.endpoint}/${editingId}`, 'PUT', formData);
            toast('Modifié avec succès ✓', 'success');
        } else {
            await apiRequest(config.endpoint, 'POST', formData);
            toast('Ajouté avec succès ✓', 'success');
        }
        closeModal();
        await loadSectionData();
        await loadStats();
    } catch (err) {
        toast(err.message, 'error');
    } finally {
        btnSubmit.disabled = false;
        btnSubmit.textContent = 'Enregistrer';
    }
}

// ============================================================
// DELETE
// ============================================================

function openDelete(id) {
    deleteTarget = { section: currentSection, id };
    dom.deleteMessage.textContent = `Êtes-vous sûr de vouloir supprimer cet élément (ID: ${id}) ? Cette action est irréversible.`;
    dom.deleteOverlay.classList.add('open');
    document.body.style.overflow = 'hidden';
}

function closeDelete() {
    dom.deleteOverlay.classList.remove('open');
    document.body.style.overflow = '';
    deleteTarget = { section: null, id: null };
}

async function confirmDelete() {
    if (!deleteTarget.id) return;
    const config = SECTIONS[deleteTarget.section];
    const btnConfirm = dom.deleteConfirm;
    btnConfirm.disabled = true;
    btnConfirm.textContent = 'Suppression...';

    try {
        await apiRequest(`${config.endpoint}/${deleteTarget.id}`, 'DELETE');
        toast('Supprimé avec succès ✓', 'success');
        closeDelete();
        await loadSectionData();
        await loadStats();
    } catch (err) {
        toast(err.message, 'error');
    } finally {
        btnConfirm.disabled = false;
        btnConfirm.textContent = 'Supprimer';
    }
}

// ============================================================
// TOAST NOTIFICATIONS
// ============================================================

function toast(message, type = 'success') {
    const el = document.createElement('div');
    el.className = `toast toast-${type}`;
    el.innerHTML = `
        <span class="toast-icon">${type === 'success' ? '✅' : '❌'}</span>
        <span>${escapeHtml(message)}</span>
    `;
    dom.toastContainer.appendChild(el);

    setTimeout(() => {
        el.classList.add('hide');
        setTimeout(() => el.remove(), 300);
    }, 3500);
}

// ============================================================
// EVENT LISTENERS
// ============================================================

function initEvents() {
    // Navigation
    $$('.nav-item').forEach(el => {
        el.addEventListener('click', (e) => {
            e.preventDefault();
            switchSection(el.dataset.section);
        });
    });

    // Mobile menu
    dom.menuToggle.addEventListener('click', () => {
        dom.sidebar.classList.toggle('open');
    });

    // Close sidebar on overlay click (mobile)
    document.addEventListener('click', (e) => {
        if (window.innerWidth <= 768 &&
            dom.sidebar.classList.contains('open') &&
            !dom.sidebar.contains(e.target) &&
            e.target !== dom.menuToggle) {
            dom.sidebar.classList.remove('open');
        }
    });

    // Add button
    dom.btnAdd.addEventListener('click', openAdd);

    // Search
    dom.searchInput.addEventListener('input', (e) => {
        filterData(e.target.value);
    });

    // Modal close
    dom.modalClose.addEventListener('click', closeModal);
    dom.btnCancel.addEventListener('click', closeModal);
    dom.modalOverlay.addEventListener('click', (e) => {
        if (e.target === dom.modalOverlay) closeModal();
    });

    // Form submit
    dom.modalForm.addEventListener('submit', handleSubmit);

    // Delete modal
    dom.deleteClose.addEventListener('click', closeDelete);
    dom.deleteCancel.addEventListener('click', closeDelete);
    dom.deleteConfirm.addEventListener('click', confirmDelete);
    dom.deleteOverlay.addEventListener('click', (e) => {
        if (e.target === dom.deleteOverlay) closeDelete();
    });

    // ESC key
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            closeModal();
            closeDelete();
        }
    });

    // Stat cards clickable
    document.querySelectorAll('.stat-card').forEach(card => {
        card.addEventListener('click', () => {
            const id = card.id.replace('stat-', '');
            if (SECTIONS[id]) switchSection(id);
        });
        card.style.cursor = 'pointer';
    });
}

// ============================================================
// INIT
// ============================================================

async function init() {
    initEvents();
    await checkApiStatus();
    await loadStats();
    await switchSection('students');

    // Periodic API check
    setInterval(checkApiStatus, 15000);
}

document.addEventListener('DOMContentLoaded', init);
