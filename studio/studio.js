"use strict";
const targets = ["rust","c","cpp","csharp","python","java","kotlin","javascript","typescript","swift","go","ruby","lua","dart","php","zig","assembly","crypg"];
const generated = new Set(["c","cpp","python"]);
const select = document.getElementById("target");
for (const name of targets) {
    const option = document.createElement("option");
    option.value = name;
    option.textContent = name;
    select.append(option);
}
function render() {
    const target = select.value;
    const available = generated.has(target);
    document.getElementById("status").textContent = available ? "Generator implemented; verification pending CI" : "No generator for this target yet";
    document.getElementById("command").textContent = available ? "cargo run -p wrapper-cli -- generate " + target : "";
}
select.addEventListener("change", render);
render();
