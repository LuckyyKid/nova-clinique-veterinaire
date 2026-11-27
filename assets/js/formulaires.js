// Formulaires (renouvellement de prescription, question) : vérification des champs,
// puis envoi par FormSubmit à info@novacliniqueveterinaire.ca.
(function () {
  document.querySelectorAll("[data-formulaire]").forEach(function (formulaire) {
    const erreur = formulaire.querySelector("[data-erreur]");
    const envoyer = formulaire.querySelector("[data-envoyer]");
    const texteBouton = envoyer.textContent;

    function nomDuChamp(champ) {
      return formulaire.querySelector('label[for="' + champ.id + '"]').firstChild.textContent.trim().toLowerCase();
    }

    formulaire.addEventListener("submit", function (ev) {
      const manques = [];
      let premier = null;
      formulaire.querySelectorAll("[required]").forEach(function (champ) {
        champ.removeAttribute("aria-invalid");
        if (!champ.checkValidity()) {
          champ.setAttribute("aria-invalid", "true");
          manques.push(champ.type === "email" && champ.value ? "un courriel valide" : nomDuChamp(champ));
          premier = premier || champ;
        }
      });
      if (manques.length) {
        ev.preventDefault();
        erreur.textContent = "Il manque : " + manques.join(", ") + ".";
        erreur.classList.add("est-visible");
        premier.focus();
        return;
      }
      erreur.classList.remove("est-visible");
      // Retour vers la page de remerciement du site où l'on se trouve (préproduction comprise)
      const retour = formulaire.querySelector("[data-retour]");
      if (location.protocol.indexOf("http") === 0) retour.value = location.origin + retour.dataset.chemin;
      envoyer.disabled = true;
      envoyer.textContent = "Envoi en cours…";
    });

    // Retour arrière du navigateur après l'envoi : le bouton redevient actif
    window.addEventListener("pageshow", function () {
      envoyer.disabled = false;
      envoyer.textContent = texteBouton;
    });
  });
})();
