async function fetchResults() {
  const res = await fetch("/api/results");
  const data = await res.json();

  const totalVotes = Object.values(data).reduce((a, b) => a + b, 0);

  for (let name in data) {
    const bar = document.getElementById(`bar-${name}`);
    const percent = totalVotes === 0 ? 0 : Math.round((data[name] / totalVotes) * 100);
    bar.style.width = percent + "%";
    bar.textContent = `${data[name]} (${percent}%)`;
  }
}

async function vote(name) {
  await fetch("/api/vote", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ candidate: name }),
  });
  fetchResults();
}

// Initial load
fetchResults();
