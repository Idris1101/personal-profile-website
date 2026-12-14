document.addEventListener("DOMContentLoaded", () => {
    const contactButton = document.querySelector("#home button");
    const navLinks = document.querySelectorAll("nav a");

    if (contactButton) {
        contactButton.addEventListener("click", () => {
            alert("Halo! Terima kasih sudah mengunjungi Personal Profile Idris Warman. Silakan hubungi saya melalui bagian Contact.");
        });
    }

    navLinks.forEach((link) => {
        link.addEventListener("click", (event) => {
            const targetId = link.getAttribute("href");

            if (targetId && targetId.startsWith("#")) {
                const targetElement = document.querySelector(targetId);

                if (targetElement) {
                    event.preventDefault();
                    targetElement.scrollIntoView({ behavior: "smooth" });
                } else {
                    event.preventDefault();
                    alert(`Bagian "${link.textContent.trim()}" belum ditambahkan di halaman ini.`);
                }
            }
        });
    });
});