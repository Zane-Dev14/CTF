document.addEventListener("DOMContentLoaded", function () {
    const body = document.body;
    let hue = 0;

    function cycleHue() {
        hue = (hue + 1) % 360;
        body.style.backgroundColor = `hsl(${hue}, 100%, 10%)`;
        requestAnimationFrame(cycleHue);
    }

    cycleHue();
});
