// Page de remerciement : après une demande de renouvellement, on rappelle le délai de traitement.
(function () {
  const message = document.querySelector("[data-message-merci]");
  if (message && new URLSearchParams(location.search).get("demande") === "renouvellement") {
    message.textContent = "Votre demande de renouvellement de prescription est bien reçue. Elle sera traitée en 24 à 48 h ouvrables. Pour toute situation urgente, appelez-nous.";
  }
})();
