const music = document.getElementById("backgroundMusic");
const musicToggle = document.getElementById("musicToggle");
const musicIcon = document.getElementById("musicIcon");

if (music && musicToggle) {
    musicToggle.addEventListener("click", async () => {
        if (music.paused) {
            await music.play();
            musicToggle.classList.add("playing");
            musicIcon.textContent = "Ⅱ";
            musicToggle.setAttribute("aria-label", "Arka plan müziğini kapat");
        } else {
            music.pause();
            musicToggle.classList.remove("playing");
            musicIcon.textContent = "♪";
            musicToggle.setAttribute("aria-label", "Arka plan müziğini aç");
        }
    });
}

// Write your JavaScript code.
