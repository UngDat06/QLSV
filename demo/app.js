const STORAGE_KEY = "qlsv_students";

const form = document.querySelector("#studentForm");
const formTitle = document.querySelector("#formTitle");
const studentId = document.querySelector("#studentId");
const code = document.querySelector("#code");
const studentName = document.querySelector("#name");
const className = document.querySelector("#className");
const email = document.querySelector("#email");
const math = document.querySelector("#math");
const programming = document.querySelector("#programming");
const english = document.querySelector("#english");
const previewGpa = document.querySelector("#previewGpa");
const previewRank = document.querySelector("#previewRank");
const studentTable = document.querySelector("#studentTable");
const searchInput = document.querySelector("#searchInput");
const summaryText = document.querySelector("#summaryText");
const emptyState = document.querySelector("#emptyState");
const resetBtn = document.querySelector("#resetBtn");
const exportCsvBtn = document.querySelector("#exportCsvBtn");
const printReportBtn = document.querySelector("#printReportBtn");
const stats = document.querySelector("#stats");
const reportDate = document.querySelector("#reportDate");

let students = loadStudents();

function loadStudents() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY)) || [];
  } catch {
    return [];
  }
}

function saveStudents() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(students));
}

function toNumber(value) {
  const number = Number.parseFloat(value);
  return Number.isFinite(number) ? number : 0;
}

function calculateGpa(student) {
  const total = toNumber(student.math) + toNumber(student.programming) + toNumber(student.english);
  return total / 3;
}

function classify(gpa) {
  if (gpa >= 8.5) return { text: "Xuat sac", className: "rank-excellent" };
  if (gpa >= 7) return { text: "Kha", className: "rank-good" };
  if (gpa >= 5) return { text: "Trung binh", className: "rank-average" };
  return { text: "Yeu", className: "rank-weak" };
}

function formatGpa(gpa) {
  return gpa.toFixed(2);
}

function normalize(value) {
  return value.trim().toLowerCase();
}

function getFormStudent() {
  return {
    id: studentId.value || crypto.randomUUID(),
    code: code.value.trim(),
    name: studentName.value.trim(),
    className: className.value.trim(),
    email: email.value.trim(),
    math: toNumber(math.value),
    programming: toNumber(programming.value),
    english: toNumber(english.value),
    updatedAt: new Date().toISOString()
  };
}

function validateStudent(student) {
  const duplicate = students.some((item) => {
    return item.id !== student.id && normalize(item.code) === normalize(student.code);
  });

  if (duplicate) {
    code.setCustomValidity("Ma sinh vien da ton tai");
    code.reportValidity();
    return false;
  }

  code.setCustomValidity("");
  return true;
}

function resetForm() {
  form.reset();
  studentId.value = "";
  formTitle.textContent = "Them sinh vien";
  document.querySelector("#saveBtn").textContent = "Luu sinh vien";
  updatePreview();
  code.focus();
}

function updatePreview() {
  const draft = {
    math: math.value,
    programming: programming.value,
    english: english.value
  };
  const gpa = calculateGpa(draft);
  previewGpa.textContent = formatGpa(gpa);
  previewRank.textContent = classify(gpa).text;
}

function render() {
  const query = normalize(searchInput.value);
  const filtered = students.filter((student) => {
    const haystack = [
      student.code,
      student.name,
      student.className,
      student.email,
      classify(calculateGpa(student)).text
    ].join(" ").toLowerCase();
    return haystack.includes(query);
  });

  studentTable.innerHTML = filtered.map(renderRow).join("");
  emptyState.style.display = filtered.length ? "none" : "block";
  summaryText.textContent = `${filtered.length} / ${students.length} sinh vien`;
  renderStats();
}

function renderRow(student) {
  const gpa = calculateGpa(student);
  const rank = classify(gpa);
  return `
    <tr>
      <td>${escapeHtml(student.code)}</td>
      <td>
        <div class="student-name">${escapeHtml(student.name)}</div>
        <div class="student-email">${escapeHtml(student.email || "Chua co email")}</div>
      </td>
      <td>${escapeHtml(student.className)}</td>
      <td>${formatScore(student.math)} / ${formatScore(student.programming)} / ${formatScore(student.english)}</td>
      <td><strong>${formatGpa(gpa)}</strong></td>
      <td><span class="badge ${rank.className}">${rank.text}</span></td>
      <td>
        <div class="actions">
          <button class="secondary" type="button" data-action="edit" data-id="${student.id}">Sua</button>
          <button class="danger" type="button" data-action="delete" data-id="${student.id}">Xoa</button>
        </div>
      </td>
    </tr>
  `;
}

function formatScore(value) {
  return Number(value).toFixed(1);
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function renderStats() {
  const counts = {
    total: students.length,
    excellent: 0,
    good: 0,
    average: 0,
    weak: 0
  };
  const gpaTotal = students.reduce((sum, student) => {
    const gpa = calculateGpa(student);
    const rank = classify(gpa).text;
    if (rank === "Xuat sac") counts.excellent += 1;
    if (rank === "Kha") counts.good += 1;
    if (rank === "Trung binh") counts.average += 1;
    if (rank === "Yeu") counts.weak += 1;
    return sum + gpa;
  }, 0);
  const averageGpa = students.length ? gpaTotal / students.length : 0;

  reportDate.textContent = new Date().toLocaleDateString("vi-VN");
  stats.innerHTML = `
    <div class="stat"><span>Tong sinh vien</span><strong>${counts.total}</strong></div>
    <div class="stat"><span>GPA trung binh</span><strong>${formatGpa(averageGpa)}</strong></div>
    <div class="stat"><span>Xuat sac</span><strong>${counts.excellent}</strong></div>
    <div class="stat"><span>Kha</span><strong>${counts.good}</strong></div>
    <div class="stat"><span>Trung binh</span><strong>${counts.average}</strong></div>
    <div class="stat"><span>Yeu</span><strong>${counts.weak}</strong></div>
  `;
}

function editStudent(id) {
  const student = students.find((item) => item.id === id);
  if (!student) return;

  studentId.value = student.id;
  code.value = student.code;
  studentName.value = student.name;
  className.value = student.className;
  email.value = student.email;
  math.value = student.math;
  programming.value = student.programming;
  english.value = student.english;
  formTitle.textContent = "Sua sinh vien";
  document.querySelector("#saveBtn").textContent = "Cap nhat sinh vien";
  updatePreview();
  code.focus();
}

function deleteStudent(id) {
  const student = students.find((item) => item.id === id);
  if (!student) return;

  const confirmed = confirm(`Xoa sinh vien ${student.name}?`);
  if (!confirmed) return;

  students = students.filter((item) => item.id !== id);
  saveStudents();
  render();

  if (studentId.value === id) {
    resetForm();
  }
}

function exportCsv() {
  const header = ["Ma SV", "Ho ten", "Lop", "Email", "Toan", "Lap trinh", "Tieng Anh", "GPA", "Hoc luc"];
  const rows = students.map((student) => {
    const gpa = calculateGpa(student);
    return [
      student.code,
      student.name,
      student.className,
      student.email,
      formatScore(student.math),
      formatScore(student.programming),
      formatScore(student.english),
      formatGpa(gpa),
      classify(gpa).text
    ];
  });
  const csv = [header, ...rows].map((row) => {
    return row.map((cell) => `"${String(cell).replaceAll('"', '""')}"`).join(",");
  }).join("\n");

  const blob = new Blob([csv], { type: "text/csv;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = `bao-cao-sinh-vien-${new Date().toISOString().slice(0, 10)}.csv`;
  link.click();
  URL.revokeObjectURL(url);
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const student = getFormStudent();
  if (!validateStudent(student)) return;

  const index = students.findIndex((item) => item.id === student.id);
  if (index >= 0) {
    students[index] = student;
  } else {
    students.unshift(student);
  }

  saveStudents();
  resetForm();
  render();
});

[math, programming, english].forEach((input) => input.addEventListener("input", updatePreview));
searchInput.addEventListener("input", render);
resetBtn.addEventListener("click", resetForm);
exportCsvBtn.addEventListener("click", exportCsv);
printReportBtn.addEventListener("click", () => window.print());

studentTable.addEventListener("click", (event) => {
  const button = event.target.closest("button[data-action]");
  if (!button) return;

  if (button.dataset.action === "edit") editStudent(button.dataset.id);
  if (button.dataset.action === "delete") deleteStudent(button.dataset.id);
});

updatePreview();
render();
