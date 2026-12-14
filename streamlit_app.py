import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Bubble Laundry", page_icon="🫧", layout="wide")

st.markdown("""
    <style>
        .block-container { padding: 0rem; }
        header { visibility: hidden; }
    </style>
""", unsafe_allow_html=True)

SUPABASE_URL = "https://supabase.co"
SUPABASE_KEY = "TEMPEL_PUBLISHABLE_KEY_ANDA_DI_SINI"

html_template = """
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Bubble laundry</title>
<script src="https://jsdelivr.net"></script>
<style>
:root {
  --navy: #16324f; --blue: #247ba0; --bg: #f3f7fa;
  --ink: #203040; --muted: #687887; --border: #dce5ec;
  --green: #16845b; --red: #c0392b;
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); font-family: Arial, Helvetica, sans-serif; color: var(--ink); }
header { background: linear-gradient(120deg, var(--navy), var(--blue)); color: white; padding: 24px 5%; display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap; }
header h1 { margin: 0; font-size: 25px; }
header p { margin: 6px 0 0; color: #dcecf5; font-size: 14px; }
.tag { background: #ffffff20; border: 1px solid #ffffff55; padding: 8px 12px; border-radius: 20px; font-size: 12px; }
.container { max-width: 1200px; margin: 24px auto; padding: 0 18px; }
.stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin-bottom: 20px; }
.stat, .panel { background: white; border: 1px solid var(--border); border-radius: 14px; padding: 18px; box-shadow: 0 4px 14px #17324d08; }
.stat small { color: var(--muted); }
.stat strong { display: block; font-size: 23px; margin-top: 8px; color: var(--navy); }
.layout { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.panel h2 { font-size: 18px; margin: 0 0 16px; color: var(--navy); }
.full { grid-column: 1 / -1; }
form { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
label { font-size: 13px; font-weight: 700; color: #425466; display: block; margin-bottom: 6px; }
.field { min-width: 0; }
.field.wide { grid-column: 1 / -1; }
input, select { width: 100%; padding: 11px 12px; border: 1px solid #cbd7e0; border-radius: 8px; font-size: 14px; background: white; color: var(--ink); }
button { border: 0; border-radius: 8px; padding: 11px 15px; background: var(--blue); color: white; font-weight: 700; cursor: pointer; }
button:hover { filter: brightness(.94); }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; font-size: 13px; min-width: 650px; }
th, td { text-align: left; padding: 11px 9px; border-bottom: 1px solid var(--border); }
th { background: #f4f8fa; color: #506273; }
.note { font-size: 12px; color: var(--muted); line-height: 1.5; margin-top: 12px; }
@media(max-width:800px) { .stats { grid-template-columns: repeat(2, 1fr); } .layout { grid-template-columns: 1fr; } .full { grid-column: auto; } }
</style>
</head>
<body>

<header>
  <div>
    <h1>🫧 Bubble laundry</h1>
    <p>Bersih, Wangi, Cepat, dan Terpercaya</p>
  </div>
  <span class="tag" id="dbStatus">Menghubungkan ke Supabase...</span>
</header>

<main class="container">
  <section class="stats">
    <div class="stat"><small>Total Pelanggan</small><strong id="statCustomers">0</strong></div>
    <div class="stat"><small>Total Layanan</small><strong id="statServices">0</strong></div>
    <div class="stat"><small>Transaksi</small><strong id="statTransactions">0</strong></div>
    <div class="stat"><small>Total Pendapatan</small><strong id="statIncome">Rp0</strong></div>
  </section>

  <section class="layout">
    <div class="panel">
      <h2>Tambah Pelanggan</h2>
      <form id="customerForm">
        <div class="field">
          <label for="customerName">Nama pelanggan</label>
          <input id="customerName" required placeholder="Contoh: Andi">
        </div>
        <div class="field">
          <label for="customerPhone">Nomor telepon</label>
          <input id="customerPhone" placeholder="08xxxxxxxxxx">
        </div>
        <div class="field wide">
          <button type="submit">Simpan ke Supabase</button>
        </div>
      </form>
      <p class="note">Data pelanggan langsung tersimpan ke tabel <b>customers</b> di Supabase.</p>
    </div>

    <div class="panel">
      <h2>Catat Transaksi Laundry</h2>
      <form id="transactionForm">
        <div class="field wide">
          <label for="customerSelect">Pelanggan</label>
          <select id="customerSelect" required>
            <option value="">Memuat pelanggan...</option>
          </select>
        </div>
        <div class="field">
          <label for="serviceSelect">Jenis layanan</label>
          <select id="serviceSelect" required>
            <option value="">Memuat layanan...</option>
          </select>
        </div>
        <div class="field">
          <label for="quantity">Berat / Jumlah</label>
          <input id="quantity" type="number" min="0.1" step="0.1" value="1" required>
        </div>
        <div class="field wide">
          <button type="submit">Simpan Transaksi</button>
        </div>
      </form>
    </div>

    <div class="panel full">
      <h2>Daftar Transaksi</h2>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Tanggal</th>
              <th>Pelanggan</th>
              <th>Layanan</th>
              <th>Jumlah</th>
              <th>Total Harga</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody id="transactionRows">
            <tr><td colspan="6" style="text-align:center;">Memuat data transaksi...</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>
</main>

<script>
  const db = window.supabase.createClient("__SUPABASE_URL__", "__SUPABASE_KEY__");
  let companyId = null;

  async function initApp() {
    const { data: comp, error } = await db.from('companies').select('id').limit(1);
    if (error) {
      document.getElementById('dbStatus').innerText = "❌ Error: " + error.message;
      return;
    }
    if (comp && comp.length > 0) {
      companyId = comp[0].id;
      document.getElementById('dbStatus').innerText = "🟢 Terhubung ke Supabase";
    } else {
      document.getElementById('dbStatus').innerText = "⚠️ Cek RLS / Tabel Companies";
    }
    loadCustomers();
    loadServices();
    loadTransactions();
  }

  async function loadCustomers() {
    const { data } = await db.from('customers').select('*').order('name');
    const select = document.getElementById('customerSelect');
    select.innerHTML = '<option value="">Pilih pelanggan</option>';
    if (data) {
      document.getElementById('statCustomers').innerText = data.length;
      data.forEach(c => {
        select.innerHTML += `<option value="${c.id}">${c.name} (${c.phone || '-'})</option>`;
      });
    }
  }

  async function loadServices() {
    const { data } = await db.from('services').select('*');
    const select = document.getElementById('serviceSelect');
    select.innerHTML = '';
    if (data) {
      document.getElementById('statServices').innerText = data.length;
      data.forEach(s => {
        select.innerHTML += `<option value="${s.id}" data-price="${s.price}">${s.service_name} — Rp${Number(s.price).toLocaleString('id-ID')}/${s.unit}</option>`;
      });
    }
  }

  async function loadTransactions() {
    const { data } = await db.from('transactions').select('*, customers(name), services(service_name)').order('created_at', { ascending: false });
    const tbody = document.getElementById('transactionRows');
    if (!data || data.length === 0) {
      tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;">Belum ada transaksi</td></tr>';
      return;
    }
    document.getElementById('statTransactions').innerText = data.length;
    let totalIncome = 0;
    tbody.innerHTML = '';
    data.forEach(t => {
      totalIncome += Number(t.total_price || 0);
      tbody.innerHTML += `
        <tr>
          <td>${new Date(t.created_at).toLocaleDateString('id-ID')}</td>
          <td>${t.customers?.name || '-'}</td>
          <td>${t.services?.service_name || '-'}</td>
          <td>${t.quantity || t.weight || 1}</td>
          <td>Rp${Number(t.total_price || 0).toLocaleString('id-ID')}</td>
          <td>${t.status || 'Proses'}</td>
        </tr>
      `;
    });
    document.getElementById('statIncome').innerText = 'Rp' + totalIncome.toLocaleString('id-ID');
  }

  document.getElementById('customerForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const name = document.getElementById('customerName').value;
    const phone = document.getElementById('customerPhone').value;
    const { error } = await db.from('customers').insert([{ company_id: companyId, name, phone }]);
    if (error) {
      alert('Gagal menyimpan: ' + error.message);
    } else {
      alert('Pelanggan berhasil disimpan!');
      e.target.reset();
      loadCustomers();
    }
  });

  document.getElementById('transactionForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const customer_id = document.getElementById('customerSelect').value;
    const serviceEl = document.getElementById('serviceSelect');
    const service_id = serviceEl.value;
    const price = Number(serviceEl.options[serviceEl.selectedIndex].dataset.price || 0);
    const qty = Number(document.getElementById('quantity').value);
    const total_price = price * qty;

    const { error } = await db.from('transactions').insert([{
      company_id: companyId,
      customer_id,
      service_id,
      quantity: qty,
      total_price,
      status: 'Proses'
    }]);

    if (error) {
      alert('Gagal menyimpan transaksi: ' + error.message);
    } else {
      alert('Transaksi berhasil dicatat!');
      loadTransactions();
    }
  });

  initApp();
</script>
</body>
</html>
