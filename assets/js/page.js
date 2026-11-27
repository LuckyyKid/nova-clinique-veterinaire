// Comportements communs : menu mobile, filet de l'en-tête, jour courant dans les heures, année du pied de page.
(function () {
  const bouton = document.querySelector("[data-menu]");
  const menu = document.getElementById("menu-mobile");
  if (bouton && menu) {
    const fermer = function () {
      menu.hidden = true;
      bouton.setAttribute("aria-expanded", "false");
    };
    bouton.addEventListener("click", function () {
      const ouvert = bouton.getAttribute("aria-expanded") === "true";
      menu.hidden = ouvert;
      bouton.setAttribute("aria-expanded", String(!ouvert));
    });
    menu.addEventListener("click", function (ev) { if (ev.target.closest("a")) fermer(); });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && !menu.hidden) { fermer(); bouton.focus(); }
    });
  }

  const entete = document.querySelector("[data-entete]");
  if (entete) {
    const suivre = function () { entete.classList.toggle("est-defile", window.scrollY > 8); };
    window.addEventListener("scroll", suivre, { passive: true });
    suivre();
  }

  // Heures d'ouverture : on met en évidence le jour d'aujourd'hui (lundi = 0 dans la liste)
  const heures = document.querySelector("[data-heures]");
  if (heures) {
    const jour = (new Date().getDay() + 6) % 7;
    const ligne = heures.querySelector('[data-jour="' + jour + '"]');
    if (ligne) ligne.classList.add("est-aujourdhui");
  }

  const annee = document.querySelector("[data-annee]");
  if (annee) annee.textContent = new Date().getFullYear();
})();
