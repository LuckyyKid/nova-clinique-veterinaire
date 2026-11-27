// « Pour qui prenez-vous rendez-vous ? » : choisir une espèce affiche les soins
// et la façon de réserver qui la concernent. Sans JavaScript, tous les panneaux restent visibles.
(function () {
  const boutons = document.querySelectorAll("[data-espece]");
  const panneaux = document.querySelectorAll("[data-panneau]");
  if (!boutons.length) return;

  function choisir(id) {
    boutons.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.espece === id)); });
    panneaux.forEach(function (p) { p.hidden = p.dataset.panneau !== id; });
  }

  boutons.forEach(function (b) {
    b.addEventListener("click", function () {
      choisir(b.dataset.espece);
      // Sur téléphone, la liste des espèces repousse le panneau sous l'écran : on l'amène à la vue
      const panneau = document.querySelector('[data-panneau="' + b.dataset.espece + '"]');
      const haut = panneau.getBoundingClientRect().top;
      if (haut > window.innerHeight * 0.7) {
        const doux = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        panneau.scrollIntoView({ behavior: doux ? "smooth" : "auto", block: "start" });
      }
    });
  });
  choisir(boutons[0].dataset.espece);
})();
