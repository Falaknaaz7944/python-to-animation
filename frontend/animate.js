fetch("steps.json")
  .then(res => res.json())
  .then(steps => play(steps));

function play(steps) {
  let delay = 0;

  steps.forEach(step => {
    setTimeout(() => animateStep(step), delay);
    delay += 800;
  });
}

function animateStep(step) {
  if (step.action === "create") {
    const div = document.createElement("div");
    div.className = "var";
    div.innerText = `${step.var} = ${step.value}`;

    if (step.to.x < 300) {
      document.getElementById("stack").appendChild(div);
    } else {
      document.getElementById("heap").appendChild(div);
    }
  }

  if (step.action === "compute") {
    const compute = document.getElementById("compute");
    compute.style.transform = "scale(1.3)";
    setTimeout(() => compute.style.transform = "scale(1)", 300);
  }
}
