/* Light haptic pulse on real taps. One shared file for every page.
   No-ops where navigator.vibrate is missing (iOS Safari) and when the user prefers reduced motion.
   It never prevents or delays the tap: it fires the pulse and lets the link proceed. */
(function () {
  if (typeof navigator === "undefined" || typeof navigator.vibrate !== "function") return;
  var reduce = typeof window.matchMedia === "function" ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;
  var TAP = 10;               // ordinary tap, in ms
  var CARD = [10, 30, 10];    // main project card: light two-pulse
  var lastDown = 0;
  var lastPulse = 0;

  // A click only counts when a pointer press came just before it.
  // Keyboard activation (Enter or Space) raises click with no pointer press, so it stays silent.
  document.addEventListener("pointerdown", function (e) {
    if (e.isPrimary !== false) lastDown = Date.now();
  }, { passive: true });

  document.addEventListener("click", function (e) {
    if (e.detail === 0 || Date.now() - lastDown > 1500) return;
    if (reduce && reduce.matches) return;
    var t = e.target && e.target.closest ? e.target.closest("a[href], button, .chips label, .tabs a") : null;
    if (!t) return;
    // A tap on a filter chip raises a second click on its radio input. Pulse once.
    var now = Date.now();
    if (now - lastPulse < 80) return;
    lastPulse = now;
    try {
      navigator.vibrate(t.classList.contains("card") ? CARD : TAP);
    } catch (err) { /* never let a haptic break a tap */ }
  }, { passive: true });
})();
