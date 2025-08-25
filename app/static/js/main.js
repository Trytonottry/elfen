// Иногда вставляет "чужие" строки
const intrusions = [
  "Они называли меня монстром.",
  "Ты тоже чувствуешь, как они смотрят?",
  "Боль — это единственное, что говорит, что ты жива."
];

if (Math.random() < 0.3) {
  setTimeout(() => {
    const p = document.createElement("p");
    p.textContent = intrusions[Math.floor(Math.random() * intrusions.length)];
    p.style.color = "maroon";
    p.style.fontStyle = "italic";
    document.body.appendChild(p);
  }, 5000);
}

// Режим "тень" после 3 минут
setTimeout(() => {
  document.body.classList.add("shadow-mode");
}, 180000); // 3 минуты