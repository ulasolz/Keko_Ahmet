const music = document.getElementById("backgroundMusic");
const musicToggle = document.getElementById("musicToggle");
const musicIcon = document.getElementById("musicIcon");
const musicStatus = document.getElementById("musicStatus");

if (music && musicToggle) {
    const updateMusicControls = (isPlaying) => {
        musicToggle.classList.toggle("playing", isPlaying);
        musicIcon.textContent = isPlaying ? "Ⅱ" : "♪";
        musicToggle.setAttribute("aria-label", isPlaying ? "Arka plan müziğini kapat" : "Arka plan müziğini aç");
    };

    const startMusic = async (isAutoplayAttempt = false) => {
        try {
            await music.play();
            updateMusicControls(true);
            musicStatus.textContent = "";
        } catch (error) {
            if (isAutoplayAttempt && error.name === "NotAllowedError") {
                musicStatus.textContent = "Müziği başlatmak için nota düğmesine dokunun.";
                return;
            }

            musicStatus.textContent = "Müzik başlatılamadı. Ses dosyasını veya tarayıcı ayarlarını kontrol edin.";
            console.error("Background music could not be played.", error);
        }
    });

    musicToggle.addEventListener("click", () => {
        if (music.paused) {
            void startMusic();
        } else {
            music.pause();
            updateMusicControls(false);
            musicStatus.textContent = "";
        }
    });

    void startMusic(true);
}

// Write your JavaScript code.
