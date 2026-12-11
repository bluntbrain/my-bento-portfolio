// Copy the email address to the clipboard. Falls back to the old selection trick when the
// clipboard API is missing (older browsers, plain http), and says what happened either way.
(function () {
  function legacyCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.top = "-1000px";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }

  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    var label = btn.querySelector(".copy-label");
    var original = label ? label.textContent : "";
    var timer = null;

    function show(ok) {
      btn.classList.toggle("copied", ok);
      if (label) label.textContent = ok ? "Copied" : "Copy failed";
      clearTimeout(timer);
      timer = setTimeout(function () {
        btn.classList.remove("copied");
        if (label) label.textContent = original;
      }, 1800);
    }

    btn.addEventListener("click", function () {
      var text = btn.getAttribute("data-copy") || "";
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(function () { show(true); },
                                                 function () { show(legacyCopy(text)); });
      } else {
        show(legacyCopy(text));
      }
    });
  });
})();
