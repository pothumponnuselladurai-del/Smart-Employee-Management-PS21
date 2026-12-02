const $ = id => document.getElementById(id);
async function request(url, options={}) {
  const response = await fetch(url, {headers:{"Content-Type":"application/json"}, ...options});
  const data = await response.json();
  if (!response.ok) throw new Error(data.detail || "Request failed");
  return data;
}
async function loadData() {
  try {
    const [employees, records] = await Promise.all([
      request("/api/employees"), request("/api/attendance")
    ]);
    $("total").textContent = employees.length;
    $("records").textContent = records.length;
    $("employees").innerHTML = employees.map(e => `<tr>
      <td>${e.id}</td><td>${escapeHtml(e.name)}</td><td>${escapeHtml(e.email)}</td>
      <td>${escapeHtml(e.department)}</td>
      <td><button onclick="mark(${e.id},'Present')">Present</button>
      <button class="secondary" onclick="mark(${e.id},'Absent')">Absent</button></td></tr>`).join("")
      || '<tr><td colspan="5">No employees yet. Add the first employee above.</td></tr>';
    $("attendance").innerHTML = records.map(r => `<tr><td>${r.employee_id}</td><td>${r.date}</td><td>${r.status}</td><td>${r.marked_at}</td></tr>`).join("")
      || '<tr><td colspan="4">No attendance records yet.</td></tr>';
  } catch (e) { $("message").textContent = e.message; }
}
function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}
$("employeeForm").addEventListener("submit", async e => {
  e.preventDefault();
  try {
    await request("/api/employees", {method:"POST", body:JSON.stringify({
      name:$("name").value, email:$("email").value, department:$("department").value
    })});
    $("employeeForm").reset(); $("department").value="General";
    $("message").textContent="Employee added successfully.";
    await loadData();
  } catch (err) { $("message").textContent=err.message; }
});
async function mark(id,status) {
  try {
    await request("/api/attendance", {method:"POST",body:JSON.stringify({employee_id:id,status})});
    $("message").textContent="Attendance saved.";
    await loadData();
  } catch (e) { $("message").textContent=e.message; }
}
loadData();
