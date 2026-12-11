// Smooth open and close for the career rows. The <details> element stays native; this only
// animates its height so a row never snaps open or shut. Without JS, or with reduced motion
// asked for, the browser's own instant toggle is what you get.
(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var DUR = 220;
  var EASE = "cubic-bezier(.22,.61,.36,1)";

  document.querySelectorAll("details.job").forEach(function (d) {
    var body = d.querySelector(".jbody");
    var sum = d.querySelector("summary");
    if (!body || !sum) return;
    var running = null;

    sum.addEventListener("click", function (e) {
      if (reduce.matches) return; // let the browser toggle instantly
      e.preventDefault();
      if (running) { running.cancel(); running = null; }
      body.classList.add("animating");
      if (d.open) {
        running = body.animate(
          [{ height: body.offsetHeight + "px" }, { height: "0px" }],
          { duration: DUR, easing: EASE }
        );
        running.onfinish = function () {
          d.open = false;
          body.classList.remove("animating");
          running = null;
        };
      } else {
        d.open = true;
        running = body.animate(
          [{ height: "0px" }, { height: body.offsetHeight + "px" }],
          { duration: DUR, easing: EASE }
        );
        running.onfinish = function () {
          body.classList.remove("animating");
          running = null;
        };
      }
    });
  });
})();
