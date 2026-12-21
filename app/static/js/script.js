
/* =========================================
   DDDMS - Main JavaScript
   District Doctor Database Management System
========================================= */

"use strict";

document.addEventListener("DOMContentLoaded", () => {

    console.log("DDDMS application loaded successfully.");

    // ---------- Mobile Navigation ----------

    const menuToggle = document.querySelector(".menu-toggle");
    const navigation = document.querySelector(".navigation");

    function closeNavigation() {

        if (!menuToggle || !navigation) {
            return;
        }

        navigation.classList.remove("active");

        menuToggle.setAttribute(
            "aria-expanded",
            "false"
        );
    }

    if (menuToggle && navigation) {

        menuToggle.setAttribute("aria-expanded", "false");

        menuToggle.addEventListener("click", (event) => {

            event.stopPropagation();

            const isOpen = navigation.classList.toggle("active");

            menuToggle.setAttribute(
                "aria-expanded",
                String(isOpen)
            );
        });

        // Close navigation after selecting a link

        navigation.querySelectorAll("a").forEach(link => {

            link.addEventListener("click", () => {
                closeNavigation();
            });

        });

        // Close navigation when clicking outside

        document.addEventListener("click", event => {

            if (
                !navigation.contains(event.target) &&
                !menuToggle.contains(event.target)
            ) {
                closeNavigation();
            }

        });

        // Close navigation using Escape key

        document.addEventListener("keydown", event => {

            if (event.key === "Escape") {
                closeNavigation();
            }

        });

    }

    // ---------- Current Year ----------

    const yearElement = document.getElementById("current-year");

    if (yearElement) {

        yearElement.textContent = new Date().getFullYear();

    }

    // ---------- Smooth Section Navigation ----------

    document.querySelectorAll('a[href^="#"]').forEach(link => {

        link.addEventListener("click", event => {

            const targetId = link.getAttribute("href");

            if (!targetId || targetId === "#") {
                return;
            }

            const targetElement = document.getElementById(
                targetId.substring(1)
            );

            if (targetElement) {

                event.preventDefault();

                targetElement.scrollIntoView({
                    behavior: "smooth",
                    block: "start"
                });

                // Update URL hash

                history.replaceState(null, "", targetId);

            }

        });

    });

    // ---------- Back to Top ----------

    const backToTop = document.getElementById("back-to-top");

    if (backToTop) {

        backToTop.addEventListener("click", () => {

            window.scrollTo({
                top: 0,
                behavior: "smooth"
            });

        });

    }

    // ---------- External Link Protection ----------

    document.querySelectorAll('a[target="_blank"]').forEach(link => {

        link.setAttribute("rel", "noopener noreferrer");

    });

});
