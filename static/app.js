async function init() {
  const res = await fetch("/api/auth/me");
  if (res.status === 401) {
    window.location.href = "/login.html";
    return;
  }
  const user = await res.json();
  document.getElementById("username").textContent = user.username;
  loadHabits();
}

async function loadHabits() {
  const msg = document.getElementById("msg");
  const list = document.getElementById("habit-list");
  msg.textContent = "Загрузка...";

  const res = await fetch("/api/habits");
  const habits = await res.json();
  list.innerHTML = "";

  if (habits.length === 0) {
    msg.textContent = "Привычек пока нет";
    return;
  }
  msg.textContent = "";

  for (const h of habits) {
    const li = document.createElement("li");
    li.textContent = `${h.title} — цель: ${h.target_days} дн.`;
    list.append(li);
  }
}

document.getElementById("habit-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const res = await fetch("/api/habits", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      title: e.target.title.value,
      target_days: Number(e.target.target_days.value)
    })
  });
  if (res.ok) {
    e.target.reset();
    loadHabits();
  }
});

document.getElementById("logout-btn").addEventListener("click", async () => {
  await fetch("/api/auth/logout", { method: "POST" });
  window.location.href = "/login.html";
});

init();
