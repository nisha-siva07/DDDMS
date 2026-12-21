
// =================================
// DDDMS - Main JavaScript
// =================================

document.addEventListener("DOMContentLoaded", () => {

    console.log("DDDMS application loaded successfully.");

    // Mobile navigation
    const menuToggle = document.querySelector(".menu-toggle");
    const navigation = document.querySelector(".navigation");

    if (menuToggle && navigation) {
        menuToggle.addEventListener("click", () => {
            navigation.classList.toggle("active");
        });
    }

    // Current year in footer
    const yearElement = document.getElementById("current-year");

    if (yearElement) {
        yearElement.textContent = new Date().getFullYear();
    }

});
