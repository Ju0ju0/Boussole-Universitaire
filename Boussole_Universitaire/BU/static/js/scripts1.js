document.querySelector("form").addEventListener("submit", function(event) {
    event.preventDefault(); // Empêche l'envoi du formulaire pour la démonstration
    alert("Form submitted!"); // Remplacez ceci par votre logique de soumission
});
document.querySelectorAll(".nav-link").forEach(function(link) {
    link.addEventListener("click", function(event) {
        event.preventDefault(); // Empêche le comportement par défaut du lien
        alert("Navigation to " + this.getAttribute("href") + " is disabled for this demo.");
    });
});
document.querySelectorAll(".btn").forEach(function(button) {
    button.addEventListener("click", function(event) {
        event.preventDefault(); // Empêche le comportement par défaut du bouton
        alert("Button clicked: " + this.textContent);
    });
});