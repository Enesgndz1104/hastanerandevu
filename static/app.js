document.addEventListener("DOMContentLoaded", () => {
  const doctor = document.getElementById("doctor");
  const dateInput = document.getElementById("date");
  const time = document.getElementById("time");

  async function refreshSlots() {
    const d = doctor.value;
    const date = dateInput.value;
    time.innerHTML = "";
    if (!d || !date) {
      time.disabled = true;
      const opt = document.createElement("option");
      opt.value = "";
      opt.textContent = "Önce doktor ve tarih seçin";
      time.appendChild(opt);
      return;
    }
    const res = await fetch(`/api/available_slots?doctor_id=${encodeURIComponent(d)}&date=${encodeURIComponent(date)}`);
    if (res.ok) {
      const data = await res.json();
      time.disabled = data.slots.length === 0;
      if (data.slots.length === 0) {
        const opt = document.createElement("option");
        opt.value = "";
        opt.textContent = "Uygun saat yok";
        time.appendChild(opt);
      } else {
        const first = document.createElement("option");
        first.value = "";
        first.textContent = "Saat seçin";
        time.appendChild(first);
      }
      for (const s of data.slots) {
        const opt = document.createElement("option");
        opt.value = s;
        opt.textContent = s;
        time.appendChild(opt);
      }
    } else {
      time.disabled = true;
      const opt = document.createElement("option");
      opt.value = "";
      opt.textContent = "Slotlar alınamadı";
      time.appendChild(opt);
    }
  }

  doctor?.addEventListener("change", refreshSlots);
  dateInput?.addEventListener("change", refreshSlots);
});
