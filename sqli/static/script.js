document.addEventListener("DOMContentLoaded", function () {
    const glitchText = document.querySelector(".glitch");

    setInterval(() => {
        glitchText.style.transform = `translate(${Math.random() * 5}px, ${Math.random() * 5}px)`;
    }, 200);

    const typingSound = new Audio("https://www.fesliyanstudios.com/play-mp3/4386");
    document.querySelector("input").addEventListener("focus", () => {
        typingSound.play();
    });
});
