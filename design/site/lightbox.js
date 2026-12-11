// Click any photo to see it full screen. GLightbox does the viewer; this only points it at
// the links the pages build around each image (class "lb").
(function () {
  function start() {
    if (typeof GLightbox !== "function") return;
    GLightbox({
      selector: ".lb",
      touchNavigation: true,
      keyboardNavigation: true,
      loop: false,
      closeButton: true,
      openEffect: "fade",
      closeEffect: "fade",
      slideEffect: "fade",
      moreText: "Open original",
      moreLength: 0,
      draggable: true
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
