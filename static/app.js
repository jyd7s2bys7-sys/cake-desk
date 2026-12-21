// Klokjes NL / GE
function tick() {
    document.querySelectorAll("[data-tz]").forEach(function (el) {
        el.textContent = new Intl.DateTimeFormat("en-GB", {
            hour: "2-digit", minute: "2-digit", hour12: false, timeZone: el.dataset.tz,
        }).format(new Date());
    });
}
tick();
setInterval(tick, 15000);

// Kaart: klik om te activeren, dan slepen en zoomen
(function () {
    var map = document.getElementById("map");
    if (!map) return;
    var stage = document.getElementById("stage");
    var ctrl = document.getElementById("ctrl");
    var s = 1, x = 0, y = 0, active = false, drag = null;

    function apply() {
        var r = map.getBoundingClientRect();
        x = Math.min(0, Math.max(r.width * (1 - s), x));
        y = Math.min(0, Math.max(r.height * (1 - s), y));
        stage.style.transform = "translate(" + x + "px," + y + "px) scale(" + s + ")";
    }
    function zoom(f, cx, cy) {
        var r = map.getBoundingClientRect();
        cx = cx == null ? r.width / 2 : cx;
        cy = cy == null ? r.height / 2 : cy;
        var n = Math.min(6, Math.max(1, s * f));
        x = cx - (cx - x) * (n / s);
        y = cy - (cy - y) * (n / s);
        s = n;
        apply();
    }
    function setActive(on) {
        active = on;
        map.classList.toggle("active", on);
        ctrl.hidden = !on;
        if (!on) { s = 1; x = 0; y = 0; apply(); }
    }

    map.addEventListener("click", function () { if (!active) setActive(true); });
    document.getElementById("zin").onclick = function (e) { e.stopPropagation(); zoom(1.5); };
    document.getElementById("zout").onclick = function (e) { e.stopPropagation(); zoom(1 / 1.5); };
    document.getElementById("zclose").onclick = function (e) { e.stopPropagation(); setActive(false); };
    map.addEventListener("keydown", function (e) { if (e.key === "Escape") setActive(false); });

    map.addEventListener("wheel", function (e) {
        if (!active) return;
        e.preventDefault();
        var r = map.getBoundingClientRect();
        zoom(e.deltaY < 0 ? 1.15 : 1 / 1.15, e.clientX - r.left, e.clientY - r.top);
    }, { passive: false });

    map.addEventListener("pointerdown", function (e) {
        if (!active || e.target.closest(".map-ctrl")) return;
        drag = { px: e.clientX, py: e.clientY, x: x, y: y };
        map.classList.add("dragging");
        map.setPointerCapture(e.pointerId);
    });
    map.addEventListener("pointermove", function (e) {
        if (!drag) return;
        x = drag.x + e.clientX - drag.px;
        y = drag.y + e.clientY - drag.py;
        apply();
    });
    function end() { drag = null; map.classList.remove("dragging"); }
    map.addEventListener("pointerup", end);
    map.addEventListener("pointercancel", end);
    window.addEventListener("resize", apply);
})();
