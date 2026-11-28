document.addEventListener("DOMContentLoaded", () => {
    // Copie de l'email au clic
    document.querySelectorAll(".copy-trigger").forEach((el) => {
        el.addEventListener("click", () => {
            const textToCopy = el.getAttribute("data-copy");
            navigator.clipboard.writeText(textToCopy).then(() => {
                const originalHTML = el.innerHTML;
                el.innerHTML = '<span class="text-success"><i class="bi bi-check2 me-1"></i>Copié !</span>';
                setTimeout(() => {
                    el.innerHTML = originalHTML;
                }, 1800);
            });
        });
    });

    // Validation Bootstrap du formulaire de contact
    document.querySelectorAll(".needs-validation").forEach((form) => {
        form.addEventListener("submit", (event) => {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add("was-validated");
        });
    });
});